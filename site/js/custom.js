/* BG Bâtiment — custom JS
   1) animated counter for the "Why us" stat
   2) FR/TR language toggle (client-side, persisted in localStorage)
*/
(function () {
  /* ---------- 1. count-up ---------- */
  function fmt(n) { return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
  function animate(el) {
    var target = parseInt(el.getAttribute("data-count"), 10) || 0, dur = 1600, start = null;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(Math.floor(e * target));
      if (p < 1) requestAnimationFrame(step); else el.textContent = fmt(target);
    }
    requestAnimationFrame(step);
  }
  function initCounter() {
    var nodes = document.querySelectorAll(".whyus-counter-num[data-count]");
    if (!nodes.length) return;
    if (!("IntersectionObserver" in window)) { nodes.forEach(animate); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { animate(e.target); io.unobserve(e.target); } });
    }, { threshold: 0.4 });
    nodes.forEach(function (n) { io.observe(n); });
  }

  /* ---------- 2. FR / TR ---------- */
  var FR2TR = {
    // nav / buttons
    "Accueil": "Ana Sayfa", "Services": "Hizmetler", "Projets": "Projeler",
    "À propos": "Hakkımızda", "Contact": "İletişim", "Devis en 30 secondes": "30 saniyede teklif",
    // footer
    "Accueil 2": "Ana Sayfa 2", "Tarifs": "Fiyatlar", "Avis": "Yorumlar", "FAQ": "SSS",
    "Confidentialité": "Gizlilik", "Informations": "Bilgiler", "Pages": "Sayfalar",
    "Navigation": "Menü", "Nos prestations": "Hizmetlerimiz", "Plomberie": "Tesisat", "Ventilation": "Havalandırma",
    "Électricité, plomberie, chauffage et climatisation pour particuliers et professionnels, partout en Île-de-France.":
      "Elektrik, tesisat, ısıtma ve klima — bireyler ve profesyoneller için, tüm Île-de-France bölgesinde.",
    "© 2026 BG Bâtiment — Tous droits réservés.": "© 2026 BG Bâtiment — Tüm hakları saklıdır.",
    // hero
    "Électricité, plomberie, chauffage & climatisation de confiance":
      "Güvenilir elektrik, tesisat, ısıtma ve klima çözümleri",
    "Du dépannage à l'installation complète, BG Bâtiment intervient dans toute l'Île-de-France. Une équipe de confiance, bilingue franco-turc.":
      "Küçük onarımlardan komple kuruluma kadar, BG Bâtiment tüm Île-de-France bölgesinde hizmet verir. Güvenilir, Fransızca-Türkçe konuşan bir ekip.",
    "Nos services": "Hizmetleri görün",
    // about counter
    "Années d'expérience": "Yıllık deneyim",
    "Des interventions fiables et soignées, dans les règles de l'art.": "Kurallara uygun, güvenilir ve özenli işçilik.",
    "Dépannage d'urgence": "Acil müdahale",
    "Disponibles pour vos urgences, partout en Île-de-France.": "Acil durumlarınız için tüm Île-de-France'ta hizmetinizdeyiz.",
    "BG Bâtiment réunit tous les corps d'état — électricité, plomberie, chauffage, ventilation et climatisation — pour vos travaux. Un interlocuteur unique, un accompagnement bilingue franco-turc.":
      "BG Bâtiment tüm meslek dallarını bir arada sunar — elektrik, tesisat, ısıtma, havalandırma ve klima. Tek muhatap, Fransızca-Türkçe iki dilli destek.",
    // about split
    "Votre partenaire bâtiment de confiance": "Güvenilir yapı ortağınız",
    "Que ce soit pour un dépannage rapide ou une installation complète.": "İster hızlı bir onarım, ister komple bir kurulum olsun.",
    "Professionnels expérimentés": "Deneyimli profesyoneller",
    "À l'écoute de nos clients": "Müşteri odaklı yaklaşım",
    "Tarifs justes et transparents": "Adil ve şeffaf fiyatlar",
    "En savoir plus": "Daha fazla bilgi",
    "Appelez-nous": "Bizi arayın",
    // services
    "Nos prestations": "Hizmetlerimiz", "Climatisation": "Klima", "Chauffage": "Isıtma",
    "Électricité": "Elektrik", "Voir la prestation": "Hizmeti görün",
    // why us
    "Pourquoi nous": "Neden biz",
    "Pourquoi les particuliers et les pros nous choisissent": "Bireyler ve profesyoneller neden bizi seçiyor",
    "Chantiers réalisés": "Tamamlanan iş",
    "Chez vous en quelques heures": "Birkaç saat içinde kapınızda",
    "Plus de 10 ans d'expérience": "10 yılı aşkın deneyim",
    "La sécurité avant tout": "Önce güvenlik",
    "À votre écoute": "Sizi dinliyoruz",
    "Un travail bien fait": "İşi düzgün yaparız",
    // feature
    "Pourquoi nos clients nous font confiance": "Müşterilerimiz bize neden güveniyor",
    "Service rapide et fiable": "Hızlı ve güvenilir hizmet",
    "Une équipe expérimentée, tous corps d'état.": "Tüm meslek dallarında deneyimli bir ekip.",
    "Qualifiés et assurés": "Belgeli ve sigortalı",
    "Des devis clairs, sans frais cachés.": "Net teklifler, gizli ücret yok.",
    // cta
    "Contactez-nous dès aujourd'hui": "Bugün bizimle iletişime geçin",
    "Devis gratuit pour vos travaux d'électricité, plomberie, chauffage et climatisation.":
      "Elektrik, tesisat, ısıtma ve klima işleriniz için ücretsiz teklif.",
    "Contactez-nous": "Bize ulaşın",
    // testimonials
    "Ce que disent nos clients": "Müşterilerimiz ne diyor",
    "Rénovation électrique de nos bureaux impeccable : équipe ponctuelle, soignée et de bon conseil. Je recommande vivement !":
      "Ofislerimizin elektrik tadilatı kusursuzdu: dakik, özenli ve iyi tavsiye veren bir ekip. Kesinlikle tavsiye ederim!",
    "Remplacement de notre chaudière et mise aux normes : un travail propre, bien expliqué. Le service bilingue est un vrai plus.":
      "Kombimizin değişimi ve standartlara uygun hale getirilmesi: temiz ve iyi açıklanmış bir iş. İki dilli hizmet gerçek bir artı.",
    "Nous faisons appel à BG Bâtiment pour la plomberie et la climatisation depuis des années. Toujours réactifs, toujours professionnels.":
      "Yıllardır tesisat ve klima için BG Bâtiment'i tercih ediyoruz. Her zaman hızlı, her zaman profesyonel.",
    "Dépannage électrique en urgence réglé très vite. Sérieux et compétence au rendez-vous.":
      "Acil elektrik arızası çok hızlı çözüldü. Ciddiyet ve uzmanlık tam not.",
    "Particulière, Paris": "Bireysel müşteri, Paris", "Gérant, Villepinte": "Yönetici, Villepinte",
    "Syndic de copropriété": "Site yöneticisi", "Responsable de site": "Şantiye sorumlusu",
    // blog
    "Actualités & conseils": "Haberler & ipuçları", "Tous les articles": "Tüm yazılar",
    "5 conseils de sécurité électrique pour votre logement": "Eviniz için 5 elektrik güvenliği önerisi",
    "Comment réduire votre facture d'énergie": "Enerji faturanızı nasıl düşürürsünüz",
    "24 janvier 2024": "24 Ocak 2024",
    // --- À propos ---
    "À propos de BG Bâtiment": "BG Bâtiment Hakkında",
    "Chez BG Bâtiment, nous réalisons vos travaux du bâtiment — électricité, plomberie, chauffage, ventilation et climatisation — pour les particuliers, les professionnels et les collectivités. Une équipe qualifiée et à votre écoute, bilingue franco-turc.":
      "BG Bâtiment olarak elektrik, tesisat, ısıtma, havalandırma ve klima dahil tüm yapı işlerinizi gerçekleştiriyoruz — bireyler, profesyoneller ve kurumlar için. Nitelikli, ilgili ve Fransızca-Türkçe konuşan bir ekip.",
    "Note": "Puan",
    "Les valeurs qui guident notre engagement": "Bağlılığımıza yön veren değerler",
    "Au cœur de BG Bâtiment, des valeurs guident chacune de nos interventions. Intégrité, précision et sens des responsabilités sont les piliers de notre travail. Nous visons l'excellence pour que chaque chantier, petit ou grand, réponde à vos exigences de qualité et de fiabilité.":
      "BG Bâtiment'in merkezinde, her müdahalemize yön veren değerler vardır. Dürüstlük, hassasiyet ve sorumluluk bilinci işimizin temel taşlarıdır. Büyük ya da küçük her şantiyenin kalite ve güvenilirlik beklentilerinizi karşılaması için mükemmelliği hedefliyoruz.",
    "Notre mission : un travail durable, fait avec soin": "Misyonumuz: özenle yapılan, kalıcı işler",
    "La mission de BG Bâtiment : des prestations de qualité qui durent, au service de nos clients et de leur confort.":
      "BG Bâtiment'in misyonu: müşterilerimizin ve konforlarının hizmetinde, kalıcı ve kaliteli hizmetler sunmak.",
    "Professionnalisme et excellence": "Profesyonellik ve mükemmellik",
    "Esprit d'équipe et progression": "Ekip ruhu ve gelişim",
    "Innovation et durabilité": "Yenilik ve sürdürülebilirlik",
    "Notre équipe": "Ekibimiz",
    "Électricien": "Elektrikçi", "Chef d'équipe": "Ekip şefi", "Ingénieur": "Mühendis", "Technicien": "Tekniker",
    // --- Services ---
    "Systèmes de sécurité": "Güvenlik sistemleri", "Prises & branchements": "Priz ve bağlantılar",
    "Éclairage intérieur": "İç aydınlatma",
    // --- Projets ---
    "Nos réalisations": "Projelerimiz",
    "Éclairage basse consommation": "Düşük tüketimli aydınlatma",
    "Protection & mise aux normes des tableaux": "Pano koruma ve standartlara uygunluk",
    "Rénovation d'installations industrielles": "Endüstriyel tesisat yenileme",
    "Éclairage extérieur sur mesure": "Özel dış aydınlatma",
    "Conversion à l'éclairage LED": "LED aydınlatmaya geçiş",
    "Câblage réseau & informatique": "Ağ ve veri kablolaması",
    "Suivant": "Sonraki",
    // --- Contact ---
    "Nous sommes à votre écoute": "Sizin için buradayız",
    "Notre équipe est prête à répondre à toutes vos demandes et questions. Qu'il s'agisse d'une demande d'intervention ou d'une simple information, écrivez-nous : nous vous répondrons dans les plus brefs délais.":
      "Ekibimiz tüm talep ve sorularınızı yanıtlamaya hazır. İster bir müdahale talebi ister genel bir bilgi olsun, bize yazın: en kısa sürede size dönüş yapacağız.",
    "Adresse": "Adres", "Téléphone": "Telefon", "Email": "E-posta", "Nom": "Ad", "Envoyer": "Gönder",
    "Merci ! Votre message a bien été envoyé.": "Teşekkürler! Mesajınız başarıyla gönderildi.",
    "Oups ! Une erreur s'est produite lors de l'envoi.": "Hata! Gönderim sırasında bir sorun oluştu.",
    "Zones d'intervention": "Hizmet bölgeleri",
    "Questions fréquentes": "Sık sorulan sorular",
    "Quels sont vos horaires ?": "Çalışma saatleriniz nedir?",
    "Nous intervenons du lundi au samedi, de 8h à 19h. Un service d'urgence est aussi disponible 24h/24 et 7j/7 pour les situations critiques.":
      "Pazartesiden cumartesiye 08:00–19:00 arası hizmet veriyoruz. Acil durumlar için 7/24 acil servis de mevcuttur.",
    "Proposez-vous un service d'urgence ?": "Acil servis sunuyor musunuz?",
    "Oui, nous proposons un service d'urgence 24h/24 et 7j/7. En cas d'urgence (électricité, plomberie, chauffage…), appelez-nous : un technicien intervient au plus vite.":
      "Evet, 7/24 acil servis sunuyoruz. Acil bir durumda (elektrik, tesisat, ısıtma…) bizi arayın: bir teknisyen en kısa sürede müdahale eder.",
    "Puis-je prendre rendez-vous en ligne ?": "Online randevu alabilir miyim?",
    "Oui, contactez-nous via le formulaire du site ou appelez-nous directement pour convenir d'une intervention.":
      "Evet, site üzerindeki form aracılığıyla bizimle iletişime geçebilir veya bir müdahale planlamak için doğrudan arayabilirsiniz.",
    "Une intervention le jour même est-elle possible ?": "Aynı gün müdahale mümkün mü?",
    "Selon nos disponibilités et la nature de votre demande, une intervention le jour même est possible. Appelez-nous au":
      "Uygunluğumuza ve talebinizin niteliğine göre aynı gün müdahale mümkündür. Bizi şu numaradan arayın:",
    " : nous ferons notre maximum pour répondre à votre urgence.": " — acil durumunuza yanıt vermek için elimizden geleni yapacağız.",
    // --- Pages de détail (labels) ---
    "Ce que nous proposons": "Sunduklarımız",
    "Engagement sécurité": "Güvenlik taahhüdü",
    "Notre méthode": "Yöntemimiz",
    "Retour à l'accueil": "Ana sayfaya dön",
    "Notre blog": "Blogumuz",
    "01. Le besoin": "01. İhtiyaç", "02. La solution": "02. Çözüm", "03. Le résultat": "03. Sonuç",
    "Comment choisir le bon artisan pour vos travaux": "İşleriniz için doğru ustayı nasıl seçersiniz",
    "Problèmes électriques courants et comment les résoudre": "Sık görülen elektrik sorunları ve çözümleri",
    "L'importance des contrôles électriques réguliers": "Düzenli elektrik kontrollerinin önemi",
    "Comment diagnostiquer les pannes électriques courantes": "Sık görülen elektrik arızaları nasıl teşhis edilir",
    "Contenu à venir — texte à compléter par BG Bâtiment.": "İçerik yakında — BG Bâtiment tarafından tamamlanacak.",
    // --- Pages services (libellés) ---
    "Dépannage électrique": "Elektrik onarımı",
    "Câblage & rénovation": "Kablolama & yenileme",
    "Éclairage": "Aydınlatma",
    "Artisans qualifiés & assurés": "Belgeli & sigortalı ustalar",
    "Service fiable & ponctuel": "Güvenilir & dakik hizmet",
    "Tarifs transparents": "Şeffaf fiyatlar",
    "Solutions économes en énergie": "Enerji tasarruflu çözümler",
    "Solutions personnalisées": "Kişiye özel çözümler",
    "Planification & intervention": "Planlama & müdahale",
    "Contrôle final & garantie": "Son kontrol & garanti"
  };
  var TR2FR = {};
  Object.keys(FR2TR).forEach(function (k) { TR2FR[FR2TR[k]] = k; });

  function translate(map) {
    var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentNode, tag = p && p.nodeName;
        if (tag === "SCRIPT" || tag === "STYLE" || tag === "NOSCRIPT") return NodeFilter.FILTER_REJECT;
        return n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
      }
    });
    var nodes = [], n;
    while ((n = walker.nextNode())) nodes.push(n);
    nodes.forEach(function (node) {
      var v = node.nodeValue.trim();
      if (v && map[v] !== undefined) node.nodeValue = node.nodeValue.replace(v, map[v]);
    });
  }
  function getSaved() { try { return localStorage.getItem("bg_lang") || "fr"; } catch (e) { return "fr"; } }
  function markButtons(lang) {
    document.querySelectorAll(".lang-btn").forEach(function (b) {
      b.classList.toggle("is-active", b.getAttribute("data-setlang") === lang);
    });
  }
  function setLang(lang, save) {
    if (lang === "tr") translate(FR2TR); else translate(TR2FR);
    document.documentElement.setAttribute("lang", lang === "tr" ? "tr" : "fr");
    if (save) try { localStorage.setItem("bg_lang", lang); } catch (e) {}
    markButtons(lang);
  }
  // Event delegation so a click works the instant this script runs
  // (it is loaded BEFORE the slow Webflow CDN scripts).
  document.addEventListener("click", function (e) {
    var t = e.target, b = t && t.closest ? t.closest(".lang-btn") : null;
    if (b) setLang(b.getAttribute("data-setlang"), true);
  });
  function initReveal() {
    var cards = document.querySelectorAll(".whyus-card");
    if (!cards.length) return;
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    // Inline styles win over any (possibly cached) CSS — bulletproof reveal.
    cards.forEach(function (c, i) {
      c.style.opacity = "0";
      c.style.transform = "translateY(28px)";
      c.style.transition = "opacity .6s ease, transform .6s ease, box-shadow .3s ease";
      c.style.transitionDelay = (i * 0.06) + "s";
    });
    function reveal(c) { c.style.opacity = "1"; c.style.transform = "none"; }
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { reveal(e.target); io.unobserve(e.target); } });
      }, { threshold: 0, rootMargin: "0px 0px -8% 0px" });
      cards.forEach(function (c) { io.observe(c); });
    }
    // Safety net: never leave cards hidden even if the observer is starved.
    setTimeout(function () { cards.forEach(reveal); }, 1400);
  }
  function applyInitial() {
    var saved = getSaved();
    if (saved === "tr") translate(FR2TR);
    document.documentElement.setAttribute("lang", saved === "tr" ? "tr" : "fr");
    markButtons(saved);
    initCounter();
  }
  // Run now: the script sits after all page content, so the DOM we need is ready.
  applyInitial();
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", function () { markButtons(getSaved()); initCounter(); });
})();
