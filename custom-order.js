/**
 * "Aklındaki Çantayı Anlat" bölümü (#ozel-siparis)
 * Ziyaretçi fotoğraf seçer, renk işaretler, not yazar; WhatsApp mesajı hazırlanır.
 * Fotoğraf hiçbir sunucuya yüklenmez: yalnızca önizleme için tarayıcıda gösterilir.
 * wa.me bağlantısı fotoğraf taşıyamadığı için ziyaretçi fotoğrafı WhatsApp'ta kendisi ekler.
 */
(function () {
    const section = document.getElementById("ozel-siparis");
    if (!section) return;

    const PHONE = "905455946410";
    const fileInput = document.getElementById("co-photo");
    const preview = document.getElementById("co-preview");
    const empty = document.getElementById("co-drop-empty");
    const removeBtn = document.getElementById("co-remove");
    const swatches = section.querySelectorAll("#co-colors .color-swatch-btn");
    const otherInput = document.getElementById("co-other-color");
    const note = document.getElementById("co-note");
    const messageEl = document.getElementById("co-message");
    const sendBtn = document.getElementById("co-send");
    const hint = document.getElementById("co-photo-hint");
    const fileName = document.getElementById("co-file-name");
    const IMAGE_EXT = /\.(jpe?g|png|webp|gif|heic|heif|avif|bmp)$/i;

    let color = "Doğal Ekru";
    let hasPhoto = false;
    let previewUrl = null;

    function buildMessage() {
        const lines = ["Merhaba GKCollection! Aklımdaki çantayı anlatmak istiyorum."];
        let c = color;
        if (c === "other") c = otherInput.value.trim() || "(rengi yazacağım)";
        if (c === "Fotoğraftaki renk" && !hasPhoto) c = "Beğendiğim modeldeki renk";
        lines.push("Renk: " + c);
        const n = note.value.trim();
        if (n) lines.push("Not: " + n);
        if (hasPhoto) lines.push("Beğendiğim modelin fotoğrafını bu mesajın ardından gönderiyorum.");
        return lines.join("\n");
    }

    function update() {
        const msg = buildMessage();
        messageEl.textContent = msg;
        sendBtn.href = "https://wa.me/" + PHONE + "?text=" + encodeURIComponent(msg);
        hint.hidden = !hasPhoto;
    }

    fileInput.addEventListener("change", () => {
        const file = fileInput.files && fileInput.files[0];
        if (!file) return;
        // Bazı Android seçicileri türü boş verir: o zaman uzantıya bakılır.
        const isImage = file.type ? file.type.startsWith("image/") : IMAGE_EXT.test(file.name);
        if (!isImage) {
            fileInput.value = "";
            return;
        }
        if (previewUrl) URL.revokeObjectURL(previewUrl);
        previewUrl = URL.createObjectURL(file);
        fileName.hidden = true;
        preview.src = previewUrl;
        preview.hidden = false;
        empty.hidden = true;
        removeBtn.hidden = false;
        hasPhoto = true;
        update();
    });

    removeBtn.addEventListener("click", () => {
        if (previewUrl) URL.revokeObjectURL(previewUrl);
        previewUrl = null;
        fileInput.value = "";
        preview.removeAttribute("src");
        preview.hidden = true;
        fileName.hidden = true;
        empty.hidden = false;
        removeBtn.hidden = true;
        hasPhoto = false;
        update();
    });

    // Tarayıcı fotoğrafı gösteremezse (ör. bilgisayarda iPhone'un HEIC dosyası)
    // kutu boş kalmasın: dosya adı yazılır, fotoğraf yine WhatsApp'ta gönderilebilir.
    preview.addEventListener("error", () => {
        if (!hasPhoto) return;
        preview.hidden = true;
        const file = fileInput.files && fileInput.files[0];
        fileName.textContent = "Seçilen fotoğraf: " + (file ? file.name : "") + " (önizleme bu tarayıcıda gösterilemiyor, WhatsApp'ta gönderebilirsiniz)";
        fileName.hidden = false;
    });

    swatches.forEach((btn) => {
        btn.addEventListener("click", () => {
            swatches.forEach((b) => {
                b.classList.remove("active");
                b.setAttribute("aria-checked", "false");
            });
            btn.classList.add("active");
            btn.setAttribute("aria-checked", "true");
            color = btn.dataset.color;
            otherInput.hidden = color !== "other";
            if (color === "other") otherInput.focus();
            update();
        });
    });

    otherInput.addEventListener("input", update);
    note.addEventListener("input", update);
    update();
})();
