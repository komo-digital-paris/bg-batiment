# -*- coding: utf-8 -*-
"""Translate the detail pages (service/project/blog/team/privacy/404) to French.
Matches text nodes by PREFIX (long strings are unique by their start), so we don't
need the full string. Real content -> proper FR; Lorem/filler -> clean FR placeholder."""
import os, re

SITE = "/Users/xihuang/Desktop/Websites Files/BG Batiment/site"
DIRS = ("service", "project", "blog", "team", "privacy-policy", "404")

# (prefix as it appears in HTML, full French replacement)
MAP = [
    # ---- shared structural (appear on many detail pages) ----
    ("Get in touch with us today", "Contactez-nous dès aujourd'hui"),
    ("Another strong prompt encouraging visitors", "Un devis gratuit pour vos travaux d'électricité, plomberie, chauffage ou climatisation."),
    ("What we offer", "Ce que nous proposons"),
    ("Why do our customers trust us?", "Pourquoi nos clients nous font confiance"),
    ("Experienced, licensed, and insured electricians", "Des professionnels qualifiés, certifiés et assurés, sur qui compter."),
    ("Prompt and dependable service you can count", "Un service ponctuel et fiable, à chaque intervention."),
    ("Transparent, upfront pricing with no hidden", "Des tarifs clairs et annoncés à l'avance, sans frais cachés."),
    ("Efficient, eco-friendly electrical solutions", "Des solutions efficaces et économes en énergie."),
    ("Tailored electrical services to meet your unique", "Des prestations adaptées à vos besoins et à vos préférences."),
    ("Commitment to safety", "Engagement sécurité"),
    ("Dedicated to ensuring the highest safety standards", "Le respect des normes de sécurité les plus strictes sur chaque chantier."),
    ("Our process", "Notre méthode"),
    ("We’ll assess your home’s electrical needs", "Nous évaluons vos besoins et établissons un devis gratuit et sans engagement."),
    ("Our electricians are quick, responsive", "Nos équipes interviennent rapidement, du petit dépannage aux gros travaux."),
    ("Our final inspection process ensures", "Un contrôle final garantit que chaque installation respecte les normes en vigueur."),
    ("View service", "Voir la prestation"),
    ("Back to home", "Retour à l'accueil"),
    ("The page you are looking for doesn", "La page que vous cherchez n'existe pas ou a été déplacée."),
    ("Our blog", "Notre blog"),
    ("01. The Challenge", "01. Le besoin"),
    ("02. The Solution", "02. La solution"),
    ("03. The Result", "03. Le résultat"),
    # ---- service detail titles ----
    ("Air conditioning", "Climatisation"),
    ("Heating service", "Chauffage"),
    ("Electrical panels", "Électricité"),
    ("Security system", "Systèmes de sécurité"),
    ("Power outlets", "Prises & branchements"),
    ("Indoor lighting", "Éclairage intérieur"),
    # ---- project titles ----
    ("Energy-efficient lighting projects", "Éclairage basse consommation"),
    ("Surge protection and panel upgrades", "Protection & mise aux normes des tableaux"),
    ("Industrial electrical system overhauls", "Rénovation d'installations industrielles"),
    ("Custom outdoor and landscape lighting", "Éclairage extérieur sur mesure"),
    ("Led lighting conversion projects", "Conversion à l'éclairage LED"),
    ("Data cabling and network setup", "Câblage réseau & informatique"),
    # ---- blog titles ----
    ("5 electrical safety tips every homeowner", "5 conseils de sécurité électrique pour votre logement"),
    ("How to save on your electricity bill", "Comment réduire votre facture d'énergie"),
    ("How to choose the right electrician", "Comment choisir le bon artisan pour vos travaux"),
    ("Common electrical problems and how to fix", "Problèmes électriques courants et comment les résoudre"),
    ("The importance of regular electrical inspections", "L'importance des contrôles électriques réguliers"),
    ("How to troubleshoot common electrical issues", "Comment diagnostiquer les pannes électriques courantes"),
    # ---- service intros ----
    ("Our expert team specializes in the installation, maintenance, and repair of various AC", "Notre équipe spécialisée installe, entretient et répare vos systèmes de climatisation, pour un confort optimal toute l'année."),
    ("We assess your space to recommend the most efficient heating", "Nous évaluons votre espace pour vous recommander la solution de chauffage la plus efficace, avec un entretien régulier à la clé."),
    ("Your electrical panel is the heart of your home", "Votre tableau électrique est le cœur de votre installation : nous le mettons aux normes, le sécurisons et le rénovons."),
    ("We ensure that your home or business is equipped with 24/7 monitoring", "Nous équipons votre logement ou votre local de systèmes de sécurité et de surveillance, avec suivi à distance."),
    ("Whether you&#x27;re adding outlets in a new room", "Que vous ajoutiez des prises dans une nouvelle pièce ou rénoviez votre installation, nous garantissons sécurité et conformité."),
    ("We work closely with you to design a lighting plan that meets your specific", "Nous concevons avec vous un plan d'éclairage adapté à vos besoins, alliant esthétique et performance."),
    # ---- project intros ----
    ("Our energy-efficient lighting projects are designed to reduce", "Nos projets d'éclairage basse consommation réduisent la consommation d'énergie tout en améliorant le confort visuel."),
    ("Protect your home or business from unexpected power surges", "Protégez votre logement ou votre local des surtensions grâce à nos solutions de protection et de mise aux normes."),
    ("Our industrial electrical system overhauls are designed to enhance", "Nos rénovations d'installations industrielles améliorent la performance et la sécurité de vos équipements."),
    ("Transform your outdoor space with custom landscape lighting", "Transformez vos extérieurs avec un éclairage paysager sur mesure qui met votre propriété en valeur."),
    ("Upgrade your lighting with our LED conversion", "Passez à l'éclairage LED grâce à nos solutions de conversion et réduisez vos coûts d'énergie."),
    ("We provide expert data cabling and network setup", "Nous réalisons le câblage réseau et informatique pour une connectivité fiable, chez vous comme en entreprise."),
]

# Lorem / filler prefixes -> clean FR placeholder
PLACEHOLDER = "Contenu à venir — texte à compléter par BG Bâtiment."
LOREM_PREFIXES = [
    "The most common business debate", "He moonlights difficult-engrossed",
    "The standard chunk of Lorem Ipsum", "reproduced below for those interested",
    "It is a long-established fact", "distracted by the readable content",
    "Speedily say has suitable disposal", "Ten questions you should answer",
    "Son agreed to others Exeter", "Existence certainly explained",
    "For who thoroughly her boy", "When our power of choice is untrammeled",
    "Temporibus autem quibusdam", "One who avoids a pain that produces",
    "which of us ever undertakes", "Avoids pleasure itself",
    "Because it is pain, but because", "All the Lorem Ipsum generators",
    "There are many variations of passages", "by Cicero are also reproduced",
    ", accompanied by English versions", "classical Latin literature from 45 BC",
    "hidden in the middle of text", "sometimes on purpose",
    "The Extremes of Good and Evil", "This book is a treatise on the theory",
]

def repl(text, prefix, fr):
    pat = re.compile(r'>(\s*' + re.escape(prefix) + r'[^<]*)<')
    return pat.sub(lambda m: '>' + fr + '<', text)

changed = 0
for dp, _, fs in os.walk(SITE):
    rel0 = os.path.relpath(dp, SITE)
    if not any(rel0 == d or rel0.startswith(d + "/") for d in DIRS):
        continue
    for f in fs:
        if f != "index.html":
            continue
        fp = os.path.join(dp, f)
        t = open(fp, encoding="utf-8").read(); o = t
        for prefix, fr in MAP:
            t = repl(t, prefix, fr)
        for prefix in LOREM_PREFIXES:
            t = repl(t, prefix, PLACEHOLDER)
        if t != o:
            open(fp, "w", encoding="utf-8").write(t); changed += 1
print("detail pages updated:", changed)
