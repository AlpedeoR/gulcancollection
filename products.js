/**
 * GKCollection - Ürün Veritabanı
 * 
 * Bu dosya sitedeki tüm ürünlerin bilgilerini içerir.
 * Yeni bir ürün eklemek veya mevcut ürünü düzenlemek için bu dosyadaki listeyi güncellemeniz yeterlidir.
 */

const PRODUCTS_DATA = [
    // --- 1. ÇANTALAR (GERÇEK FOTOĞRAFLI MODELLER) ---
    {
        id: "simli-makrome-geometrik-omuz-cantasi",
        name: "Simli Makrome Geometrik Omuz Çantası",
        category: "cantalar",
        categoryLabel: "Çantalar",
        price: "1000 ₺",
        image: "images/canta-simli-geometrik-bej.webp",
        images: [
            "images/canta-simli-geometrik-bej.webp",
            "images/canta-simli-geometrik-bej-2.webp",
            "images/canta-simli-geometrik-gri.webp"
        ],
        shortDesc: "Tığ işi piramit kabartma dokulu, ışıltılı simli makrome omuz çantası.",
        description: "GK Collection imzalı bu özel model, el emeği tığ işi kabartma piramit tekniği ile simli makrome ipin göz alıcı ışıltısını bir araya getiriyor. Gold metal halkalarla güçlendirilmiş el örgüsü omuz askısı sayesinde gün boyu konforlu bir kullanım sağlar. Hakiki deri GK Collection logomuz ile tamamlanmıştır.",
        dimensions: "Genişlik: 24 cm | Yükseklik: 18 cm | Askı Boyu: 65 cm",
        material: "Özel Işıltılı Simli Makrome İpi, Gold Metal Halka Bağlantılar, Deri GK Etiket",
        productionTime: "2 - 3 iş günü",
        artisanNote: "Her ürün sipariş üzerine yapılır, %100 kendi ellerimle ilmek ilmek dokuyorum.",
        colorNote: "Fotoğraflardaki Simli Şampanya/Bej ve Simli Füme/Gri renklerin yanı sıra gardırobunuza uygun dilediğiniz özel simli renkte de örülebilir.",
        colors: [
            { name: "Simli Şampanya / Bej", code: "#D4C4A8", image: "images/canta-simli-geometrik-bej.webp" },
            { name: "Simli Füme / Gri", code: "#7A8288", image: "images/canta-simli-geometrik-gri.webp" },
            { name: "Simli Gece Siyahı", code: "#1C1C1C" },
            { name: "Simli Kiremit", code: "#C87965" },
            { name: "Simli Zümrüt Yeşili", code: "#2D5A4C" }
        ],
        careInstructions: "Elde nazikçe ılık su ile yıkanmalıdır. Düz zeminde kurutunuz, çamaşır makinesinde sıkma yapmayınız.",
        badge: "Çok Satan"
    },
    {
        id: "tahta-sapli-pamuk-makrome-canta",
        name: "Tahta Saplı Doğal Pamuk Makrome Çanta",
        category: "cantalar",
        categoryLabel: "Çantalar",
        price: "1190 ₺",
        image: "images/canta-tahta-sapli-makrome.webp",
        images: [
            "images/canta-tahta-sapli-makrome.webp"
        ],
        shortDesc: "Doğal masif tahta kulplu, tok dokulu el örgüsü pamuk makrome el çantası.",
        description: "Doğallıktan ilham alan tasarımıyla kalın dokulu pamuk makrome iplik ve pürüzsüz doğal masif ahşap kulpun mükemmel uyumu. Tok duruşu ve geniş iç hacmiyle günlük kullanımda hem çok pratik hem de bohem bir şıklık sunar. Deri GK Collection logo detayıyla özel el işçiliği.",
        dimensions: "Genişlik (En): 25 cm | Yükseklik (Boy): 14 cm | Kulp Dahil: 24 cm",
        material: "%100 Pamuk Makrome İpi, Doğal Masif Ahşap Oval Kulp, Deri GK Etiket",
        productionTime: "1 hafta içinde kargoda (5 - 7 iş günü)",
        artisanNote: "Her ürün sipariş üzerine yapılır, %100 kendi ellerimle sağlam ve titiz bir işçilikle hazırlıyorum.",
        colorNote: "Doğal krem/ekru rengin haricinde dilediğiniz toprak ve pastel tonlarda da sipariş üzerine üretilebilir.",
        colors: [
            { name: "Doğal Ekru / Krem", code: "#EFE8DA", image: "images/canta-tahta-sapli-makrome.webp" },
            { name: "Toprak / Karamel", code: "#9C6644" },
            { name: "Adaçayı Yeşili", code: "#8A9A86" },
            { name: "Kiremit Tonu", code: "#C87965" },
            { name: "Mat Siyah", code: "#2B2B2B" }
        ],
        careInstructions: "Nemli bir bezle silinerek temizlenmesi tavsiye edilir. Ahşap kulp kısmının uzun süre ıslak kalmamasına özen gösteriniz.",
        badge: "Yeni Model"
    },
    {
        id: "cizgili-puf-orgu-hobo-canta",
        name: "Çift Renk Çizgili Puf Örgü Hobo Çanta",
        category: "cantalar",
        categoryLabel: "Çantalar",
        price: "1500 ₺",
        image: "images/canta-cizgili-puf-kahve.webp",
        images: [
            "images/canta-cizgili-puf-kahve.webp",
            "images/canta-cizgili-puf-ekru.webp"
        ],
        shortDesc: "Çift renkli çizgili, kabartmalı puf örgü dokulu geniş hacimli hobo omuz çantası.",
        description: "Geniş iç hacmi ve dökümlü salaş hobo formu ile gün boyu yanınızdan ayırmak istemeyeceğiniz bir tasarım. Çift renkli yatay çizgileri kabartan puf (popcorn) dikiş detayları çantaya zengin bir doku kazandırır. İç kısmındaki koruyucu kumaş astarı eşyalarınızı güvende tutar.",
        dimensions: "Genişlik: 36 cm | Yükseklik: 28 cm | Taban Derinliği: 10 cm",
        material: "Kalın Pamuk Kordon İplik, Kabartmalı Puf Dikişler, Kumaş İç Astar, Deri GK Etiket",
        productionTime: "3 - 5 iş günü",
        artisanNote: "Her ürün sipariş üzerine yapılır, %100 kendi ellerimle sevgi ve özenle örüyorum.",
        colorNote: "Fotoğraflardaki Çikolata Kahve & Ekru ve Ekru & Çikolata Kahve kombinasyonlarının yanı sıra istediğiniz çift renk kombinasyonu yapılabilir.",
        colors: [
            { name: "Çikolata Kahve & Ekru Çizgili", code: "#5C4033", image: "images/canta-cizgili-puf-kahve.webp" },
            { name: "Ekru & Çikolata Kahve Çizgili", code: "#EDE6D6", image: "images/canta-cizgili-puf-ekru.webp" },
            { name: "Kiremit & Krem Çizgili", code: "#C87965" },
            { name: "Adaçayı Yeşili & Ekru Çizgili", code: "#8A9A86" },
            { name: "Antrasit & Taş Rengi Çizgili", code: "#2B2B2B" }
        ],
        careInstructions: "Elde ılık suda nazikçe yıkanabilir. Düz zeminde kurutunuz, çamaşır suyu kullanmayınız.",
        badge: "Geniş Hacim"
    },
    {
        id: "ahsap-boncuk-sapli-sepet-canta",
        name: "Ahşap Boncuk Saplı El Örgüsü Sepet Çanta",
        category: "cantalar",
        categoryLabel: "Çantalar",
        price: "1750 ₺",
        image: "images/canta-ahsap-boncuk-sepet.webp",
        images: [
            "images/canta-ahsap-boncuk-sepet.webp"
        ],
        shortDesc: "Siyah ahşap halka ve küre boncuk saplı, tok duruşlu şık sepet çanta.",
        description: "Geometrik ve asil bir duruş! Sık dokuma tekniğiyle örülmüş tok duruşlu sepet gövde, siyah cilalı ahşap halka ve boncuklardan oluşan el yapımı çift sap ile taçlandırılmıştır. Hem elde taşımaya hem de kolda duruşa uygun ergonomik yapısıyla davetlerde ve özel günlerde göz kamaştırır.",
        dimensions: "Genişlik: 28 cm | Yükseklik: 20 cm | Taban Genişliği: 9 cm",
        material: "Dayanıklı Sık İğne Makrome Örgü, Cilalı Siyah Ahşap Boncuklar ve Halkalar, Deri GK Etiket",
        productionTime: "3 - 4 iş günü",
        artisanNote: "Her ürün sipariş üzerine yapılır, %100 kendi ellerimle tek tek boncukları dizerek hazırlıyorum.",
        colorNote: "Asil siyahın yanı sıra krem, acı kahve veya bordo renk seçenekleri mevcuttur.",
        colors: [
            { name: "Mat Asil Siyah", code: "#1C1C1C", image: "images/canta-ahsap-boncuk-sepet.webp" },
            { name: "Acı Kahve / Moka", code: "#4A3728" },
            { name: "Doğal Ekru", code: "#F5F2EB" },
            { name: "Bordo / Vişne", code: "#6B2D35" },
            { name: "Haki Yeşili", code: "#556B2F" }
        ],
        careInstructions: "Nemli bir bezle silinerek temizlenmesi önerilir. Ahşap boncukların parlaklığını korumak için yoğun sudan uzak tutunuz.",
        badge: "Özel Tasarım"
    },
    {
        id: "fiyonk-detayli-fitilli-kol-cantasi",
        name: "Fiyonk Detaylı Fitilli El Örgüsü Kol Çantası",
        category: "cantalar",
        categoryLabel: "Çantalar",
        price: "1250 ₺",
        image: "images/canta-fiyonklu-fitilli.webp",
        images: [
            "images/canta-fiyonklu-fitilli.webp"
        ],
        shortDesc: "Fitilli dikey örgü dokulu, metal halkalı ve sevimli fiyonk detaylı kol çantası.",
        description: "Dikey fitilli örgü deseni, gümüş metal halkalarla bağlanan yumuşacık örgü askısı ve ön kısmındaki el yapımı çift katmanlı fiyonk detayıyla feminen ve neşeli bir stil sunar. İster spor ister klasik kombinlerle keyifle kullanabileceğiniz özel bir parça.",
        dimensions: "Genişlik: 26 cm | Yükseklik: 22 cm | Kol Askı Boyu: 55 cm",
        material: "Fitilli Pamuklu İplik, Gümüş Metal Halka Bağlantılar, Çift Renk El Örgüsü Fiyonk, Deri GK Etiket",
        productionTime: "3 - 5 iş günü",
        artisanNote: "Her ürün sipariş üzerine yapılır, %100 kendi ellerimle özenle dikip örüyorum.",
        colorNote: "Gövde, askı ve fiyonk renklerinde dilediğiniz özel renk kombinasyonları yapılabilmektedir.",
        colors: [
            { name: "Antrasit (Fıstık Yeşili & Tarçın Fiyonk)", code: "#3A3532", image: "images/canta-fiyonklu-fitilli.webp" },
            { name: "Krem & Pudra Pembe", code: "#F7F4EE" },
            { name: "Kiremit & Bej", code: "#C87965" },
            { name: "Adaçayı Yeşili & Ekru", code: "#8A9A86" },
            { name: "Gece Siyahı & Kırmızı", code: "#1E1E1E" }
        ],
        careInstructions: "Elde soğuk su ile çitilemeden yıkanabilir. Düz zeminde kurutunuz.",
        badge: "Özel Tasarım"
    },
    {
        id: "simli-geometrik-omuz-cantasi-gri",
        name: "Simli Geometrik Omuz Çantası (Füme Gri)",
        category: "cantalar",
        categoryLabel: "Çantalar",
        price: "1000 ₺",
        image: "images/canta-simli-geometrik-gri.webp",
        images: [
            "images/canta-simli-geometrik-gri.webp",
            "images/canta-simli-geometrik-bej.webp"
        ],
        shortDesc: "Füme gri tonlarında, simli ışıltılı ve kabartma desenli tığ işi omuz çantası.",
        description: "Taş grisi ve fümenin dinginliğini simli makrome ipin zarafetiyle buluşturan model. Katmanlı tığ işi kabartma motifi çantaya üç boyutlu zengin bir görünüm kazandırır. Omuzda kaymayan örgü askısı ile gün boyu konfor sağlar.",
        dimensions: "Genişlik: 24 cm | Yükseklik: 18 cm | Askı Boyu: 65 cm",
        material: "Simli Füme Makrome İpi, Piramit Tığ İşi Kabartma, Metal Bağlantılar, Deri GK Etiket",
        productionTime: "2 - 3 iş günü",
        artisanNote: "Her ürün sipariş üzerine yapılır, %100 kendi ellerimle tek tek ilmek atarak hazırlıyorum.",
        colorNote: "Füme grinin yanı sıra şampanya bej, kömür karası veya gece mavisi seçenekleri mevcuttur.",
        colors: [
            { name: "Simli Füme / Gri", code: "#7A8288", image: "images/canta-simli-geometrik-gri.webp" },
            { name: "Simli Şampanya / Bej", code: "#D4C4A8", image: "images/canta-simli-geometrik-bej.webp" },
            { name: "Kömür Karası", code: "#24201E" },
            { name: "Gece Mavisi", code: "#1D2D44" },
            { name: "Gül Kurusu", code: "#B5838D" }
        ],
        careInstructions: "Elde yıkama önerilir. Asarak değil, düz zeminde kurutunuz.",
        badge: "Trend Model"
    }
];
