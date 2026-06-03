# -*- coding: utf-8 -*-
"""Pass 2: service offer paragraphs + blog intros -> FR; privacy Lorem -> placeholder;
delete filler team detail pages and unlink the team cards on the About page."""
import os, re, shutil

SITE = "/Users/xihuang/Desktop/Websites Files/BG Batiment/site"
DIRS = ("service", "project", "blog", "privacy-policy")

MAP = [
    # ---- service "offer" paragraphs (real marketing, shared across pages) ----
    ("Brighten your home or business with our professional lighting", "Illuminez votre intérieur ou votre local grâce à nos services d'éclairage professionnels."),
    ("Our team collaborates with you to design a lighting plan", "Notre équipe conçoit avec vous un plan d'éclairage alliant esthétique et fonctionnalité."),
    ("Our team works closely with you to design a lighting plan", "Notre équipe travaille avec vous pour concevoir un éclairage qui met en valeur votre espace."),
    ("Our experienced electricians conduct detailed assessments", "Nos électriciens expérimentés réalisent un diagnostic détaillé pour repérer les installations vétustes ou endommagées."),
    ("Our experienced electricians conduct thorough assessments", "Nos électriciens expérimentés réalisent un diagnostic complet pour cerner précisément vos besoins."),
    ("Our electricians utilize high-quality materials", "Nos électriciens utilisent des matériaux de qualité et des techniques éprouvées pour un travail fiable et durable."),
    ("Our licensed electricians are equipped to handle a wide range", "Nos électriciens qualifiés interviennent sur un large éventail de problèmes électriques."),
    ("Our skilled electricians are trained to diagnose", "Nos électriciens qualifiés diagnostiquent une grande variété de problèmes électriques."),
    ("We specialize in both new installations and upgrades to existing", "Nous réalisons aussi bien les installations neuves que la mise à niveau des réseaux existants."),
    ("We specialize in both new wiring installations and upgrading", "Nous réalisons les installations neuves comme la mise aux normes des systèmes existants."),
    ("We specialize in new wiring installations for residential", "Nous réalisons les installations électriques pour le résidentiel et le tertiaire."),
    ("We prioritize safety and adhere to all local regulations", "Nous plaçons la sécurité au premier plan et respectons toutes les réglementations en vigueur."),
    ("We prioritize safety and compliance with local codes", "Nous plaçons la sécurité au premier plan, dans le respect des normes locales."),
    ("We prioritize safety and compliance with local regulations", "Nous plaçons la sécurité au premier plan, en conformité avec la réglementation."),
    ("We conduct thorough diagnostics to identify problems", "Nous réalisons un diagnostic approfondi pour identifier les problèmes et apporter des solutions conformes."),
    ("We offer a wide variety of lighting solutions", "Nous proposons une large gamme de solutions d'éclairage, intérieures comme extérieures."),
    ("Whether you&#x27;re looking to install stylish fixtures", "Que vous souhaitiez installer de nouveaux luminaires ou moderniser votre éclairage, nous vous accompagnons."),
    # ---- blog intros (real) ----
    ("Regularly inspect electrical cords and outlets", "Inspectez régulièrement câbles et prises pour repérer tout signe d'usure ou de dommage."),
    ("Install dimmer switches and smart lighting", "Installez des variateurs et un éclairage connecté pour ajuster la luminosité et programmer vos lumières."),
    ("Check if the problem is isolated to one area", "Vérifiez si le problème touche une seule zone ou plusieurs circuits afin de cibler la panne."),
    ("An electrician with several years of experience", "Un artisan expérimenté gère efficacement la plupart des situations et anticipe les imprévus."),
    ("Regular inspections can identify potential hazards", "Des contrôles réguliers détectent les risques : fils dénudés, circuits surchargés, prises défectueuses."),
    ("If the problem persists, check the wiring", "Si le problème persiste, vérifiez le câblage ; en cas de doute, faites appel à un professionnel."),
]

PLACEHOLDER = "Contenu à venir — texte à compléter par BG Bâtiment."
LOREM2 = ["All the Lorem Ipsum generators", "There are many variations of passages",
          "The standard chunk of Lorem Ipsum", "by Cicero are also reproduced",
          ", accompanied by English versions", "It is a long-established fact",
          "reproduced below for those interested", "classical Latin literature",
          "hidden in the middle of text", "sometimes on purpose",
          "The Extremes of Good and Evil", "This book is a treatise"]

def repl(text, prefix, fr):
    return re.compile(r'>(\s*' + re.escape(prefix) + r'[^<]*)<').sub(lambda m: '>' + fr + '<', text)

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
        for prefix in LOREM2:
            t = repl(t, prefix, PLACEHOLDER)
        if t != o:
            open(fp, "w", encoding="utf-8").write(t); changed += 1
print("service/blog/privacy updated:", changed)

# delete filler team detail pages
import os.path as P
tdir = P.join(SITE, "team")
if P.isdir(tdir):
    shutil.rmtree(tdir); print("deleted team/ detail pages")

# unlink team cards on the About page (keep the cards, drop the dead links)
ap = P.join(SITE, "about", "index.html")
t = open(ap, encoding="utf-8").read()
n = len(re.findall(r'href="(?:\.\./)*team/[^"]*"', t))
t = re.sub(r'href="(?:\.\./)*team/[^"]*"', 'href="#"', t)
open(ap, "w", encoding="utf-8").write(t)
print(f"about: unlinked {n} team links")
