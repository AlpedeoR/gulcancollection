# GKCollection Geliştirme Notları & Kullanım Kılavuzu

Bu belge, GKCollection web sitesine yapılan tüm geliştirmeleri, mimari kararları, eklenen dosyaları ve sitenin nasıl çalıştığını adım adım açıklamaktadır.

---

## 📌 1. Yapılan Genel Değişiklikler ve Mimari Özeti

| Dosya | Görevi ve Yapılan Değişiklikler |
| :--- | :--- |
| **`products.js`** | **Merkezi Ürün Veritabanı:** Tüm ürünlerin (Çantalar, Cüzdanlar, Diğer) isimleri, kategorileri, fiyatları, detaylı açıklamaları, renk seçenekleri, ölçüleri ve el emeği notlarının tutulduğu dosya. |
| **`main.js`** | **İnteraktif İş Mantığı:** Kategori filtreleme, ürün kartlarına tıklanınca detay sayfasına yönlendirme, URL parametresinden ürün verisini çekip detay sayfasını oluşturma, renk seçimi ve WhatsApp sipariş şablonu oluşturma. |
| **`index.html`** | **Ana Sayfa:** Fotoğraflı karşılama alanı (Hero), Koleksiyon altındaki kategori butonları (Tümü, Çantalar, Cüzdanlar, Diğer), Hikayemiz bölümü, Nasıl Sipariş Verilir? ve SSS bölümü, yapılandırılmış İletişim alanı. |
| **`urun-detay.html`** | **Ürün Detay Sayfası:** Tıklanan ürünün açıldığı sayfa. Sayfa yolu (breadcrumbs), büyük ürün vitrini, özel el emeği garanti kutusu, renk seçici butonlar, sipariş butonları ve benzer ürünler önerisi. |
| **`style.css`** | **Tasarım & Responsive Stil:** Doğal krem (`#FDFBF7`), kiremit (`#C87965`) ve toprak tonlarıyla el emeği butik ruhunu yansıtan modern CSS kodları, mobil uyumlu hamburger menü ve ürün ızgarası. |

---

## 📂 2. Adım Adım Neden ve Nasıl Yapıldı?

### Adım 1: Merkezi Ürün Veritabanı Oluşturuldu (`products.js`)
* **Neden yapıldı?**  
  Her ürün için tek tek ayrı HTML dosyaları yazmak yerine, ürünleri tek bir merkezden yönetmek çok daha kolay ve profesyoneldir. Yeni bir ürün eklemek veya bir ürünün fiyatını/rengini değiştirmek istediğinizde sadece bu dosyadaki listeyi güncellemeniz yeterlidir.
* **Nasıl yapıldı?**  
  Ürünler 3 ana kategoride sınıflandırıldı: `cantalar`, `cuzdanlar`, `diger`.  
  Her ürüne ait `colors` dizisi, `dimensions` (ölçüler), `material` (malzeme) ve özel el emeği notları tanımlandı.
  > **Güncel durum:** İlk kurulumdaki temsili ürünler (Bohem Omuz Çantası, Mini Makrome Kartlık, Duvar Dekoru vb.) kaldırıldı. Şu an veritabanında yalnızca gerçek fotoğraflı 6 çanta var (bkz. Bölüm 7). Cüzdanlar ve Diğer kategorileri "Yakında" olarak görünüyor (bkz. Bölüm 8).

---

### Adım 2: Koleksiyon ve Kategori Filtreleme Sistemi (`index.html` & `main.js`)
* **Neden yapıldı?**  
  İstediğiniz gibi ürünleri **Koleksiyon** çatısı altında **Çantalar**, **Cüzdanlar** ve **Diğer** şeklinde sınıflandırmak için.
* **Nasıl yapıldı?**  
  - `index.html` içerisine 4 adet filtre butonu eklendi: `Tüm Ürünler`, `👜 Çantalar`, `👛 Cüzdanlar`, `✨ Diğer Tasarımlar`.
  - `main.js` içerisindeki `initProductListing()` fonksiyonu, tıklanan kategori butonunu dinler (`data-category`).
  - Sayfa yenilenmeden, seçilen kategoriye ait ürünler anında ekranda listelenir.
  - Her ürün kartında kategorisi, adı, kısa açıklaması, mevcut renk noktacıkları, fiyatı ve "İncele" butonu yer alır.

---

### Adım 3: Ürün Detay Sayfası ve URL Yönlendirmesi (`urun-detay.html`)
* **Neden yapıldı?**  
  Ürün kartına tıklandığında ilgili ürünün tüm detaylarının, büyük görselinin, ölçülerinin ve sipariş seçeneklerinin yer aldığı bir sayfaya gidilmesi gerekiyordu.
* **Nasıl yapıldı?**  
  - Ürün kartına tıklandığında tarayıcı `urun-detay.html?id=urun-id-kodu` adresine yönlenir.
  - `main.js`, URL'deki `?id=...` parametresini okur (`new URLSearchParams`).
  - Veritabanından o ID'ye ait ürünü bulur ve sayfayı sıfırdan o ürüne göre giydirir.
  - Sayfa başlığı (title) ve sayfa yolu (breadcrumbs: *Ana Sayfa > Koleksiyon > Çantalar > Ürün Adı*) otomatik güncellenir.
  - Sayfanın en altında müşterinin sitede gezmeye devam etmesi için *"Koleksiyondan Diğer Seçenekler"* (benzer ürünler) gösterilir.

---

### Adım 4: "Her Ürün Sipariş Üzerine Yapılır" Vurgusu ve Renk Seçenekleri
* **Neden yapıldı?**  
  Özellikle belirttiğiniz: *"Her ürün sipariş üzerine yapılır, %100 Kendi ellerimle yapıyorum"* vurgusunu ve farklı renk seçeneklerinin olduğunu müşteriye en güven verici şekilde göstermek için.
* **Nasıl yapıldı?**  
  1. **El Emeği Vurgu Kutusu (`artisan-guarantee-box`):**  
     Ürün detay sayfasında fiyatın hemen altına göz alıcı, sıcak tonlu özel bir kutu eklendi:
     > ✨ **Özel Sipariş & El Emeği Güvencesi**  
     > *"Her ürün sipariş üzerine yapılır, %100 kendi ellerimle yapıyorum."*  
     > Seri üretim fabrikasyon ürünler yerine, doğrudan size özel, ilmek ilmek dokunmuş benzersiz bir tasarım teslim alırsınız.
  2. **İnteraktif Renk Seçici (`color-swatches`):**  
     Ürünün sahip olduğu renkler yuvarlak renk numuneleri ve isimleriyle listelendi. Müşteri bir renge tıkladığında:
     - Seçilen rengin ismi anında güncellenir.
     - Altındaki WhatsApp sipariş butonunun mesajına seçilen renk otomatik eklenir (Örn: *"Merhaba GKCollection! Bohem Makrome Omuz Çantası ürününüz hakkında bilgi almak istiyorum. Tercih ettiğim renk: Adaçayı Yeşili."*).
  3. **Özel Renk Notu:**  
     Renk kutusunun altına *"Farklı renk ve özel ebat talepleriniz mevcuttur. Dilediğiniz özel ton için sipariş verirken belirtebilirsiniz."* notu eklendi.

---

### Adım 5: Hikayemiz ve İletişim Hazırlığı (`index.html`)
* **Neden yapıldı?**  
  Web sitesinin eksik olan hikaye bölümünü tamamlamak, el yapımı markanın sıcaklığını aktarmak ve bir sonraki adımda yapacağımız iletişim bilgilerine zemin hazırlamak için.
* **Nasıl yapıldı?**  
  - `#hikayemiz` bölümü eklenerek atölye ruhu, doğal iplikler (pamuk & jüt) ve kişiye özel üretim süreci anlatıldı.
  - Hazırlık süresi artık her ürün için ayrı tutuluyor (`products.js` içindeki `productionTime`, 2-3 iş gününden 1 haftaya kadar). Bir üründe boş bırakılırsa sayfada varsayılan olarak "3-5 iş günü" yazar.
  - `#iletisim` alanında e-posta, Instagram ve WhatsApp için hazır şablonlar oluşturuldu.

---

## 🛠️ 3. Yeni Ürün Nasıl Eklenir veya Düzenlenir?

Yeni bir ürün eklemek veya var olan bir ürünü değiştirmek için sadece **`products.js`** dosyasını açmanız yeterlidir.

Örnek ürün şablonu:
```javascript
{
    id: "yeni-canta-modeli",               // Linkte görünecek benzersiz kod
    name: "Özel Tasarım Zincirli Çanta",    // Ürün adı
    category: "cantalar",                  // "cantalar", "cuzdanlar" veya "diger"
    categoryLabel: "Çantalar",             // Ekranda yazacak kategori adı
    price: "890 ₺",                        // Fiyat
    shortDesc: "Kısa tanıtım yazısı.",
    description: "Detaylı ürün açıklaması.",
    dimensions: "Genişlik: 26 cm | Yükseklik: 18 cm",
    material: "Doğal Pamuk Kordon İp",
    productionTime: "3 - 5 iş günü",
    artisanNote: "Her ürün sipariş üzerine yapılır, %100 kendi ellerimle yapıyorum.",
    colorNote: "Farklı renk seçenekleri mevcuttur.",
    colors: [
        { name: "Ekru", code: "#F4EFE6" },
        { name: "Kiremit", code: "#C87965" },
        { name: "Siyah", code: "#2B2B2B" }
    ],
    careInstructions: "Nemli bezle temizleyiniz.",
    badge: "Yeni Model",                   // İsteğe bağlı etiket ("Çok Satan", "Yeni Model" vb.)
    image: "images/yeni-canta.webp",       // Kartta ve detay sayfasında görünen ana fotoğraf
    images: [                              // Detay sayfasındaki küçük resim galerisi
        "images/yeni-canta.webp",
        "images/yeni-canta-2.webp"
    ]
}
```

* Bir renge fotoğraf bağlamak için renk satırına `image` ekleyin: `{ name: "Kiremit", code: "#C87965", image: "images/yeni-canta-kiremit.webp" }`. Müşteri o rengi seçince ana fotoğraf değişir.
* Fotoğrafları `images/` klasörüne koyun. Dosya adında Türkçe karakter ve boşluk kullanmayın (ör. `canta-yeni-model.webp`).
* Site WebP fotoğraf kullanıyor (bkz. Bölüm 12). Yeni fotoğrafı uzun kenarı en fazla 1200 px olacak şekilde küçültüp WebP'ye çevirin (ör. [squoosh.app](https://squoosh.app), kalite ~75). Orijinal JPG'yi de yanında tutabilirsiniz. Bu işi Claude'a da yaptırabilirsiniz.
* `style.css`, `main.js` veya `products.js` değiştiğinde `index.html` ve `urun-detay.html` içindeki `?v=3.7` sürüm numarasını artırın (ör. `?v=3.8`). Yoksa müşterilerin tarayıcısı eski dosyayı göstermeye devam edebilir.

---

## 📞 4. İletişim Bilgileri Entegrasyonu (Adım Adım Açıklama)

İlettiğiniz iletişim bilgileri tüm siteye, ürün detay sayfalarına ve sipariş butonlarına entegre edildi:

* **Telefon & WhatsApp Hattı:** `0545 594 64 10`  
  * Uluslararası WhatsApp formatı: `905455946410`
  * Ürün detay sayfasındaki **"Sipariş Ver / WhatsApp'tan Yaz"** butonuna bağlandı. Müşteri butona bastığında seçtiği renk ve ürün adı otomatik olarak WhatsApp mesajına doldurulur.
  * Ana sayfada **"İletişim & Özel Sipariş Hattı"** başlığı altında öne çıkan yeşil WhatsApp iletişim kartı oluşturuldu.
  * Ekranın sağ alt köşesine her sayfada görünen **Sabit (Floating) WhatsApp Butonu** eklendi. Müşteri dilediği sayfadan tek tıkla WhatsApp'a geçip soru sorabilir.
* **Instagram Adresi:** `@gulcancollection`  
  * Doğrudan profil linki (`https://instagram.com/gulcancollection`) ile hem ürün detay sayfasına, hem ana sayfa iletişim kartlarına hem de alt bilgiye (footer) eklendi.
* **E-posta Adresi:** `alpkoz24@gmail.com`  
  * `mailto:alpkoz24@gmail.com` bağlantısıyla doğrudan e-posta programını açacak şekilde yerleştirildi.
* **Herhangi Bir Soru / İstek İçin WhatsApp Odaklı Yaklaşım:**  
  * "Whatsapp üzerinden ulaşabilirler herhangi bir soru istek için" talebiniz doğrultusunda WhatsApp, sitenin birincil iletişim kanalı haline getirildi. Soru sormak, renk danışmak ve özel sipariş vermek isteyen müşteriler için her yerde net yönlendirmeler yapıldı.

---

## 🎯 5. Sitedeki İletişim Bağlantılarını İleride Değiştirmek İsterseniz
* **`main.js` Dosyasındaki Ayar:**  
  Dosyanın en başında bulunan `SITE_CONFIG` objesi sayesinde numarayı veya kullanıcı adını tek bir yerden değiştirebilirsiniz:
  ```javascript
  const SITE_CONFIG = {
      phoneDisplay: "0545 594 64 10",
      phoneTel: "+905455946410",
      whatsappNumber: "905455946410",
      instagramHandle: "@gulcancollection",
      instagramUrl: "https://instagram.com/gulcancollection",
      email: "alpkoz24@gmail.com"
  };
  ```
* **HTML Dosyaları:**  
  `index.html` ve `urun-detay.html` içindeki footer ve iletişim kartları da bu değerlerle tam uyumlu çalışmaktadır.

---

## 🌐 6. Squarespace Domain (bygulcan.com) & GitHub Pages HTTPS (SSL) Kurulum Rehberi

Squarespace'ten aldığınız yeni alan adını (`bygulcan.com`) GitHub Pages projenize bağlamak ve güvenli bağlantı (**HTTPS - SSL**) sağlamak için izlenecek adımlar:

### A. Repoya Eklenen `CNAME` Dosyası
* Reponuzun kök dizinindeki `CNAME` dosyası `www.bygulcan.com` olarak güncellendi ve GitHub'a yüklendi.
* Bu dosya GitHub Pages'e hangi alan adına hizmet vereceğini bildirir (hem `bygulcan.com` hem de `www.bygulcan.com` olarak çalışır).

### B. Squarespace DNS Yönetiminde Eklenecek Kayıtlar (`bygulcan.com`)
Squarespace Domains kontrol panelinde (`domains.squarespace.com`) **bygulcan.com** alan adınızı seçip **"DNS Settings" (DNS Ayarları)** bölümüne gidin. Sayfada varsa varsayılan eski veya çakışan A / CNAME kayıtlarını silip şu kayıtları ekleyin:

1. **4 Adet GitHub IP Adresi (Kök Alan Adı `@` İçin A Kayıtları):**
   * **Host:** `@` | **Type:** `A` | **Data:** `185.199.108.153`
   * **Host:** `@` | **Type:** `A` | **Data:** `185.199.109.153`
   * **Host:** `@` | **Type:** `A` | **Data:** `185.199.110.153`
   * **Host:** `@` | **Type:** `A` | **Data:** `185.199.111.153`

2. **1 Adet CNAME Kaydı (`www` Alt Alan Adı İçin):**
   * **Host:** `www` | **Type:** `CNAME` | **Data:** `AlpedeoR.github.io.`

### C. GitHub Pages'te HTTPS'i Aktifleştirme
1. GitHub reponuza gidin: `https://github.com/AlpedeoR/gulcancollection` -> **Settings** -> **Pages**.
2. **Custom domain** alanında `www.bygulcan.com` yazısını doğrulayın (veya gerekiyorsa Save'e basın).
3. DNS kayıtları Squarespace tarafından dünyaya yayıldığında (genellikle 10-30 dakika içinde), GitHub otomatik olarak ücretsiz bir Let's Encrypt SSL sertifikası tanımlar ("DNS check successful" yazar).
4. Sertifika hazır olduğunda sayfadaki **"Enforce HTTPS"** kutucuğu aktif (tıklanabilir) hale gelir. Bu kutucuğu işaretleyin.
5. Artık sitenize `bygulcan.com` veya `www.bygulcan.com` üzerinden girildiğinde otomatik olarak güvenli `https://www.bygulcan.com` adresine yönlenir ve tarayıcıda kilit simgesi görünür.

---

## 👜 7. Gerçek Çanta Modelleri, Fotoğrafları ve Alternatif Renkler

Masaüstündeki çanta fotoğrafları ve bilgi notları baz alınarak gerçek ürünler siteye eklendi:

1. **Simli Makrome Geometrik Omuz Çantası (Bej & Füme Gri):**
   * Tığ işi kabartmalı piramit doku, gold metal halkalı örgü omuz askısı ve GK Collection deri etiket.
   * `images/canta-simli-geometrik-bej.jpg` ve `images/canta-simli-geometrik-gri.jpg`.
   * Simli Şampanya / Bej, Simli Füme / Gri, Gece Siyahı, Kiremit ve Zümrüt Yeşili renk seçenekleri.
   * Renk butonuna tıklandığında ana görsel ilgili renge otomatik geçiş yapar.
2. **Tahta Saplı Doğal Pamuk Makrome Çanta:**
   * Doğal masif ahşap kulp ve kalın pamuk makrome örgü.
   * `images/canta-tahta-sapli-makrome.jpg`.
   * En 25 cm, Boy 14 cm. 1 hafta içinde kargoda.
   * Doğal Ekru, Toprak Karamel, Adaçayı Yeşili, Kiremit ve Siyah renk seçenekleri.
3. **Çift Renk Çizgili Puf Örgü Hobo Çanta:**
   * Geniş hacimli, kabartmalı puf (popcorn) dikişli, kumaş astarlı hobo çanta.
   * `images/canta-cizgili-puf-kahve.jpg` ve `images/canta-cizgili-puf-ekru.jpg`.
   * Çikolata Kahve & Ekru ile Ekru & Çikolata Kahve çift renk seçenekleri ve özel ton kombinasyonları.
4. **Ahşap Boncuk Saplı El Örgüsü Sepet Çanta:**
   * Siyah cilalı ahşap halka ve küre boncuklu el yapımı sap, sık iğne tok örgü sepet form.
   * `images/canta-ahsap-boncuk-sepet.jpg`.
   * Mat Asil Siyah, Acı Kahve, Doğal Ekru, Bordo ve Haki Yeşili renk seçenekleri.
5. **Fiyonk Detaylı Fitilli El Örgüsü Kol Çantası:**
   * Fitilli dikey örgü dokusu, metal halkalı örgü askı ve çift renkli sevimli fiyonk broş.
   * `images/canta-fiyonklu-fitilli.jpg`.
   * Antrasit & Fıstık Yeşili & Tarçın, Krem & Pudra, Kiremit & Bej vb. renk kombinasyonları.
6. **Simli Geometrik Omuz Çantası (Füme Gri):**
   * `images/canta-simli-geometrik-gri.jpg`.
   * Taş grisi ve fümenin simli ışıltıyla buluştuğu popüler renk varyantı.
   * Simli Füme / Gri, Simli Şampanya / Bej, Kömür Karası, Gece Mavisi ve Gül Kurusu renk seçenekleri.

### 💰 Güncel Fiyatlar ve Hazırlık Süreleri (13 Aralık 2026 itibarıyla `products.js`)

| Ürün | Fiyat | Hazırlık süresi |
| :--- | :--- | :--- |
| Simli Makrome Geometrik Omuz Çantası | 1000 ₺ | 2 - 3 iş günü |
| Tahta Saplı Doğal Pamuk Makrome Çanta | 1190 ₺ | 1 hafta içinde kargoda |
| Çift Renk Çizgili Puf Örgü Hobo Çanta | 1500 ₺ | 3 - 5 iş günü |
| Ahşap Boncuk Saplı El Örgüsü Sepet Çanta | 1750 ₺ | 3 - 4 iş günü |
| Fiyonk Detaylı Fitilli El Örgüsü Kol Çantası | 1250 ₺ | 3 - 5 iş günü |
| Simli Geometrik Omuz Çantası (Füme Gri) | 1000 ₺ | 2 - 3 iş günü |

Fiyat değiştiğinde bu tabloyu da güncelleyin; asıl kaynak her zaman `products.js` dosyasıdır.

### 🖼️ Galeri ve Dinamik Renk-Fotoğraf Eşleşmesi
* Ürün detay sayfasında birden fazla açısı olan çantalar için küçük resim galerisi (thumbnails) eklendi.
* Müşteri renk seçeneklerinden bir renge (örneğin "Füme / Gri" veya "Ekru / Çikolata") tıkladığında çanta fotoğrafı anında o renge ait fotoğrafa dönüşmektedir.
* Ana sayfadaki "Hikayemiz" alanına tüm koleksiyonun bir arada yer aldığı stüdyo fotoğrafı (`images/canta-koleksiyon-grup.jpg`) yerleştirildi.

---

## ⏳ 8. Cüzdanlar ve Diğer Tasarımlar İçin "Yakında Beğeninize Sunulacaktır" Güncellemesi

* **Neden Yapıldı?**  
  Müşteriler fotoğrafları henüz çekilmemiş temsili ("filler") ürünleri gördüklerinde ürün fotoğraflarının açılmadığını düşünüyor ve her seferinde ürünlerin üretim aşamasında olduğunu açıklamak gerekiyordu. Bu kafa karışıklığını tamamen ortadan kaldırmak, müşterilere profesyonel bir butik deneyimi sunmak ve özel sipariş vermek isteyenleri doğrudan WhatsApp'a yönlendirmek amacıyla bu güncelleme yapıldı.

* **Nasıl Yapıldı?**
  1. **`products.js` Güncellemesi:**
     - Fotoğrafı olmayan temsili 3 cüzdan ve 3 dekorasyon ürünü veritabanından kaldırıldı.
     - Yalnızca gerçek fotoğraflı, hazır ve satıştaki 6 çanta modeli veritabanında bırakıldı.
  2. **`index.html` Kategori Rozetleri:**
     - "👛 Cüzdanlar" ve "✨ Diğer Tasarımlar" filtre butonlarının yanına şık bir `<span class="filter-badge">Yakında</span>` rozeti eklendi. Müşteri daha tıklamadan bu kategorilerin hazırlık aşamasında olduğunu görür.
  3. **`main.js` "Yakında Beğeninize Sunulacaktır" Bileşeni (`renderCategoryComingSoon`):**
     - Müşteri "Cüzdanlar" veya "Diğer Tasarımlar" butonuna tıkladığında boş bir ekran yerine atölye ruhunu yansıtan özel bir bilgilendirme kartı açılır.
     - Kart üzerinde:
       - Animasyonlu *"Atölyede Hazırlanıyor"* rozeti (yanıp sönen pulse efekti),
       - *"Yakında Beğeninize Sunulacaktır"* başlığı ve kategoriye özel açıklama,
       - Beklemek istemeyen müşteriler için *"WhatsApp'tan Özel Sipariş Danışın"* butonu (önceden hazır mesajla açılır),
       - *"👜 Çanta Koleksiyonunu İncele"* butonu (tek tıkla mevcut çantaları listeler).
  4. **Eski Link / Detay Sayfası Koruması (`showProductNotFound`):**
     - Eğer bir müşteri eski bir bağlantıdan veya geçmişten doğrudan cüzdan detay linkine girerse, "Ürün Üretim Aşamasında veya Güncelleniyor" mesajı ve WhatsApp'tan danışma butonu gösterilir.
  5. **`style.css` Tasarım ve Mobil Uyumluluk:**
     - `.category-coming-soon`, `.pulse-dot`, `.filter-badge` ve responsive stiller eklendi.
     - CSS ve JS dosyalarına `?v=3.4` önbellek yenileme sürümü verildi.

---

## 🤖 9. Claude ile Geliştirme Altyapısı (13 Aralık 2026)

* **Neden yapıldı?**  
  Siteyi Claude ile geliştirirken her yeni oturumun projeyi tanıması ve tasarım, SEO, ürün metni gibi işlerde uzman talimatlarla çalışması için.

* **Nasıl yapıldı?** ([PR #1](https://github.com/AlpedeoR/gulcancollection/pull/1))
  1. **`CLAUDE.md`:** Claude'un her oturumda okuduğu kısa proje özeti: sitenin yapısı, Türkçe çalışma, hangi skill'in ne zaman kullanılacağı.
  2. **`.claude/skills/` klasörü:** Claude'un ihtiyaç duyduğunda kullandığı hazır talimat paketleri (skill):
     - **impeccable:** Tasarım eleştirisi, cilalama, mobil uyum ve erişilebilirlik kontrolü (ör. `/impeccable critique ana sayfa`).
     - **superpowers:** Büyük işlerde önce fikir toplama, plan yazma ve adım adım uygulama; sistemli hata ayıklama; iş bitmeden doğrulama.
     - **ponytail, ponytail-review, ponytail-audit:** En az ve en sade kodla çözüm, kod incelemesi ve tüm repo taraması.
     - **seo-audit, schema:** Google görünürlüğü ve ürünlerin aramada fiyatıyla görünmesi için yapılandırılmış veri.
     - **copywriting, social:** Ürün açıklamaları ve Instagram içerikleri.
     - **find-skills:** İleride yeni skill bulmak için.
     - Kaynak depolar, sürümler ve lisanslar: `.claude/skills/KAYNAKLAR.md`. Yalnızca talimat dosyaları alındı; otomatik çalışan eklentiler (hook) bilerek eklenmedi. Tüm dosyalar eklenmeden önce okunup kontrol edildi.
  3. **Yayın ayarı düzeltmesi (`.github/workflows/static.yml`):**  
     Site, repodaki tüm dosyaları yayınlıyor. Skill dosyalarının bygulcan.com'da görünmemesi için `actions/upload-pages-artifact` sürümü v3'ten v4'e yükseltildi. v4, adı nokta ile başlayan klasörleri (`.claude`, `.vscode`) yayına almaz. Bu sürümü geri düşürmeyin.

---

## 🔌 10. Bağlı Servisler ve Barındırma Kararı (13 Aralık 2026)

* **Claude'a bağlanan servisler (connector):** Google Drive, Google Sheets, Canva ve Netlify. Örneğin ürün listesi bir tabloda tutulabilir, fotoğraflar Drive'dan alınabilir, Instagram görselleri Canva'da hazırlanabilir.
* **Barındırma (hosting) kararı:** Site **GitHub Pages**'te kalıyor; `main` dalına her push otomatik yayınlanıyor ve `www.bygulcan.com` alan adı buraya bağlı (bkz. Bölüm 6). Vercel kurulmayacak. İleride taşınma gerekirse tercih **Netlify** olacak.
* **Satış kanalları:** Site, Instagram (`@gulcancollection`) ve WhatsApp. İleride Trendyol, Hepsiburada ve Amazon düşünülüyor.

---

## 🔎 11. Google Görünürlüğü ve Ziyaretçi Sayacı (13 Aralık 2026)

* **Neden yapıldı?**  
  Google'da ve WhatsApp/Instagram paylaşımlarında sitenin düzgün görünmesi ve kaç kişinin siteye girdiğini görebilmek için.

* **Nasıl yapıldı?** ([PR #3](https://github.com/AlpedeoR/gulcancollection/pull/3), [PR #4](https://github.com/AlpedeoR/gulcancollection/pull/4), [PR #5](https://github.com/AlpedeoR/gulcancollection/pull/5))
  1. **Sayfa açıklamaları ve paylaşım önizlemesi:** Her sayfaya Google açıklaması (`meta description`) ve paylaşım önizlemesi (Open Graph) eklendi. Link paylaşılınca koleksiyon fotoğrafı görünür. Sekme ikonu: `favicon.svg`.
  2. **`sitemap.xml` ve `robots.txt`:** Google'a sitedeki sayfaları gösterir.
  3. **Ürün bilgisi (yapılandırılmış veri):** Ürün sayfası açılınca `main.js` ürünün adını, fiyatını ve fotoğrafını Google'ın anladığı biçimde (JSON-LD) sayfaya ekler. Ana sayfada işletme bilgisi (`OnlineStore`) var. Bulunamayan ürün linkleri Google'a "dizine ekleme" (noindex) olarak bildirilir.
  4. **Google Search Console doğrulaması:** `google23dc232514066cfe.html` dosyası. **Bu dosyayı silmeyin**, silinirse doğrulama düşer.
  5. **Ziyaretçi sayacı (GoatCounter):** `main.js` içindeki `SITE_CONFIG.goatcounterCode: "gkcollection"`. İstatistikler: gkcollection.goatcounter.com. Kodu boş bırakırsanız sayaç kapanır.

---

## ✨ 12. Görsel ve Mobil İyileştirmeler, Sipariş & SSS (15 Aralık 2026)

* **Neden yapıldı?**  
  Siteye ilk girenin hemen ürün görmesi, telefonda rahat gezebilmesi, sayfanın daha hızlı açılması ve "nasıl öderim, kargo ne olur" sorularına sitede cevap bulması için.

* **Nasıl yapıldı?** ([PR #6](https://github.com/AlpedeoR/gulcancollection/pull/6))
  1. **Fotoğraflı karşılama alanı:** Ana sayfanın ilk ekranına koleksiyon fotoğrafı (`images/canta-koleksiyon-grup.webp`) eklendi. Masaüstünde yazının sağında, telefonda en üstte durur. İkinci buton artık "Nasıl Sipariş Verilir?" (`#siparis`).
  2. **Telefonda 2 sütun:** 768 px altındaki ekranlarda ürünler iki sütun dizilir. Kartlarda kategori adı ve kısa açıklama gizlenir, fotoğraf 4:5 oranında gösterilir (`style.css`, mobil bölümü).
  3. **Benzer ürünler hatası düzeltildi:** Ürün sayfasının altındaki "Koleksiyondan Diğer Seçenekler" kartları boş simge yerine ürün fotoğrafını gösterir (`main.js`, `renderRelatedProducts`). Telefonda 2 sütunda boşluk kalmasın diye 3. kart gizlenir.
  4. **Hız (WebP):** Tüm ürün fotoğrafları WebP'ye çevrildi, uzun kenar 1200 px'e indirildi. Toplam boyut ~1,5 MB'tan ~0,57 MB'a düştü. `products.js` artık `.webp` dosyalarını gösteriyor. Orijinal `.jpg` dosyaları duruyor, çünkü paylaşım önizlemesi `canta-koleksiyon-grup.jpg`'yi kullanıyor. Kart fotoğrafları ekrana gelince yüklenir (`loading="lazy"`).
  5. **Nasıl Sipariş Verilir? + SSS (`#siparis`):** 3 adım (model ve renk seç → WhatsApp'tan yaz → örülür ve kargolanır) ve 5 soru. Yanıtlar onaylı bilgilerdir:
     - **Ödeme:** Havale/EFT, hesap bilgileri WhatsApp'ta sipariş onayıyla paylaşılır.
     - **Kargo:** Anlaşmalı kargo firması yok, gönderim **alıcı ödemeli**. 1 Ocak 2027'den beri 2000 ₺ ve üzeri alışverişte kargo bedava. "Genellikle 1-3 iş gününde ulaşır" ifadesi tahminidir, gerekirse değiştirin.
     - **İade (1 Ocak 2027'de yenilendi):** Sitedeki modeller listedeki renklerle alınırsa 14 gün içinde iade edilebilir. Müşterinin ölçüsü, listede olmayan renk veya özel tasarımda iade ve değişim yok. Hasarlı veya kusurlu üründe her koşulda değişim ya da iade. Google ürün verisi de (`main.js`, `hasMerchantReturnPolicy`) 14 gün der; biri değişirse diğeri de değişmeli.
     - SSS metinlerini değiştirmek için `index.html` içinde `<section id="siparis">` bölümündeki `<details>` bloklarını düzenleyin.
  6. **Menü:** Üst menüye ve alt bilgiye "Sipariş & SSS" linki eklendi. Önbellek sürümü `?v=3.7`.

* **Yayın notu:** `main`'e push sonrası GitHub Pages yayını bazen "No artifacts named github-pages" hatasıyla düşebiliyor (GitHub tarafındaki geçici bir sorun, 13 ve 15 Aralık'ta oldu). Çözüm: GitHub'da **Actions → Deploy static content to Pages → Run workflow** ile yayını elle yeniden başlatmak.

---

## 🔒 13. Güvenlik Sıkılaştırması (18 Aralık 2026)

* **Neden yapıldı?**  
  Sitede kimsenin araya kod sokamaması, yayın hattının (GitHub Actions) ele geçirilememesi ve sitede yalnızca gereken dosyaların yayınlanması için.

* **Nasıl yapıldı?**
  1. **Güvenlik politikası (CSP):** `index.html` ve `urun-detay.html` başında `Content-Security-Policy` etiketi var. Tarayıcı yalnızca sitenin kendi JavaScript dosyalarını çalıştırır; yazı tipleri Google Fonts'tan, sayaç verisi GoatCounter'a gider. **Yeni bir dış hizmet (ör. yeni bir sayaç, harita, video) eklenirse bu etikete de eklenmeli**, yoksa tarayıcı engeller.
  2. **Satır içi kod kaldırıldı:** Ürün kartlarındaki `onclick` yerine `data-href`, "Çanta Koleksiyonunu İncele" butonunda `data-switch-category` kullanılıyor; tıklamaları `main.js` içindeki `setupCardClicks()` yönetir. HTML'e `onclick="..."` yazmayın, CSP engeller.
  3. **Sayaç kodu sitede:** GoatCounter'ın `count.js` dosyası dışarıdan yüklenmiyor, `vendor/goatcounter-count.js` olarak sitenin içinde (resmi depodan v2.7.0, ISC lisansı). Böylece dış bir sunucu siteye kod veremez.
  4. **Yalnızca site dosyaları yayınlanır:** `.github/workflows/static.yml` artık sadece site dosyalarını `_site` klasörüne kopyalayıp yayınlar. `GELISTIRME_NOTLARI.md`, `CLAUDE.md`, `.claude/` siteye çıkmaz. **Siteye yeni dosya/klasör eklenirse "Collect site files" adımına da yazılmalı.**
  5. **Yayın eylemleri sabitlendi:** Actions adımları sürüm etiketi yerine sabit commit kimliğiyle çağrılır. `.github/dependabot.yml` güncellemeleri haftalık PR olarak önerir.
  6. Önbellek sürümü `?v=3.8`.

* **GitHub Pages sınırı:** Pages sunucu başlığı (header) ayarlatmıyor; bu yüzden CSP `<meta>` ile verildi ve "sitenin başka sitede çerçeve içinde açılmasını engelleme" (frame-ancestors) yapılamıyor. Sitede giriş/ödeme formu olmadığı için risk düşük.

---

## 👜 14. "Aklındaki Çantayı Anlat" Bölümü (18 Aralık 2026)

* **Neden yapıldı?**  
  Koleksiyonda olmayan bir model isteyenler, gördükleri bir çantanın fotoğrafını ve istedikleri rengi kolayca iletebilsin; sipariş yine doğrudan WhatsApp'tan gelsin.

* **Nasıl yapıldı?**
  1. **Yeni bölüm (`#ozel-siparis`):** Koleksiyon ile Hikayemiz arasında. Ziyaretçi fotoğraf seçer, renk işaretler (ürünlerdeki renklerden 8'i + "Fotoğraftaki renk" + "Başka bir renk"), isterse not yazar. Sağdaki kutuda WhatsApp mesajı canlı oluşur; "WhatsApp'ta Gönder" annenin sohbetini bu mesajla açar.
  2. **Fotoğraf hakkında:** WhatsApp bağlantısı (`wa.me`) sadece yazı taşıyabilir. Bu yüzden fotoğraf otomatik gitmez; fotoğraf seçilince "Son adım: fotoğrafı ataş simgesinden ekleyin" notu çıkar ve mesaja "fotoğrafı ardından gönderiyorum" satırı eklenir. Fotoğraf hiçbir sunucuya yüklenmez, yalnızca ziyaretçinin cihazında önizlenir.
  3. **Dosyalar:** Kod `custom-order.js` (yeni), stiller `style.css` sonunda. Yayın listesine (`static.yml`, "Collect site files") `custom-order.js` eklendi.
  4. **CSP:** Seçilen fotoğrafın önizlemesi için `img-src`'ye `blob:` eklendi. Dış bir adrese izin verilmedi.
  5. **Sağlamlık:** Tarayıcının gösteremediği fotoğraflarda (ör. bilgisayarda iPhone'un HEIC dosyası) kutuda dosya adı yazar; türü boş gelen fotoğraflar uzantısından tanınır; fotoğraf olmayan dosyalar kabul edilmez. Not alanı metin olarak işlenir, kod çalıştırmaz.
  6. **Renkleri değiştirmek için:** `index.html` içinde `id="co-colors"` altındaki düğmeler. `data-color` mesaja yazılan addır.
  7. Önbellek sürümü `style.css?v=3.9`.

* **Test:** Chrome motorunda (masaüstü, iPhone ve Android ekranları taklit edilerek) 127 otomatik kontrol geçti: yükleme ve CSP hataları, yayında eksik dosya, JPG/PNG/WebP/büyük/HEIC/türsüz/fotoğraf olmayan dosyalar, 10 rengin hepsi, özel karakterli ve çok uzun notlar, kod denemesi, klavye ve ekran okuyucu, 320–414 px telefonlarda taşma ve dokunma alanları, sitenin mevcut ürün, filtre ve ürün sayfası akışları. Yayından sonra iPhone'da (Safari) elle denendi, çalışıyor.

* **Testleri yeniden çalıştırmak:** `tests/test_site.py`. Bir kez `pip install playwright pillow` ve `python3 -m playwright install chromium`, sonra repo klasöründen `python3 tests/test_site.py`. Siteyi yayın listesiyle (`static.yml`) geçici bir klasöre kurup dener, siteye dokunmaz; `tests/` klasörü yayınlanmaz. Siteye bir değişiklik yapıldıktan sonra `main`'e göndermeden önce çalıştırılmalı.

### Hikayemiz bölümüne Gülcan'ın fotoğrafı (20 Aralık 2026)

* Hikayemiz kutusundaki tekrar eden koleksiyon görseli yerine Gülcan'ın portresi kondu: `images/gulcan-atolyede.webp` + `.jpg` (640x800, konum dahil EXIF bilgisi silinmiş). Başlık "Merhaba, ben Gülcan". Stil: `style.css` içinde `.story-img.story-portrait` (4:5 oran, en fazla 460 px yükseklik).
* İlk yayında önbellek sürümü artırılmadığı için bazı tarayıcılar eski `style.css`'i kullandı ve fotoğraf yatay, yüz kesik göründü. Önbellek sürümü `style.css?v=3.10` yapıldı.

### Google ürün verisi uyarısı (1 Ocak 2027)

* Search Console, ürün sayfalarındaki stok değerini (`availability: MadeToOrder`) geçersiz saydı; Google bu değeri tanımıyor. `main.js` içinde `InStock` yapıldı: ürünler her an sipariş edilebiliyor, "sipariş üzerine" bilgisi sayfada ve açıklamada duruyor.
* `review` ve `aggregateRating` uyarıları isteğe bağlı alanlardır. Sitede gerçek müşteri yorumu yayınlanmadan eklenmemeli; uydurma puan Google kurallarına aykırıdır.
* İade bilgisi (`hasMerchantReturnPolicy`) eklendi; aynı gün 14 gün iade olarak güncellendi. SSS'deki iade yanıtı değişirse `main.js` içindeki bu alan da değişmeli.
* Önbellek sürümü `main.js?v=3.10`.

### 2000 ₺ ve üzeri kargo bedava (1 Ocak 2027)

* Sınır ve kargo ücreti `main.js` başındaki `SITE_CONFIG` içinde (`freeShippingFrom`, `shippingFee`); ürün sayfası ve Google ürün verisi oradan okur. `index.html`'de koleksiyon başlığının altı ve SSS'deki kargo yanıtı elle yazılıdır, birlikte değişmeli. Stil: `.shipping-note`.
* Google ürün verisine kargo (`shippingDetails`) eklendi: Türkiye, en fazla 300 ₺ (kullanıcının tahmini), hazırlık süresi ürünün `productionTime` metnindeki "3 - 5 iş günü" kalıbından, kargo 1-3 gün. Bu kalıp yoksa kargo verisi eklenmez.
* Önbellek sürümü `style.css?v=3.11`, `main.js?v=3.13`.
