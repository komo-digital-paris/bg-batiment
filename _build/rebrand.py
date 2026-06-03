# -*- coding: utf-8 -*-
"""Rebrand the mirrored site from "Electrical" to BG Bâtiment.
- SITEWIDE: brand name, logo, contacts, nav/footer link texts, socials, copyright (all 41 pages)
- HOME: full French translation of the homepage content (index.html only)
"""
import os, re, shutil

ROOT = "/Users/xihuang/Desktop/Websites Files/BG Batiment"
SITE = os.path.join(ROOT, "site")

# 1) copy the logo into assets
shutil.copy(os.path.join(ROOT, "WhatsApp Image 2026-06-02 at 22.49.53.jpeg"),
            os.path.join(SITE, "assets", "bg-logo.jpg"))

# 2) SITEWIDE exact-string replacements
SITEWIDE = [
    # logo image + alt
    ("66f68d4db6934a352ca214dc_electrical.svg", "bg-logo.jpg"),
    ('alt="image" class="logo"', 'alt="BG Bâtiment" class="logo"'),
    ('alt="image" class="footer-logo"', 'alt="BG Bâtiment" class="footer-logo"'),
    # contact details
    ("(123) 456-7890", "+33 6 70 90 68 54"),
    ("tel:(123)456-7890", "tel:+33670906854"),
    ("info@example.com", "contact@bg-batiment.fr"),
    ("456 Elm Street, Springfield, IL 62704", "111 avenue Paul Vaillant Couturier, 93420 Villepinte"),
    ("123 Main street, city, state 2659", "Île-de-France"),
    # titles + meta
    ("Electrical - Webflow HTML website template", "BG Bâtiment"),
    ("Electrical – a modern, responsive template tailored for electricians, electrical contractors, and repair services. Showcase projects, services, and expertise with ease.",
     "BG Bâtiment — électricité, plomberie, chauffage, ventilation et climatisation en Île-de-France. Une équipe de confiance, bilingue franco-turc."),
    # nav + footer link texts
    ("Home 2", "Accueil 2"),
    (">Home </a>", ">Accueil</a>"),
    (">Home</a>", ">Accueil</a>"),
    (">About</a>", ">À propos</a>"),
    (">Projects</a>", ">Projets</a>"),
    (">Pricing</a>", ">Tarifs</a>"),
    (">Testimonials</a>", ">Avis</a>"),
    (">FAQs</a>", ">FAQ</a>"),
    (">Privacy Policy</a>", ">Confidentialité</a>"),
    (">Utility pages</h2>", ">Informations</h2>"),
    ("Request a quote", "Demander un devis"),
]

SOCIAL_RE = re.compile(r'<div class="footer-social-inline">.*?</div>', re.S)
COPY_RE   = re.compile(r'<p class="footer-copyright">.*?</p>', re.S)
COPY_NEW  = '<p class="footer-copyright">© 2026 BG Bâtiment — Tous droits réservés.</p>'

# 3) HOME-only French content (index.html)
A = "’"  # curly apostrophe used in the source text
HOME = [
    # hero
    ("<h1 class=\"hero-title\">Reliable electric services for every need</h1>",
     "<h1 class=\"hero-title\">Électricité, plomberie, chauffage &amp; climatisation de confiance</h1>"),
    ("From small repairs to large-scale installations, our licensed electricians are here to help.",
     "Du dépannage à l'installation complète, BG Bâtiment intervient dans toute l'Île-de-France. Une équipe de confiance, bilingue franco-turc."),
    (">View services</a>", ">Nos services</a>"),
    # title (home only — make it descriptive)
    ("<title>BG Bâtiment</title>",
     "<title>BG Bâtiment — Électricité, plomberie, chauffage &amp; climatisation · Île-de-France</title>"),
    # about counter
    (">Years of experience</h3>", ">Années d'expérience</h3>"),
    ("We are delivering reliable and safe electrical services.",
     "Des interventions fiables et soignées, dans les règles de l'art."),
    (">Emergency services</h3>", ">Dépannage d'urgence</h3>"),
    ("Always ready to assist with electrical issues day.",
     "Disponibles pour vos urgences, partout en Île-de-France."),
    ("class=\"about-text\">We" + A + "ve been using electrical power for our commercial properties for years. Their expertise and attention to detail are unmatched. I highly recommend them for any electrical work!</p>",
     "class=\"about-text\">BG Bâtiment réunit tous les corps d'état — électricité, plomberie, chauffage, ventilation et climatisation — pour vos travaux. Un interlocuteur unique, un accompagnement bilingue franco-turc.</p>"),
    # about split
    ("Your trusted electrical service partner", "Votre partenaire bâtiment de confiance"),
    ("Whether you need a quick repair or a full electrical installation.",
     "Que ce soit pour un dépannage rapide ou une installation complète."),
    (">Experienced professionals</div>", ">Professionnels expérimentés</div>"),
    (">Customer-first approach</div>", ">À l'écoute de nos clients</div>"),
    (">Affordable pricing</div>", ">Tarifs justes et transparents</div>"),
    (">Know more</a>", ">En savoir plus</a>"),
    (">Call us</div>", ">Appelez-nous</div>"),
    # services
    ("Comprehensive electrical services", "Nos prestations"),
    (">Air conditioning</h3>", ">Climatisation</h3>"),
    (">Heating service</h3>", ">Chauffage</h3>"),
    (">Electrical panels</h3>", ">Électricité</h3>"),
    (">View service</div>", ">Voir la prestation</div>"),
    # why us
    ("</span>Why us</div>", "</span>Pourquoi nous</div>"),
    ("Why homeowners and businesses choose us", "Pourquoi les particuliers et les pros nous choisissent"),
    (">Services completed</div>", ">Chantiers réalisés</div>"),
    (">At your door within hours</h3>", ">Chez vous en quelques heures</h3>"),
    (">Over 15+ years experience</h3>", ">Plus de 10 ans d'expérience</h3>"),
    (">Safety comes first always</h3>", ">La sécurité avant tout</h3>"),
    (">We care about you</h3>", ">À votre écoute</h3>"),
    (">Quality work done right</h3>", ">Un travail bien fait</h3>"),
    # feature
    ("Why do our customers trust us?", "Pourquoi nos clients nous font confiance"),
    (">Fast &amp; reliable service</h3>", ">Service rapide et fiable</h3>"),
    ("Our team has decades of combined experience.", "Une équipe expérimentée, tous corps d'état."),
    (">Licensed &amp; insured</h3>", ">Qualifiés et assurés</h3>"),
    ("Upfront quotes with no hidden fees.", "Des devis clairs, sans frais cachés."),
    # cta
    ("Get in touch with us today", "Contactez-nous dès aujourd'hui"),
    ("Another strong prompt encouraging visitors to take action.",
     "Devis gratuit pour vos travaux d'électricité, plomberie, chauffage et climatisation."),
    (">Contact us now</a>", ">Contactez-nous</a>"),
    # testimonials
    ("What our clients are saying", "Ce que disent nos clients"),
    ("class=\"testimonial-slider-text\">We" + A + "ve been using electrical power for our commercial properties for years. Their expertise and attention to detail are unmatched. I highly recommend them for any electrical work!</p>",
     "class=\"testimonial-slider-text\">Rénovation électrique de nos bureaux impeccable : équipe ponctuelle, soignée et de bon conseil. Je recommande vivement !</p>"),
    ("We needed an upgrade for our commercial electrical panel, and the service was seamless. The electricians explained everything clearly and completed the job efficiently.",
     "Remplacement de notre chaudière et mise aux normes : un travail propre, bien expliqué. Le service bilingue est un vrai plus."),
    ("We" + A + "ve relied on this electrical company for years. They handle all our lighting installations and repairs, and they never disappoint. Their team is knowledgeable and always responsive to our needs.",
     "Nous faisons appel à BG Bâtiment pour la plomberie et la climatisation depuis des années. Toujours réactifs, toujours professionnels."),
    ("Our factory had an urgent electrical issue, and their team came through with quick troubleshooting and repair. The level of expertise and professionalism they bring is second to none.",
     "Dépannage électrique en urgence réglé très vite. Sérieux et compétence au rendez-vous."),
    (">Amanda Reed</h3>", ">Sophie Martin</h3>"),
    (">Creative Director</div>", ">Particulière, Paris</div>"),
    (">Bryan Knight</h3>", ">Mehmet Yıldız</h3>"),
    (">CEO of Electrical</div>", ">Gérant, Villepinte</div>"),
    (">Judy Nguyen</h3>", ">Claire Dubois</h3>"),
    (">Founder</div>", ">Syndic de copropriété</div>"),
    (">John Smith</h3>", ">Ahmet Kaya</h3>"),
    (">Manager</div>", ">Responsable de site</div>"),
    # blog
    ("Latest insights &amp; tips", "Actualités &amp; conseils"),
    (">View all blogs</a>", ">Tous les articles</a>"),
    ("5 electrical safety tips every homeowner should know",
     "5 conseils de sécurité électrique pour votre logement"),
    ("How to save on your electricity bill with energy lighting",
     "Comment réduire votre facture d'énergie"),
    ("January 24, 2024", "24 janvier 2024"),
    # footer tagline
    ("You can trust expert electrical solutions for homes and businesses.",
     "Électricité, plomberie, chauffage et climatisation pour particuliers et professionnels, partout en Île-de-France."),
]

def apply(text, pairs):
    for a, b in pairs:
        text = text.replace(a, b)
    return text

home_missing = []
count = 0
for dp, _, fs in os.walk(SITE):
    for n in fs:
        if not n.endswith(".html"):
            continue
        fp = os.path.join(dp, n)
        rel = os.path.relpath(fp, SITE)
        t = open(fp, encoding="utf-8").read()
        t = apply(t, SITEWIDE)
        t = SOCIAL_RE.sub("", t)
        t = COPY_RE.sub(COPY_NEW, t)
        if rel == "index.html":
            for a, b in HOME:
                if a not in t:
                    home_missing.append(a[:45])
                t = t.replace(a, b)
        open(fp, "w", encoding="utf-8").write(t)
        count += 1

print(f"processed {count} html files")
print(f"HOME strings NOT found ({len(home_missing)}):")
for m in home_missing:
    print("   -", m)

# leftover checks
idx = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
import re as _re
eng = sorted(set(_re.findall(r'electric\w*', idx, _re.I)))
print("index.html residual 'electric*' tokens:", eng)
swleft = []
for dp, _, fs in os.walk(SITE):
    for n in fs:
        if n.endswith(".html"):
            t = open(os.path.join(dp, n), encoding="utf-8").read()
            if ("info@example.com" in t or "(123) 456-7890" in t
                    or "footer-social-inline" in t or "Electrical - Webflow" in t):
                swleft.append(os.path.relpath(os.path.join(dp, n), SITE))
print("sitewide residual files:", sorted(set(swleft)))
