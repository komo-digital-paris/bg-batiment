# -*- coding: utf-8 -*-
"""French translation of inner pages: footer tagline (sitewide) + About + Services + Projets."""
import os

SITE = "/Users/xihuang/Desktop/Websites Files/BG Batiment/site"

SITEWIDE = {
    "You can trust expert electrical solutions for homes and businesses.":
        "Électricité, plomberie, chauffage et climatisation pour particuliers et professionnels, partout en Île-de-France.",
}

ABOUT = {
    "About Electrical": "À propos de BG Bâtiment",
    "At Electrical, we specialize in providing top-tier electrical services for residential, commercial, and industrial clients. With years of expertise, our licensed electricians are committed to delivering safe, reliable, and efficient electrical solutions.":
        "Chez BG Bâtiment, nous réalisons vos travaux du bâtiment — électricité, plomberie, chauffage, ventilation et climatisation — pour les particuliers, les professionnels et les collectivités. Une équipe qualifiée et à votre écoute, bilingue franco-turc.",
    "Rating": "Note",
    "The values that shape our commitment to excellence": "Les valeurs qui guident notre engagement",
    "At the core of Electrical lies a set of values that guide everything we do. Integrity, precision, and accountability are the pillars of our work. We hold ourselves to the highest standards of excellence, ensuring that every project, whether big or small, meets the expectations of quality and reliability.":
        "Au cœur de BG Bâtiment, des valeurs guident chacune de nos interventions. Intégrité, précision et sens des responsabilités sont les piliers de notre travail. Nous visons l'excellence pour que chaque chantier, petit ou grand, réponde à vos exigences de qualité et de fiabilité.",
    "Our mission: creating lasting impact through quality and care": "Notre mission : un travail durable, fait avec soin",
    "At Electrical, our mission is to deliver exceptional electrical services that create a lasting impact for our clients and communities.":
        "La mission de BG Bâtiment : des prestations de qualité qui durent, au service de nos clients et de leur confort.",
    "Professional and excellence": "Professionnalisme et excellence",
    "Team and growth": "Esprit d'équipe et progression",
    "Innovation and sustainability": "Innovation et durabilité",
    "Meet our team": "Notre équipe",
    "Judy Nguyen": "Burak Demir", "Electrician": "Électricien",
    "Billy Vasquez": "Julien Moreau", "Electrical Manager": "Chef d'équipe",
    "Amanda Reed": "Elif Yıldırım", "Engineer": "Ingénieur",
    "Dennis Barrett": "Thomas Bernard", "Technician": "Technicien",
}

SERVICES = {
    "Our Services": "Nos prestations",
    "Air conditioning": "Climatisation",
    "Heating service": "Chauffage",
    "Electrical panels": "Électricité",
    "Security system": "Systèmes de sécurité",
    "Power outlets": "Prises &amp; branchements",
    "Indoor lighting": "Éclairage intérieur",
    "View service": "Voir la prestation",
}

PROJETS = {
    "Our projects": "Nos réalisations",
    "Energy-efficient lighting projects": "Éclairage basse consommation",
    "Surge protection and panel upgrades": "Protection &amp; mise aux normes des tableaux",
    "Industrial electrical system overhauls": "Rénovation d'installations industrielles",
    "Custom outdoor and landscape lighting": "Éclairage extérieur sur mesure",
    "Led lighting conversion projects": "Conversion à l'éclairage LED",
    "Data cabling and network setup": "Câblage réseau &amp; informatique",
    "Next": "Suivant",
}

def apply_to(relpath, mapping, report):
    fp = os.path.join(SITE, relpath)
    t = open(fp, encoding="utf-8").read()
    for a, b in mapping.items():
        if a not in t:
            report.append(f"{relpath}: MISSING « {a[:40]} »")
        t = t.replace(a, b)
    open(fp, "w", encoding="utf-8").write(t)

report = []

# sitewide footer tagline
n = 0
for dp, _, fs in os.walk(SITE):
    for f in fs:
        if not f.endswith(".html"):
            continue
        fp = os.path.join(dp, f)
        t = open(fp, encoding="utf-8").read(); o = t
        for a, b in SITEWIDE.items():
            t = t.replace(a, b)
        if t != o:
            open(fp, "w", encoding="utf-8").write(t); n += 1
print(f"footer tagline FR sur {n} pages")

apply_to("about/index.html", ABOUT, report)
apply_to("services/index.html", SERVICES, report)
apply_to("project/index.html", PROJETS, report)

print("MISSING:", report if report else "aucun")
# residual english check on the 3 pages
import re
for pg in ["about", "services", "project"]:
    t = open(os.path.join(SITE, pg, "index.html"), encoding="utf-8").read()
    body = re.search(r'<body.*?</footer>', t, re.S)
    txt = body.group(0) if body else t
    eng = sorted(set(re.findall(r'electric\w*|Electric\w*', txt)))
    print(f"/{pg} residual electric*:", eng)
