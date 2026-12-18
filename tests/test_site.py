"""
GKCollection - "Aklındaki Çantayı Anlat" ve sitenin geri kalanı için uçtan uca testler.
Site, GitHub Pages yayınındaki "Collect site files" listesiyle aynı şekilde _site klasörüne
kurulup oradan sunulur; böylece yayında eksik kalacak bir dosya da yakalanır.
Kurulum (bir kez): pip install playwright pillow && python3 -m playwright install chromium
Çalıştırma (repo klasöründen): python3 tests/test_site.py
Sitenin kendisine dokunmaz; geçici bir klasörde çalışır. Bu klasör siteye yayınlanmaz.
"""
import http.server, os, re, shutil, socketserver, sys, tempfile, threading, traceback
from urllib.parse import urlparse, parse_qs
from PIL import Image
from playwright.sync_api import sync_playwright

REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = tempfile.mkdtemp(prefix="gk-test-")
SITE = os.path.join(WORK, "_site")
FIX = os.path.join(WORK, "fixtures")
PORT = 0  # boş bir port seçilir
BASE = ""
PHONE = "905455946410"

results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))


# ---------- 1. Yayın kopyası: workflow'daki dosya listesiyle _site kur ----------
def build_site():
    os.makedirs(SITE)
    wf = open(os.path.join(REPO, ".github/workflows/static.yml")).read()
    m = re.search(r"cp -r (.+?) _site/", wf.replace("\\\n", " "), re.S)
    items = m.group(1).split()
    for it in items:
        src = os.path.join(REPO, it)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(SITE, it))
        else:
            shutil.copy(src, SITE)
    return items


def fixtures():
    os.makedirs(FIX)
    img = os.path.join(REPO, "images")
    shutil.copy(os.path.join(img, "canta-fiyonklu-fitilli.jpg"), FIX + "/a.jpg")
    shutil.copy(os.path.join(img, "canta-cizgili-puf-ekru.webp"), FIX + "/b.webp")
    Image.open(FIX + "/a.jpg").save(FIX + "/c.png")
    # Büyük telefon fotoğrafı (~12 MP)
    Image.new("RGB", (4000, 3000), (181, 131, 141)).save(FIX + "/buyuk.jpg", quality=95)
    # Tarayıcının çözemeyeceği HEIC benzeri dosya
    open(FIX + "/iphone.heic", "wb").write(os.urandom(4096))
    open(FIX + "/belge.txt", "w").write("çanta değil")
    open(FIX + "/belge.pdf", "wb").write(b"%PDF-1.4 test")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=SITE, **k)

    def log_message(self, *a):
        pass


def wa_text(href):
    u = urlparse(href)
    return u, parse_qs(u.query).get("text", [""])[0]


def new_page(browser, device=None, **kw):
    ctx = browser.new_context(**(device or {}), **kw)
    page = ctx.new_page()
    page._errs, page._csp, page._404 = [], [], []
    page.on("console", lambda m: m.type == "error" and page._errs.append(m.text))
    page.on("pageerror", lambda e: page._errs.append(str(e)))
    page.on("response", lambda r: r.status >= 400 and page._404.append(r.url))
    page.add_init_script("document.addEventListener('securitypolicyviolation', e => (window.__csp = window.__csp || []).push(e.violatedDirective + ' ' + e.blockedURI))")
    return ctx, page


def block_external(ctx):
    # Fontlar ve sayaç dış ağdan gelir; testler ağdan bağımsız olsun diye kesilir.
    ctx.route(re.compile(r"^https://(fonts\.|.*goatcounter)"), lambda r: r.abort())
    ctx.route("https://wa.me/**", lambda r: r.fulfill(status=200, body="ok"))


def goto(page, path="/index.html"):
    page.goto(BASE + path, wait_until="load")
    page.wait_for_timeout(300)


def msg(page):
    return page.locator("#co-message").text_content()


def href(page):
    return page.locator("#co-send").get_attribute("href")


def run(browser):
    # ---------- 2. Sayfa yükleme, hata, CSP, eksik dosya ----------
    for path in ["/index.html", "/urun-detay.html?id=1"]:
        ctx, page = new_page(browser)
        block_external(ctx)
        goto(page, path)
        own_404 = [u for u in page._404 if u.startswith(BASE)]
        check(f"{path}: JavaScript hatası yok", not [e for e in page._errs if "net::ERR_FAILED" not in e], page._errs)
        check(f"{path}: sitenin kendi dosyalarında 404 yok", not own_404, own_404)
        check(f"{path}: güvenlik politikası (CSP) ihlali yok", not page.evaluate("window.__csp || []"), page.evaluate("window.__csp || []"))
        ctx.close()

    ctx, page = new_page(browser, viewport={"width": 1440, "height": 900})
    block_external(ctx)
    goto(page)

    # ---------- 3. Yerleşim ----------
    order = page.evaluate("[...document.querySelectorAll('main section, body > section')].map(s => s.id)")
    check("Bölüm Koleksiyon'dan sonra, Hikayemiz'den önce", "ozel-siparis" in order and order.index("koleksiyon") + 1 == order.index("ozel-siparis") == order.index("hikayemiz") - 1, order)
    check("Bölüm başlığı doğru", page.locator("#ozel-siparis h2").text_content().strip() == "Aklındaki Çantayı Anlat")
    check("Menü değişmedi (5 bağlantı)", page.locator("header nav a").count() == 5)
    check("custom-order.js yüklendi", page.evaluate("[...document.scripts].some(s => s.src.includes('custom-order.js'))"))
    check("Yeni stiller yüklendi (kart arka planı beyaz)", page.evaluate("getComputedStyle(document.querySelector('.co-card')).backgroundColor") == "rgb(255, 255, 255)")

    # ---------- 4. Başlangıç durumu ----------
    u, t = wa_text(href(page))
    check("WhatsApp bağlantısı annenin numarasına gidiyor", u.netloc == "wa.me" and u.path == "/" + PHONE, href(page))
    check("Başlangıç mesajı: renk Doğal Ekru", "Renk: Doğal Ekru" in t, t)
    check("Fotoğraf yokken fotoğraf satırı yok", "fotoğrafını" not in t)
    check("Fotoğraf yokken 'Son adım' notu gizli", not page.locator("#co-photo-hint").is_visible())
    check("Ekrandaki mesaj ile gönderilen mesaj aynı", msg(page) == t)
    check("Gönder düğmesi yeni sekmede açılıyor", page.locator("#co-send").get_attribute("target") == "_blank")

    # ---------- 5. Fotoğraf seçme ----------
    for f in ["a.jpg", "b.webp", "c.png", "buyuk.jpg"]:
        page.set_input_files("#co-photo", f"{FIX}/{f}")
        page.wait_for_timeout(400)
        ok = page.evaluate("(() => { const i = document.getElementById('co-preview'); return !i.hidden && i.complete && i.naturalWidth > 0; })()")
        check(f"{f}: önizleme görünüyor", ok)
        check(f"{f}: 'Fotoğraf seçin' yazısı gizlendi", not page.locator("#co-drop-empty").is_visible())
        check(f"{f}: mesaja fotoğraf satırı eklendi", "fotoğrafını bu mesajın ardından" in wa_text(href(page))[1])
        check(f"{f}: 'Son adım' notu görünüyor", page.locator("#co-photo-hint").is_visible())
    check("Fotoğraf önizlemesi CSP'ye takılmadı", not page.evaluate("window.__csp || []"), page.evaluate("window.__csp || []"))

    # Büyük fotoğraf kutuyu taşırmıyor
    box = page.locator("#co-drop").bounding_box()
    check("Büyük fotoğraf kutuyu taşırmıyor (yükseklik ≤ 340px)", box["height"] <= 340, box)

    # Kaldır
    page.click("#co-remove")
    _, t = wa_text(href(page))
    check("Kaldır: önizleme gizlendi", not page.locator("#co-preview").is_visible())
    check("Kaldır: 'Fotoğraf seçin' geri geldi", page.locator("#co-drop-empty").is_visible())
    check("Kaldır: fotoğraf satırı mesajdan çıktı", "fotoğrafını" not in t)
    check("Kaldır: dosya alanı boşaldı", page.evaluate("document.getElementById('co-photo').files.length") == 0)
    page.set_input_files("#co-photo", f"{FIX}/a.jpg")
    page.wait_for_timeout(300)
    check("Kaldırdıktan sonra aynı fotoğraf yeniden seçilebiliyor", page.locator("#co-preview").is_visible())

    # Fotoğraf olmayan dosyalar
    page.click("#co-remove")
    for f in ["belge.txt", "belge.pdf"]:
        page.set_input_files("#co-photo", f"{FIX}/{f}")
        page.wait_for_timeout(200)
        check(f"{f}: fotoğraf olarak kabul edilmedi", not page.locator("#co-preview").is_visible() and "fotoğrafını" not in wa_text(href(page))[1])
        check(f"{f}: dosya alanı temizlendi", page.evaluate("document.getElementById('co-photo').files.length") == 0)

    # Türü boş gelen fotoğraf (bazı Android seçicileri)
    page.set_input_files("#co-photo", files=[{"name": "IMG_2041.jpg", "mimeType": "", "buffer": open(f"{FIX}/a.jpg", "rb").read()}])
    page.wait_for_timeout(300)
    check("Türü boş gelen .jpg fotoğraf kabul edildi", page.locator("#co-preview").is_visible())
    page.click("#co-remove")

    # Tarayıcının gösteremediği HEIC
    page.set_input_files("#co-photo", files=[{"name": "IMG_0001.HEIC", "mimeType": "image/heic", "buffer": open(f"{FIX}/iphone.heic", "rb").read()}])
    page.wait_for_timeout(500)
    check("HEIC: kırık resim gösterilmiyor", not page.locator("#co-preview").is_visible())
    check("HEIC: dosya adı ve açıklama görünüyor", page.locator("#co-file-name").is_visible() and "IMG_0001.HEIC" in page.locator("#co-file-name").text_content())
    check("HEIC: mesaja fotoğraf satırı eklendi", "fotoğrafını" in wa_text(href(page))[1])
    page.click("#co-remove")
    check("HEIC kaldırılınca açıklama gizlendi", not page.locator("#co-file-name").is_visible())

    # ---------- 6. Renkler ----------
    names = page.evaluate("[...document.querySelectorAll('#co-colors .color-swatch-btn')].map(b => b.dataset.color)")
    check("10 renk seçeneği var", len(names) == 10, names)
    for b in range(len(names)):
        btn = page.locator("#co-colors .color-swatch-btn").nth(b)
        btn.click()
        checked = page.evaluate("[...document.querySelectorAll('#co-colors [aria-checked=true]')].length")
        c = names[b]
        if c not in ("other", "Fotoğraftaki renk"):
            check(f"Renk '{c}' mesaja yazıldı", f"Renk: {c}" in wa_text(href(page))[1])
        check(f"Renk '{c}': yalnızca bir seçili", checked == 1 and btn.get_attribute("aria-checked") == "true")

    page.locator("[data-color='Fotoğraftaki renk']").click()
    check("Fotoğraf yokken 'Fotoğraftaki renk' anlamlı yazılıyor", "Renk: Beğendiğim modeldeki renk" in wa_text(href(page))[1])
    page.set_input_files("#co-photo", f"{FIX}/a.jpg")
    page.wait_for_timeout(200)
    check("Fotoğraf varken 'Fotoğraftaki renk' yazılıyor", "Renk: Fotoğraftaki renk" in wa_text(href(page))[1])
    page.click("#co-remove")

    page.locator("[data-color='other']").click()
    check("'Başka bir renk': yazı kutusu açıldı", page.locator("#co-other-color").is_visible())
    check("'Başka bir renk': imleç kutuya geçti", page.evaluate("document.activeElement.id") == "co-other-color")
    check("'Başka bir renk' boşken yer tutucu yazılıyor", "Renk: (rengi yazacağım)" in wa_text(href(page))[1])
    page.fill("#co-other-color", "  hardal sarısı  ")
    check("Yazılan renk (boşluklar kırpılarak) mesaja geçti", "Renk: hardal sarısı\n" in wa_text(href(page))[1] + "\n")
    page.locator("[data-color='Gül Kurusu']").click()
    check("Başka renge geçince yazı kutusu gizlendi", not page.locator("#co-other-color").is_visible())
    check("Başka renge geçince mesaj güncellendi", "Renk: Gül Kurusu" in wa_text(href(page))[1])

    # ---------- 7. Not alanı: özel karakterler, uzun metin, kod denemesi ----------
    tricky = "Ölçü: 30×25 cm & kulp 60 cm? #özel %50 +renk \"çift\" 'tek' 😊\nikinci satır"
    page.fill("#co-note", tricky)
    t = wa_text(href(page))[1]
    check("Özel karakterler (& ? # % + emoji Türkçe) bozulmadan gidiyor", tricky.replace("\n", "\n") in t, t)
    check("Not satırı 'Not:' ile başlıyor", "\nNot: Ölçü" in t)
    page.fill("#co-note", "   ")
    check("Sadece boşluk olan not mesaja eklenmiyor", "Not:" not in wa_text(href(page))[1])
    page.fill("#co-note", '<img src=x onerror="window.__xss=1"><script>window.__xss=1</script>')
    page.wait_for_timeout(200)
    check("Kod denemesi çalışmıyor (XSS yok)", page.evaluate("window.__xss") is None and page.locator("#co-message img").count() == 0)
    long = "uzun not " * 300
    page.fill("#co-note", long)
    check("Çok uzun not da bağlantıya giriyor", long.strip() in wa_text(href(page))[1])
    page.fill("#co-note", "")

    # Gerçek tıklama: WhatsApp yeni sekmede doğru adresle açılıyor
    page.locator("[data-color='Kiremit Tonu']").click()
    page.fill("#co-note", "Deneme")
    with ctx.expect_page() as pinfo:
        page.click("#co-send")
    newp = pinfo.value
    newp.wait_for_load_state()
    _, t = wa_text(newp.url)
    check("Gönder'e basınca WhatsApp doğru mesajla açılıyor", "Renk: Kiremit Tonu" in t and "Not: Deneme" in t, newp.url)
    newp.close()

    # ---------- 8. Klavye ve erişilebilirlik ----------
    page.click("#co-remove") if page.locator("#co-remove").is_visible() else None
    page.focus("#co-photo")
    check("Fotoğraf alanına klavyeyle gelinebiliyor", page.evaluate("document.activeElement.id") == "co-photo")
    outline = page.evaluate("getComputedStyle(document.getElementById('co-drop')).outlineStyle")
    check("Klavyeyle gelince kutu çerçeveyle belli oluyor", outline != "none", outline)
    page.locator("[data-color='Gece Mavisi']").focus()
    page.keyboard.press("Enter")
    check("Renk klavyeyle (Enter) seçilebiliyor", "Renk: Gece Mavisi" in wa_text(href(page))[1])
    check("Not alanının etiketi var", page.evaluate("document.getElementById('co-note').labels.length") == 1)
    check("Renk grubu ekran okuyucuya adlandırılmış", page.locator("#co-colors").get_attribute("aria-labelledby") == "co-color-label")
    check("Mesaj değişimi ekran okuyucuya duyuruluyor", page.locator("#co-message").get_attribute("aria-live") == "polite")
    ctx.close()

    # ---------- 9. Telefonlar ----------
    devices = {
        "iPhone SE (320px)": browser_devices["iPhone SE"],
        "iPhone 13": browser_devices["iPhone 13"],
        "Galaxy S9+ (320px)": browser_devices["Galaxy S9+"],
        "Küçük Android (360px)": {**browser_devices["Galaxy S9+"], "viewport": {"width": 360, "height": 740}},
    }
    for dname, dev in devices.items():
        ctx, page = new_page(browser, dev)
        block_external(ctx)
        goto(page)
        page.locator("#ozel-siparis").scroll_into_view_if_needed()
        sw = page.evaluate("document.documentElement.scrollWidth")
        vw = page.evaluate("window.innerWidth")
        check(f"{dname}: yatay kayma yok", sw <= vw, f"{sw} > {vw}")
        page.set_input_files("#co-photo", f"{FIX}/a.jpg")
        page.wait_for_timeout(300)
        r = page.evaluate("(() => { const c = document.querySelector('.co-card').getBoundingClientRect(); return [c.left, c.right, innerWidth]; })()")
        check(f"{dname}: kart ekrana sığıyor", r[0] >= 0 and r[1] <= r[2], r)
        small = page.evaluate("[...document.querySelectorAll('#ozel-siparis .color-swatch-btn, #co-send, #co-remove')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 32).length")
        check(f"{dname}: dokunma hedefleri yeterince büyük", small == 0, small)
        lines = page.evaluate("(() => { const b = document.getElementById('co-send'); return Math.round(b.getBoundingClientRect().height / parseFloat(getComputedStyle(b).lineHeight || 24)); })()")
        check(f"{dname}: 'WhatsApp'ta Gönder' tek satır", page.evaluate("document.getElementById('co-send').getBoundingClientRect().height") < 64)
        page.locator("#co-send").tap() if dev.get("has_touch") else None
        check(f"{dname}: JavaScript hatası yok", not [e for e in page._errs if "net::ERR_FAILED" not in e], page._errs)
        ctx.close()

    # ---------- 10. Sitenin geri kalanı bozulmadı ----------
    ctx, page = new_page(browser, viewport={"width": 1280, "height": 900})
    block_external(ctx)
    goto(page)
    cards = page.locator("#product-grid .product-card").count()
    check("Ürün kartları yükleniyor", cards > 0, cards)
    page.locator(".filter-btn[data-category='cuzdanlar']").click()
    page.wait_for_timeout(200)
    check("Kategori filtresi çalışıyor", page.locator(".filter-btn[data-category='cuzdanlar']").get_attribute("class").count("active") == 1)
    page.locator(".filter-btn[data-category='all']").click()
    page.wait_for_timeout(200)
    page.locator("#product-grid .product-card").first.click()
    page.wait_for_load_state("load")
    page.wait_for_timeout(300)
    check("Ürüne tıklayınca detay sayfası açılıyor", "urun-detay.html" in page.url, page.url)
    sws = page.locator(".color-swatch-btn")
    if sws.count() > 1:
        sws.nth(1).click()
        o = page.locator(".btn-order").first.get_attribute("href")
        check("Ürün sayfasında renk seçimi siparişe yansıyor", sws.nth(1).get_attribute("data-color") in wa_text(o)[1] if sws.nth(1).get_attribute("data-color") else True, o)
    check("Ürün sayfasında JavaScript hatası yok", not [e for e in page._errs if "net::ERR_FAILED" not in e], page._errs)
    goto(page)
    check("Sabit WhatsApp düğmesi duruyor", page.locator(".floating-whatsapp").is_visible())
    check("SSS bölümü duruyor (5 soru)", page.locator("#siparis details").count() == 5)
    ctx.close()


if __name__ == "__main__":
    items = build_site()
    check("Yayın listesinde custom-order.js var", "custom-order.js" in items, items)
    for f in ["index.html", "urun-detay.html", "main.js", "products.js", "custom-order.js", "style.css"]:
        check(f"Yayın kopyasında {f} var", os.path.exists(os.path.join(SITE, f)))
    html = open(os.path.join(REPO, "index.html")).read()
    check("CSP'de blob: izni var (önizleme için)", "img-src 'self' blob:" in html)
    check("CSP'de dış script izni açılmadı", "script-src 'self';" in html)
    check("Önbellek sürümü iki sayfada da aynı", re.findall(r"style\.css\?v=([\d.]+)", html) == re.findall(r"style\.css\?v=([\d.]+)", open(os.path.join(REPO, "urun-detay.html")).read()))
    check("Sayaç kodu açık (yanlışlıkla kapatılmadı)", 'goatcounterCode: "gkcollection"' in open(os.path.join(REPO, "main.js")).read())
    check("HTML'de satır içi onclick yok", "onclick=" not in html.lower())
    fixtures()
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(("127.0.0.1", PORT), Quiet)
    BASE = f"http://localhost:{srv.server_address[1]}"
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        browser_devices = p.devices
        browser = p.chromium.launch()
        try:
            run(browser)
        except Exception:
            check("Test çalışması yarıda kesilmedi", False, traceback.format_exc())
        browser.close()
    srv.shutdown()
    shutil.rmtree(WORK, ignore_errors=True)
    failed = [r for r in results if not r[1]]
    for name, ok, d in results:
        print(("GEÇTİ " if ok else "KALDI ") + name + ("" if ok else f"  -> {d}"))
    print(f"\n{len(results) - len(failed)}/{len(results)} test geçti")
    sys.exit(1 if failed else 0)
