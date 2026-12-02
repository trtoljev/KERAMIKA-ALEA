#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generira statične strani za Keramika Alea."""
import hashlib, json, os

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "assets/img/manifest.json"), encoding="utf-8") as f:
    IMGS = {i["slug"]: i for i in json.load(f)}

def asset_version(rel):
    """Kratek hash datoteke za prelom predpomnilnika ob vsaki spremembi."""
    with open(os.path.join(BASE, rel), "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:8]

CSS_V = asset_version("assets/css/style.css")
CONSENT_V = asset_version("assets/js/consent.js")
SITE_V = asset_version("assets/js/site.js")

PHONE = "051 607 455"
TEL = "+38651607455"
MAIL = "keramika.alea@gmail.com"
ADDR = "Preglov trg 1, 1000 Ljubljana"

CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PHONE_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M6.6 3.5h3l1.4 4.2-2.1 1.4a12 12 0 0 0 5.9 5.9l1.4-2.1 4.3 1.4v3a2.5 2.5 0 0 1-2.7 2.5A16.5 16.5 0 0 1 4.1 6.2 2.5 2.5 0 0 1 6.6 3.5Z"/></svg>'
MAIL_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6 8.5-6"/></svg>'
PIN_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/></svg>'
CLOCK_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 1.8"/></svg>'

NAV = [
    ("storitve.html", "Storitve"),
    ("galerija.html", "Galerija"),
    ("o-nas.html", "O nas"),
    ("kontakt.html", "Kontakt"),
]

SHORT = {
    "kopalnica-nisa": "Vgradna niša v velikoformatnih ploščicah",
    "kopalnica-geberit": "Marmorne ploščice in vgradni kotliček",
    "detalj-nisa": "Detajl izreza za nišo",
    "izvedba-podboj": "Polaganje okoli podboja vrat",
    "poslovni-sanitarije": "Sanitarije v poslovnem prostoru",
    "kopalnica-umivalnik-tus": "Kopalnica z umivalnikom in tušem",
    "poslovni-fasada": "Oblaganje fasade na odrih",
    "kopalnica-marmor": "Ozka kopalnica v marmornem vzorcu",
    "poslovni-tla": "Polaganje talnih ploščic",
    "izvedba-tla": "Polaganje temnih talnih ploščic",
    "kopalnica-tus": "Walk-in tuš",
    "kopalnica-ogledalo": "Viseči umivalnik in ogledalo",
    "izvedba-mozaik": "Mozaik in priprava podlage",
    "kopalnica-tus-marmor": "Tuš v marmornih ploščicah",
    "poslovni-prostor": "Temna tla v poslovnem prostoru",
    "kopalnica-mozaik": "Stenski mozaik in viseča sanitarija",
    "detalj-umivalnik": "Vgradni keramični umivalnik",
    "kuhinja": "Kuhinjska stena in pult",
    "poslovni-tla-temna": "Dokončana tla s temnimi ploščicami",
    "detalj-tus-grelec": "Detajl tuša in grelnega telesa",
    "kopalnica-crni-marmor": "Kopalnica v črnem marmorju",
    "kopalnica-tus-umivalnik": "Kopalnica s tušem in umivalnikom",
    "kopalnica-kad-ogledalo": "Kopalnica s kadjo in osvetljenim ogledalom",
    "kopalnica-bela-marmor": "Svetla kopalnica v marmornem vzorcu",
    "poslovni-sanitarije-2": "Sanitarije v poslovnem prostoru",
    "izvedba-polaganje": "Polaganje ploščic v kopalnici",
    "kopalnica-led-ogledalo": "Moderna kopalnica z osvetljenim ogledalom",
    "kopalnica-rjavi-marmor": "Tuš v rjavem marmorju",
    "kopalnica-okno": "Kopalnica z oknom in visečo sanitarijo",
    "kopalnica-tus-streha": "Tuš s strešnim oknom",
    "kopalnica-marmor-vrata": "Marmorna kopalnica",
    "kopalnica-tus-marmor-2": "Kopalnica s tušem v marmornih ploščicah",
    "poslovni-sanitarije-3": "Sanitarije v poslovnem objektu",
    "kopalnica-tapeta": "Kopalnica s cvetlično tapeto",
}


def shot(slug, caption=None, extra=""):
    i = IMGS[slug]
    alt = i["alt"]
    cap = caption or SHORT.get(slug, alt)
    return f'''<figure class="shot {extra}" data-cat="{i['cat']}">
            <a href="assets/img/galerija/{slug}-full.webp" data-lightbox data-alt="{alt}" aria-label="Povečaj: {alt}">
              <img src="assets/img/galerija/{slug}-card.webp" alt="{alt}" width="{i['cw']}" height="{i['ch']}" loading="lazy" decoding="async">
            </a>
            <span class="shot-cap">{cap}</span>
          </figure>'''


def head(title, desc, extra=""):
    return f'''<!doctype html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6f3ec">
<meta name="author" content="Keramika Alea">
<link rel="icon" href="assets/img/brand/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="assets/img/brand/icon-192.png">
<link rel="apple-touch-icon" href="assets/img/brand/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Keramika Alea">
<meta property="og:locale" content="sl_SI">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/brand/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="assets/fonts/inter-latin-ext.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/fraunces-latin-ext.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css?v={CSS_V}">
{extra}<script src="assets/js/consent.js?v={CONSENT_V}" defer></script>
<script src="assets/js/site.js?v={SITE_V}" defer></script>
</head>
<body>'''


def header(active):
    links = "\n".join(
        f'        <a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>'
        for href, label in NAV
    )
    return f'''<a class="skip-link" href="#vsebina">Preskoči na vsebino</a>
<header class="site-header" id="siteHeader">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="Keramika Alea – domov">
      <img class="brand-logo" src="assets/img/brand/logo.webp" alt="Logotip Keramika Alea" width="725" height="592">
      <span class="brand-text"><strong>Keramika Alea</strong><span>Keramičarstvo · Ljubljana</span></span>
    </a>
    <nav class="nav" id="primaryNav" aria-label="Glavna navigacija">
{links}
    </nav>
    <div class="header-actions">
      <a class="header-phone" href="tel:{TEL}">{PHONE_ICON}<span>{PHONE}</span></a>
      <a class="btn btn--primary btn--sm" href="kontakt.html">Povpraševanje</a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primaryNav" aria-label="Odpri meni"><span></span></button>
    </div>
  </div>
</header>'''


FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="index.html" aria-label="Keramika Alea – domov">
          <img class="brand-logo" src="assets/img/brand/logo.webp" alt="" width="725" height="592" loading="lazy">
          <span class="brand-text"><strong>Keramika Alea</strong><span>Keramičarstvo · Ljubljana</span></span>
        </a>
        <p>Keramičarstvo, zidarska dela in vodovodne inštalacije. Kopalnice, kuhinje in poslovni prostori v Ljubljani in okolici.</p>
      </div>
      <div class="footer-col">
        <h3>Storitve</h3>
        <ul>
          <li><a href="storitve.html#prenova-kopalnic">Prenova kopalnic</a></li>
          <li><a href="storitve.html#polaganje-ploscic">Polaganje ploščic</a></li>
          <li><a href="storitve.html#kuhinje">Kuhinje</a></li>
          <li><a href="storitve.html#poslovni-prostori">Poslovni prostori</a></li>
          <li><a href="storitve.html#vodovodne-instalacije">Vodovodne inštalacije</a></li>
          <li><a href="storitve.html#zidarska-dela">Zidarska dela</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>Podjetje</h3>
        <ul>
          <li><a href="o-nas.html">O nas</a></li>
          <li><a href="galerija.html">Galerija</a></li>
          <li><a href="kontakt.html">Kontakt</a></li>
          <li><a href="pravno-obvestilo.html">Pravno obvestilo</a></li>
          <li><a href="zasebnost.html">Politika zasebnosti</a></li>
          <li><a href="piskotki.html">Politika piškotkov</a></li>
        </ul>
      </div>
      <div class="footer-col footer-contact">
        <h3>Kontakt</h3>
        <ul>
          <li>{PIN_ICON}<span>{ADDR}</span></li>
          <li>{PHONE_ICON}<a href="tel:{TEL}">{PHONE}</a></li>
          <li>{MAIL_ICON}<a href="mailto:{MAIL}">{MAIL}</a></li>
          <li>{CLOCK_ICON}<span>Dela po dogovoru</span></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© <span data-year>2026</span> Keramika Alea · Vse pravice pridržane.</p>
      <p>Davčna št. 47475277 · Matična št. 6876013</p>
      <nav class="footer-legal" aria-label="Pravne povezave">
        <a href="pravno-obvestilo.html">Pravno obvestilo</a>
        <a href="zasebnost.html">Zasebnost</a>
        <a href="piskotki.html">Piškotki</a>
        <button type="button" data-consent-open>Nastavitve piškotkov</button>
      </nav>
    </div>
  </div>
</footer>'''

COOKIE = '''<div class="cookie" id="cookieBanner" role="region" aria-label="Obvestilo o piškotkih" hidden>
  <div class="cookie-inner">
    <div>
      <h2>Piškotki</h2>
      <p>Piškotke uporabljamo le za shranjevanje vaše izbire. Zemljevid naložimo samo, če privolite. <a href="piskotki.html">Več o piškotkih</a>.</p>
    </div>
    <div class="cookie-actions">
      <button class="btn btn--light btn--sm" type="button" data-consent-choice="all">Sprejmi vse</button>
      <button class="btn btn--outline-light btn--sm" type="button" data-consent-choice="necessary">Samo nujni</button>
      <button class="cookie-link" type="button" data-consent-open>Nastavitve</button>
    </div>
  </div>
</div>

<dialog class="consent-dialog" id="consentDialog" aria-labelledby="consentTitle">
  <div class="consent-body">
    <h2 id="consentTitle">Nastavitve piškotkov</h2>
    <p>Vi odločate, katere vsebine se naložijo. Nujne nastavitve omogočajo delovanje strani in jih ni mogoče izklopiti.</p>
    <div class="consent-row">
      <div>
        <h3>Nujni</h3>
        <p>Shranjevanje vaše izbire glede piškotkov, da se obvestilo ne prikaže ob vsakem obisku.</p>
      </div>
      <label class="switch"><input type="checkbox" checked disabled aria-label="Nujni piškotki so vedno omogočeni"><span></span></label>
    </div>
    <div class="consent-row">
      <div>
        <h3>Zunanje vsebine</h3>
        <p>Zemljevid OpenStreetMap na kontaktni strani. Ob nalaganju lahko ponudnik nastavi svoje piškotke.</p>
      </div>
      <label class="switch"><input type="checkbox" id="consentExternal"><span></span></label>
    </div>
    <div class="consent-row" id="consentAnalyticsRow" hidden>
      <div>
        <h3>Anonimna analitika</h3>
        <p>Osnovna statistika obiska brez sledenja posameznikom.</p>
      </div>
      <label class="switch"><input type="checkbox" id="consentAnalytics"><span></span></label>
    </div>
    <div class="consent-actions">
      <button class="btn btn--primary btn--sm" type="button" data-consent-save-custom>Shrani izbiro</button>
      <button class="btn btn--ghost btn--sm" type="button" data-consent-save-necessary>Samo nujni</button>
      <button class="btn btn--ghost btn--sm" type="button" data-consent-close>Prekliči</button>
    </div>
  </div>
</dialog>'''


def shell(title, desc, body, active="", extra=""):
    return head(title, desc, extra) + "\n" + header(active) + "\n" + body + "\n" + FOOTER + "\n" + COOKIE + "\n</body>\n</html>\n"


# ---------------------------------------------------------------- INDEX
services = [
    ("01", "prenova-kopalnic", "Prenova kopalnic",
     "Od rušenja in inštalacij do hidroizolacije, ploščic in montaže opreme. Celotna prenova v osmih dneh.",
     '<path d="M4 12h16v3.5a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V12Z"/><path d="M7.5 12V6.5a2 2 0 0 1 4 0"/><path d="M4 19.5l-1 2M20 19.5l1 2"/>'),
    ("02", "polaganje-ploscic", "Polaganje ploščic",
     "Veliki formati, mozaiki ter imitacije kamna in lesa. Natančni izrezi in poravnane fuge.",
     '<rect x="3" y="3" width="7.5" height="7.5" rx="1"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1"/>'),
    ("03", "kuhinje", "Kuhinje in bivalni prostori",
     "Kuhinjske stene, pulti, talne obloge in prehodi med prostori.",
     '<path d="M3 10h18"/><path d="M5 10V6.5h14V10"/><path d="M7 10v10M17 10v10"/><path d="M10 14.5h4"/>'),
    ("04", "poslovni-prostori", "Poslovni prostori",
     "Pisarne, lokali in sanitarije. Izvedba po fazah, prilagojena obratovanju.",
     '<rect x="4" y="3" width="9" height="18" rx="1"/><path d="M13 9h6a1 1 0 0 1 1 1v11"/><path d="M3 21h18"/><path d="M7.5 7.5h2M7.5 11.5h2M7.5 15.5h2M16 12.5h1M16 16.5h1"/>'),
    ("05", "vodovodne-instalacije", "Vodovodne inštalacije",
     "Priklopi, kotlički, pipe, bojlerji, odtoki in manjša popravila.",
     '<path d="M12 3.5s5.5 5.8 5.5 9.5a5.5 5.5 0 0 1-11 0C6.5 9.3 12 3.5 12 3.5Z"/><path d="M9.5 13.5a2.5 2.5 0 0 0 2.5 2.5"/>'),
    ("06", "zidarska-dela", "Zidarska dela in sanacije",
     "Izravnave, ometi, zapiranje prebojev, fugiranje in tesnjenje.",
     '<path d="M3 6.5h18M3 12h18M3 17.5h18"/><path d="M8 6.5v5.5M16 6.5v5.5M12 12v5.5M8 17.5v3M16 17.5v3"/>'),
]

service_cards = "\n".join(
    f'''        <a class="service reveal" href="storitve.html#{sid}">
          <div class="service-top"><span class="service-num">{num}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">{icon}</svg></div>
          <h3>{name}</h3>
          <p>{text}</p>
          <span class="service-more">Več o storitvi {ARROW}</span>
        </a>'''
    for num, sid, name, text, icon in services
)

steps = [
    ("01", "Pogovor in ogled", "Poveste, kaj želite. Ogledamo si prostor, izmerimo in svetujemo pri materialu."),
    ("02", "Predračun in termin", "Prejmete predračun z obsegom del in okvirnim datumom začetka."),
    ("03", "Priprava in zaščita", "Rušenje, odvoz odpadka in zaščita površin, ki ostanejo."),
    ("04", "Izvedba", "Inštalacije, zidarska priprava, hidroizolacija in polaganje keramike."),
    ("05", "Predaja", "Fugiranje, silikoniranje, čiščenje in skupni pregled."),
]
steps_html = "\n".join(
    f'''          <li class="step">
            <span class="step-num">{num}</span>
            <h3>{title}</h3>
            <p>{text}</p>
          </li>'''
    for num, title, text in steps
)

faq_home = [
    ("Koliko časa traja prenova kopalnice?",
     "Celovito prenovo kopalnice izvedemo v osmih delovnih dneh. Končni rok potrdimo po ogledu – odvisen je od obsega del in dobavljivosti materiala."),
    ("Prevzamete tudi manjša dela?",
     "Da. Polaganje posameznih površin, fugiranje, sanacije in manjša vodovodna dela izvajamo tudi brez celovite prenove."),
    ("Ali dobavite material?",
     "Material lahko svetujemo in dostavimo, lahko pa ga zagotovite sami. Pri izbiri pomagamo glede formata, protizdrsnosti in vzdrževanja."),
    ("Kje izvajate dela?",
     "V Ljubljani in okolici. Za večje projekte se dogovorimo tudi za druge lokacije."),
    ("Ali je cena fiksna?",
     "Predračun pripravimo po ogledu. Cena se spremeni le, če se med delom spremeni obseg – vsako spremembo potrdimo vnaprej."),
]
faq_home_html = "\n".join(
    f'''            <details>
              <summary>{q}</summary>
              <p>{a}</p>
            </details>'''
    for q, a in faq_home
)

index_body = f'''<main id="vsebina">
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Keramičarstvo · Ljubljana in okolica</p>
      <h1>Kopalnica, dokončana <em>v&nbsp;osmih dneh.</em></h1>
      <p class="lead">Rušenje, vodovodne inštalacije, zidarska priprava in keramika – vse z eno ekipo in enim dogovorom. Od prve meritve do zadnje fuge.</p>
      <div class="hero-actions">
        <a class="btn btn--primary" href="kontakt.html">Pošlji povpraševanje {ARROW}</a>
        <a class="btn btn--ghost" href="galerija.html">Poglejte naša dela</a>
      </div>
      <ul class="hero-facts">
        <li>{CHECK} Celovita prenova v 8 dneh</li>
        <li>{CHECK} Ena ekipa za vsa dela</li>
        <li>{CHECK} Jasna cena pred začetkom</li>
      </ul>
    </div>
    <div class="hero-media">
      <figure class="hero-frame">
        <img src="assets/img/hero-758.webp" srcset="assets/img/hero-758.webp 758w, assets/img/hero-1200.webp 1200w" sizes="(min-width: 900px) 44vw, 92vw" alt="Končana kopalnica s tušem, umivalnikom in velikoformatnimi ploščicami" width="758" height="948" fetchpriority="high" decoding="async">
      </figure>
      <div class="hero-badge"><strong>8</strong><span><b>dni</b>za celovito prenovo kopalnice</span></div>
    </div>
  </div>
</section>

<div class="ticker" aria-hidden="true">
  <div class="ticker-track">
    <span>Prenova kopalnic</span><span>Polaganje ploščic</span><span>Kuhinje</span><span>Poslovni prostori</span><span>Vodovodne inštalacije</span><span>Zidarska dela</span><span>Fugiranje in sanacije</span><span>Ljubljana in okolica</span>
    <span>Prenova kopalnic</span><span>Polaganje ploščic</span><span>Kuhinje</span><span>Poslovni prostori</span><span>Vodovodne inštalacije</span><span>Zidarska dela</span><span>Fugiranje in sanacije</span><span>Ljubljana in okolica</span>
  </div>
</div>

<section class="section" id="storitve">
  <div class="wrap">
    <div class="section-head reveal">
      <div>
        <p class="section-index"><b>01</b> Storitve</p>
        <h2>Vse, kar kopalnica ali prostor potrebuje.</h2>
      </div>
      <p class="lead">Prevzamemo lahko celoten projekt ali le del del. Vedno z jasnim obsegom, rokom in ceno.</p>
    </div>
    <div class="services-grid">
{service_cards}
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head reveal">
      <div>
        <p class="section-index"><b>02</b> Postopek</p>
        <h2>Pet korakov do predane kopalnice.</h2>
      </div>
      <p class="lead">Vnaprej veste, kaj sledi in kdaj. Brez presenečenj na računu.</p>
    </div>
    <ol class="steps">
{steps_html}
    </ol>
  </div>
</section>

<section class="section section--white">
  <div class="wrap">
    <div class="section-head reveal">
      <div>
        <p class="section-index"><b>03</b> Galerija</p>
        <h2>Rezultat, ki ga vidite vsak dan.</h2>
      </div>
      <p class="lead">Izbor iz naših izvedb – od majhnih kopalnic do večjih poslovnih površin.</p>
    </div>
    <div class="masonry masonry--grid">
          {shot("kopalnica-umivalnik-tus")}
          {shot("kopalnica-tus-marmor")}
          {shot("kuhinja", extra="shot--focus-left")}
          {shot("poslovni-fasada")}
          {shot("detalj-umivalnik")}
          {shot("kopalnica-tus")}
    </div>
    <div class="gallery-foot">
      <a class="btn btn--ghost" href="galerija.html">Vsa dela v galeriji {ARROW}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <figure class="split-media reveal">
      <img src="assets/img/o-nas-757.webp" srcset="assets/img/o-nas-560.webp 560w, assets/img/o-nas-757.webp 757w" sizes="(min-width: 900px) 44vw, 92vw" alt="Kopalnica z visečim umivalnikom, ogledalom in marmornimi ploščicami" width="757" height="946" loading="lazy" decoding="async">
    </figure>
    <div class="split-copy reveal">
      <p class="section-index"><b>04</b> O nas</p>
      <h2>Delo, ki zdrži tudi po letih.</h2>
      <p>Keramika Alea je ljubljansko podjetje Milenka Savića. Ukvarjamo se z adaptacijami stanovanj, hiš in poslovnih prostorov, naša posebnost pa so kopalnice – od rušenja in vodovodnih inštalacij do zidarskih del in polaganja keramike.</p>
      <p>Material svetujemo, dostavimo in vgradimo. Delo prevzamemo kot celoto, zato ni usklajevanja med različnimi izvajalci.</p>
      <ul class="checklist">
        <li>{CHECK} En izvajalec od prvega ogleda do predaje</li>
        <li>{CHECK} Predračun in rok, potrjena pred začetkom</li>
        <li>{CHECK} Zaščita prostorov in čiščenje po zaključku</li>
        <li>{CHECK} Nasvet za nego in vzdrževanje ploščic</li>
      </ul>
      <a class="link-arrow" href="o-nas.html">Več o podjetju {ARROW}</a>
    </div>
  </div>
</section>

<section class="section section--dark band">
  <div class="wrap band-inner">
    <div class="reveal">
      <p class="eyebrow">Naša merila</p>
      <h2>Tri stvari, ki jih ne prepustimo naključju.</h2>
      <p>Kakovost kopalnice se ne vidi le v vzorcu ploščic. Vidi se v ravnini, v fugah in v tem, kako se stene srečajo s tlemi.</p>
    </div>
    <div class="band-facts reveal">
      <div class="band-fact"><strong>Rok</strong><span>Celovita prenova kopalnice je izvedena v osmih delovnih dneh. Termin potrdimo vnaprej.</span></div>
      <div class="band-fact"><strong>Ravnina</strong><span>Priprava podlage, hidroizolacija in lepljenje po pravilih stroke – brez votlih mest in odstopanj.</span></div>
      <div class="band-fact"><strong>Detajl</strong><span>Niše, police, izrezi in fuge, poravnani z linijami prostora.</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap faq-layout">
    <div class="faq-intro reveal">
      <p class="section-index"><b>05</b> Vprašanja</p>
      <h2>Kar naročniki najpogosteje vprašajo.</h2>
      <p class="lead">Če vašega vprašanja ni na seznamu, nas preprosto pokličite.</p>
      <p class="faq-phone"><a class="link-arrow" href="tel:{TEL}">{PHONE_ICON} {PHONE}</a></p>
    </div>
    <div class="faq reveal">
{faq_home_html}
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="cta reveal">
      <div>
        <p class="eyebrow">Povpraševanje</p>
        <h2>Povejte nam, kaj načrtujete.</h2>
        <p>Pošljite opis in nekaj fotografij prostora. Predlagali bomo obseg del in se dogovorili za ogled.</p>
      </div>
      <div class="cta-actions">
        <a class="cta-phone" href="tel:{TEL}">{PHONE_ICON} {PHONE}</a>
        <a class="btn btn--light" href="kontakt.html">Pošlji povpraševanje {ARROW}</a>
        <span class="cta-note">Ljubljana in okolica · Dela po dogovoru</span>
      </div>
    </div>
  </div>
</section>
</main>'''

jsonld = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HomeAndConstructionBusiness",
  "name": "Keramika Alea",
  "legalName": "KERAMIKA ALEA, zaključna gradbena dela, Milenko Savić s.p.",
  "description": "Keramičarstvo, zidarska dela in vodovodne inštalacije. Prenova kopalnic, polaganje ploščic, kuhinje in poslovni prostori v Ljubljani in okolici.",
  "telephone": "+38651607455",
  "email": "keramika.alea@gmail.com",
  "image": "assets/img/brand/og.jpg",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Preglov trg 1",
    "postalCode": "1000",
    "addressLocality": "Ljubljana",
    "addressCountry": "SI"
  },
  "areaServed": {
    "@type": "City",
    "name": "Ljubljana"
  },
  "priceRange": "€€",
  "knowsAbout": ["prenova kopalnic", "polaganje keramičnih ploščic", "vodovodne inštalacije", "zidarska dela"]
}
</script>
'''

open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(
    shell(
        "Keramika Alea – keramičarstvo, prenova kopalnic in polaganje ploščic | Ljubljana",
        "Keramičarstvo Alea: celovita prenova kopalnic v osmih dneh, polaganje ploščic, kuhinje, poslovni prostori ter vodovodna in zidarska dela. Ljubljana in okolica.",
        index_body,
        active="",
        extra=jsonld,
    )
)

# ---------------------------------------------------------------- STORITVE
svc_blocks = [
    ("prenova-kopalnic", "Celovita prenova · 8 dni", "Prenova kopalnice od začetka do konca",
     "Prevzamemo celotno prenovo: rušenje, odvoz odpadnega materiala, nove vodovodne priklope, zidarska dela, hidroizolacijo, polaganje keramike in montažo sanitarne opreme. Celotna adaptacija je izvedena v osmih delovnih dneh.",
     ["Rušenje in odvoz odpadka", "Vodovodne inštalacije in priklopi", "Zidarska priprava in hidroizolacija", "Polaganje stenskih in talnih ploščic", "Montaža sanitarne opreme", "Fugiranje, silikoniranje in čiščenje"],
     "kopalnica-umivalnik-tus"),
    ("polaganje-ploscic", "Stene in tla", "Polaganje keramičnih ploščic",
     "Talne in stenske obloge v kopalnicah, kuhinjah, na balkonih in terasah. Delamo z velikimi formati, mozaiki ter imitacijami kamna in lesa.",
     ["Veliki formati in tanke ploščice", "Mozaik in dekorativni vzorci", "Izrezi za niše, pipe in vtičnice", "Zunanje površine in terase", "Fugiranje in silikoniranje"],
     "kopalnica-marmor"),
    ("kuhinje", "Kuhinje in bivalni prostori", "Kuhinje in bivalni prostori",
     "Kuhinjska stenska obloga, pult in tla so najbolj izpostavljeni deli doma. Položimo jih tako, da se linije ujemajo s pohištvom in da so fuge čim manj opazne.",
     ["Kuhinjske stene in pulti", "Talne obloge v bivalnih prostorih", "Prehodi med prostori", "Imitacije lesa in kamna"],
     "kuhinja"),
    ("poslovni-prostori", "Pisarne, lokali, sanitarije", "Poslovni in javni prostori",
     "Večje površine v pisarnah, lokalih in sanitarijah. Izvedbo prilagodimo obratovanju – po fazah in v terminih, ki ne ustavijo dela.",
     ["Pisarne in sejne sobe", "Lokali in gostinski prostori", "Sanitarije in garderobe", "Večje talne površine", "Fasadne obloge"],
     "poslovni-fasada"),
    ("vodovodne-instalacije", "Vodovod in sanitarije", "Vodovodne inštalacije",
     "Nove priklope in manjša popravila izvedemo sproti – med prenovo ali samostojno.",
     ["Priklopi in zamenjava cevi", "Montaža kotličkov in pip", "Bojlerji in pralni stroji", "Odmaševanje odtokov", "Manjša popravila"],
     "kopalnica-geberit"),
    ("zidarska-dela", "Priprava in sanacije", "Zidarska dela in sanacije",
     "Dobra podlaga je pol uspeha. Izravnamo stene in tla, zapremo preboje in pripravimo površine za keramiko.",
     ["Izravnava sten in tal", "Ometi in zapiranje prebojev", "Hidroizolacija", "Sanacija poškodb", "Fugiranje in tesnjenje"],
     "izvedba-mozaik"),
]

svc_html = "\n".join(
    f'''      <article class="svc" id="{sid}">
        <figure class="svc-media reveal">
          <img src="assets/img/galerija/{img}-card.webp" alt="{IMGS[img]['alt']}" width="{IMGS[img]['cw']}" height="{IMGS[img]['ch']}" loading="lazy" decoding="async">
        </figure>
        <div class="svc-copy reveal">
          <span class="svc-meta">{meta}</span>
          <h2>{title}</h2>
          <p>{text}</p>
          <ul class="svc-list">
{chr(10).join(f"            <li>{x}</li>" for x in items)}
          </ul>
          <a class="link-arrow" href="kontakt.html">Povprašajte za to storitev {ARROW}</a>
        </div>
      </article>'''
    for sid, meta, title, text, items, img in svc_blocks
)

faq_svc = [
    ("Ali izvedete samo polaganje, brez prenove?",
     "Da. Če je podlaga pripravljena, izvedemo le polaganje in fugiranje. Če ni, jo najprej pripravimo – izravnamo, hidroizoliramo in po potrebi zapremo preboje."),
    ("Kdo poskrbi za odvoz stare keramike?",
     "Odvoz odpadnega materiala je del celovite prenove. Pri samostojnem polaganju se o odvozu dogovorimo posebej."),
    ("Delate tudi z velikimi formati?",
     "Da. Veliki formati zahtevajo ravno podlago in ustrezno lepilo – oboje preverimo pred začetkom, da so fuge enakomerne in plošče brez votlih mest."),
    ("Ali montirate tudi sanitarno opremo?",
     "Da. Kotličke, pipe, tuše in drugo sanitarno opremo montiramo ob zaključku prenove, ko je keramika položena in zafugirana."),
    ("Kaj pa garancija?",
     "Za izvedbo prevzamemo odgovornost v skladu z zakonom in pogodbo. Napake, ki bi nastale zaradi našega dela, odpravimo brez odlašanja."),
]
faq_svc_html = "\n".join(
    f'''            <details>
              <summary>{q}</summary>
              <p>{a}</p>
            </details>'''
    for q, a in faq_svc
)

storitve_body = f'''<main id="vsebina">
<section class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Drobna navigacija"><a href="index.html">Domov</a><span>/</span><span>Storitve</span></nav>
    <p class="eyebrow">Storitve</p>
    <h1>Od prve meritve do zadnje fuge.</h1>
    <p class="lead">Keramičarska, zidarska in vodovodna dela za stanovanja, hiše in poslovne prostore. Prevzamemo celoto ali le del, ki ga potrebujete.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
{svc_html}
  </div>
</section>

<section class="section section--sand">
  <div class="wrap faq-layout">
    <div class="faq-intro reveal">
      <p class="section-index"><b>06</b> Vprašanja</p>
      <h2>Pogosta vprašanja o izvedbi.</h2>
      <p class="lead">Odgovori na tisto, kar naročnike najpogosteje zanima pred začetkom del.</p>
    </div>
    <div class="faq reveal">
{faq_svc_html}
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="cta reveal">
      <div>
        <p class="eyebrow">Povpraševanje</p>
        <h2>Katero storitev potrebujete?</h2>
        <p>Napišite nam, kaj imate v mislih, in predlagali bomo naslednji korak.</p>
      </div>
      <div class="cta-actions">
        <a class="cta-phone" href="tel:{TEL}">{PHONE_ICON} {PHONE}</a>
        <a class="btn btn--light" href="kontakt.html">Pošlji povpraševanje {ARROW}</a>
        <span class="cta-note">Odgovorimo ob prvi priložnosti.</span>
      </div>
    </div>
  </div>
</section>
</main>'''

open(os.path.join(BASE, "storitve.html"), "w", encoding="utf-8").write(
    shell(
        "Storitve – prenova kopalnic, polaganje ploščic, vodovod | Keramika Alea",
        "Prenova kopalnic v osmih dneh, polaganje keramičnih ploščic, kuhinje, poslovni prostori, vodovodne inštalacije in zidarska dela v Ljubljani.",
        storitve_body,
        active="storitve.html",
    )
)

# ---------------------------------------------------------------- GALERIJA
order = [
    ("kopalnica-umivalnik-tus", "kopalnice"),
    ("kopalnica-tus-marmor", "kopalnice"),
    ("kuhinja", "kuhinje"),
    ("poslovni-fasada", "poslovni"),
    ("detalj-umivalnik", "kopalnice"),
    ("izvedba-mozaik", "izvedba"),
    ("kopalnica-marmor", "kopalnice"),
    ("poslovni-tla", "poslovni"),
    ("kopalnica-ogledalo", "kopalnice"),
    ("kopalnica-nisa", "kopalnice"),
    ("izvedba-tla", "izvedba"),
    ("poslovni-prostor", "poslovni"),
    ("kopalnica-tus", "kopalnice"),
    ("detalj-nisa", "izvedba"),
    ("poslovni-sanitarije", "poslovni"),
    ("kopalnica-geberit", "kopalnice"),
    ("izvedba-podboj", "izvedba"),
    ("kopalnica-mozaik", "kopalnice"),
    ("poslovni-tla-temna", "poslovni"),
    ("kopalnica-crni-marmor", "kopalnice"),
    ("kopalnica-bela-marmor", "kopalnice"),
    ("detalj-tus-grelec", "kopalnice"),
    ("kopalnica-kad-ogledalo", "kopalnice"),
    ("poslovni-sanitarije-2", "poslovni"),
    ("kopalnica-led-ogledalo", "kopalnice"),
    ("izvedba-polaganje", "izvedba"),
    ("kopalnica-tus-umivalnik", "kopalnice"),
    ("kopalnica-rjavi-marmor", "kopalnice"),
    ("kopalnica-okno", "kopalnice"),
    ("kopalnica-tus-streha", "kopalnice"),
    ("kopalnica-marmor-vrata", "kopalnice"),
    ("kopalnica-tus-marmor-2", "kopalnice"),
    ("poslovni-sanitarije-3", "poslovni"),
    ("kopalnica-tapeta", "kopalnice"),
]
assert sorted([s for s, _ in order]) == sorted(IMGS.keys()), "manjkajoče slike"

gallery_items = "\n".join("          " + shot(slug) for slug, _ in order)
counts = {"vse": len(order), "kopalnice": 0, "kuhinje": 0, "poslovni": 0, "izvedba": 0}
for _, c in order:
    counts[c] += 1

chips = [("vse", "Vse"), ("kopalnice", "Kopalnice"), ("kuhinje", "Kuhinje"), ("poslovni", "Poslovni prostori"), ("izvedba", "Izvedba v teku")]
chips_html = "\n".join(
    f'        <button class="chip" type="button" data-filter="{key}" aria-pressed="{"true" if key == "vse" else "false"}">{label}<span class="count">{counts[key]}</span></button>'
    for key, label in chips
)

galerija_body = f'''<main id="vsebina">
<section class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Drobna navigacija"><a href="index.html">Domov</a><span>/</span><span>Galerija</span></nav>
    <p class="eyebrow">Galerija</p>
    <h1>Naša dela, brez retuširanja.</h1>
    <p class="lead">Fotografije iz izvedb – končane kopalnice, kuhinje, poslovni prostori in delo v teku. Klik na fotografijo jo poveča.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="chips" role="group" aria-label="Filtri galerije">
{chips_html}
    </div>
    <div class="masonry masonry--grid">
{gallery_items}
    </div>
    <p class="lead gallery-note">Fotografije so last Keramike Alea in prikazujejo naše izvedbe.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="cta reveal">
      <div>
        <p class="eyebrow">Vaš projekt</p>
        <h2>Naslednja kopalnica je lahko vaša.</h2>
        <p>Pošljite nam fotografije prostora in okvirno željo. Predlagali bomo obseg del in termin.</p>
      </div>
      <div class="cta-actions">
        <a class="cta-phone" href="tel:{TEL}">{PHONE_ICON} {PHONE}</a>
        <a class="btn btn--light" href="kontakt.html">Pošlji povpraševanje {ARROW}</a>
        <span class="cta-note">Ljubljana in okolica</span>
      </div>
    </div>
  </div>
</section>
</main>'''

open(os.path.join(BASE, "galerija.html"), "w", encoding="utf-8").write(
    shell(
        "Galerija izvedb – kopalnice, kuhinje, poslovni prostori | Keramika Alea",
        "Fotografije naših izvedb: prenovljene kopalnice, polaganje velikoformatnih ploščic, kuhinje in poslovni prostori v Ljubljani in okolici.",
        galerija_body,
        active="galerija.html",
    )
)

# ---------------------------------------------------------------- O NAS
values = [
    ("01", "Natančnost", "Ravna podlaga, enakomerna lepilna posteljica in fuge, ki se ujemajo. Detajli niso okras – so merilo kakovosti."),
    ("02", "Red", "Zaščitimo prostore, ki ostanejo, in po sebi počistimo. Na gradbišču mora biti varno tudi, ko vas ni doma."),
    ("03", "Dogovor", "Obseg, cena in rok so potrjeni pred začetkom. Če se med delom kaj spremeni, se najprej pogovorimo."),
]
values_html = "\n".join(
    f'''        <article class="value-card reveal">
          <span class="service-num">{num}</span>
          <h3>{title}</h3>
          <p>{text}</p>
        </article>'''
    for num, title, text in values
)

about_body = f'''<main id="vsebina">
<section class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Drobna navigacija"><a href="index.html">Domov</a><span>/</span><span>O nas</span></nav>
    <p class="eyebrow">O podjetju</p>
    <h1>Keramika Alea.</h1>
    <p class="lead">Ljubljansko podjetje za adaptacije stanovanj, hiš in poslovnih prostorov. Posebnost so kopalnice – od rušenja do predaje.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap split">
    <figure class="split-media reveal">
      <img src="assets/img/o-nas-757.webp" srcset="assets/img/o-nas-560.webp 560w, assets/img/o-nas-757.webp 757w" sizes="(min-width: 900px) 44vw, 92vw" alt="Kopalnica z visečim umivalnikom in velikoformatnimi ploščicami" width="757" height="946" loading="lazy" decoding="async">
    </figure>
    <div class="split-copy reveal">
      <p class="section-index"><b>01</b> Kdo smo</p>
      <h2>Ena ekipa, en dogovor, ena odgovornost.</h2>
      <p>Podjetje vodi Milenko Savić. Delamo v Ljubljani in okolici, s priljubljenostjo manjših in srednjih projektov – od posamezne kopalnice do večjih poslovnih površin.</p>
      <p>Keramičarska, zidarska in vodovodna dela so pri nas povezana. To pomeni, da ni usklajevanja med različnimi izvajalci in da za celoto odgovarja en naslov.</p>
      <p>Material svetujemo, dostavimo in vgradimo. Če ga izberete sami, ga pregledamo in svetujemo glede polaganja.</p>
      <ul class="checklist">
        <li>{CHECK} Celovite prenove kopalnic v osmih dneh</li>
        <li>{CHECK} Polaganje ploščic vseh formatov</li>
        <li>{CHECK} Vodovodna in zidarska dela</li>
        <li>{CHECK} Poslovni in javni prostori</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap">
    <div class="section-head reveal">
      <div>
        <p class="section-index"><b>02</b> Načela</p>
        <h2>Na kaj smo pozorni.</h2>
      </div>
      <p class="lead">Tri stvari, ki so pri vsakem projektu enake – ne glede na velikost.</p>
    </div>
    <div class="values-grid">
{values_html}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <div>
        <p class="section-index"><b>03</b> Sodelovanje</p>
        <h2>Kako poteka projekt.</h2>
      </div>
      <p class="lead">Od prvega klica do predaje – brez nejasnosti o tem, kdo kaj dela.</p>
    </div>
    <ol class="steps">
      <li class="step"><span class="step-num">01</span><h3>Povpraševanje</h3><p>Pokličete ali pišete. Poveste obseg in pošljete fotografije, če jih imate.</p></li>
      <li class="step"><span class="step-num">02</span><h3>Ogled in ponudba</h3><p>Obiščemo prostor, izmerimo in pripravimo predračun z rokom.</p></li>
      <li class="step"><span class="step-num">03</span><h3>Izvedba</h3><p>Dela potekajo po dogovorjenem zaporedju, s sprotnim obveščanjem.</p></li>
      <li class="step"><span class="step-num">04</span><h3>Predaja</h3><p>Skupni pregled, čiščenje in navodila za nego keramike.</p></li>
    </ol>
  </div>
</section>

<section class="section section--white">
  <div class="wrap">
    <div class="section-head reveal">
      <div>
        <p class="section-index"><b>04</b> Podatki</p>
        <h2>Podatki o podjetju.</h2>
      </div>
    </div>
    <dl class="legal-card">
      <div><dt>Polni naziv</dt><dd>KERAMIKA ALEA, zaključna gradbena dela, Milenko Savić s.p.</dd></div>
      <div><dt>Naslov</dt><dd>{ADDR}</dd></div>
      <div><dt>Zastopnik</dt><dd>Milenko Savić</dd></div>
      <div><dt>Telefon</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
      <div><dt>E-pošta</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      <div><dt>Davčna številka</dt><dd>47475277</dd></div>
      <div><dt>Matična številka</dt><dd>6876013</dd></div>
      <div><dt>Dejavnost</dt><dd>Zaključna gradbena dela, keramičarstvo, zidarstvo, vodovodne inštalacije</dd></div>
    </dl>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="cta reveal">
      <div>
        <p class="eyebrow">Sodelovanje</p>
        <h2>Pogovorimo se o vašem prostoru.</h2>
        <p>Ogled je brezplačen in brez obveznosti. Po njem dobite jasen predračun.</p>
      </div>
      <div class="cta-actions">
        <a class="cta-phone" href="tel:{TEL}">{PHONE_ICON} {PHONE}</a>
        <a class="btn btn--light" href="kontakt.html">Pošlji povpraševanje {ARROW}</a>
      </div>
    </div>
  </div>
</section>
</main>'''

open(os.path.join(BASE, "o-nas.html"), "w", encoding="utf-8").write(
    shell(
        "O podjetju – Keramika Alea, Milenko Savić s.p. | Ljubljana",
        "Keramika Alea je ljubljansko podjetje za adaptacije stanovanj, hiš in poslovnih prostorov. Posebnost: celovite prenove kopalnic v osmih dneh.",
        about_body,
        active="o-nas.html",
    )
)

# ---------------------------------------------------------------- KONTAKT
map_src = "https://www.openstreetmap.org/export/embed.html?bbox=14.5542288%2C46.0530076%2C14.5612288%2C46.0570076&amp;layer=mapnik&amp;marker=46.0550076%2C14.5577288"

kontakt_body = f'''<main id="vsebina">
<section class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Drobna navigacija"><a href="index.html">Domov</a><span>/</span><span>Kontakt</span></nav>
    <p class="eyebrow">Kontakt</p>
    <h1>Povejte nam, kaj načrtujete.</h1>
    <p class="lead">Pokličite, pišite ali pošljite fotografije prostora. Za ogled se dogovorimo po telefonu ali e-pošti.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap contact-grid">
    <div>
      <div class="contact-cards">
        <div class="contact-card">
          {PHONE_ICON}
          <div>
            <p class="contact-label">Telefon</p>
            <p class="contact-value"><a href="tel:{TEL}">{PHONE}</a><small>Najhitrejši način za dogovor o ogledu.</small></p>
          </div>
        </div>
        <div class="contact-card">
          {MAIL_ICON}
          <div>
            <p class="contact-label">E-pošta</p>
            <p class="contact-value"><a href="mailto:{MAIL}">{MAIL}</a><small>Pošljite opis in fotografije prostora.</small></p>
          </div>
        </div>
        <div class="contact-card">
          {PIN_ICON}
          <div>
            <p class="contact-label">Naslov</p>
            <p class="contact-value">{ADDR}<small>Obiski po predhodnem dogovoru.</small></p>
          </div>
        </div>
        <div class="contact-card">
          {CLOCK_ICON}
          <div>
            <p class="contact-label">Izvajanje del</p>
            <p class="contact-value">Ljubljana in okolica<small>Termine prilagajamo projektu.</small></p>
          </div>
        </div>
      </div>

      <div class="map-box contact-map-card">
        <div class="map-placeholder" style="padding:2.5rem 2rem;text-align:center">
          <span class="map-icon" style="margin-inline:auto">{PIN_ICON}</span>
          <h2 style="margin-top:.75rem">Obiščite nas</h2>
          <p style="margin-top:.35rem;max-width:40ch;margin-inline:auto">Preglov trg 1, 1000 Ljubljana · Obiski potekajo po predhodnem dogovoru po telefonu ali e-pošti.</p>
          <div class="map-links" style="margin-top:1.5rem;justify-content:center">
            <a class="btn btn--primary btn--sm" href="https://www.google.com/maps/place/KERAMIKA+ALEA+Milenko+Savi%C4%87+s.p./@46.0550925,14.5575707,18.17z/data=!4m6!3m5!1s0x476533b8083fb78f:0x882f199895cbe53!8m2!3d46.0550822!4d14.5576352!16s%2Fg%2F11p36v53kw?entry=ttu" target="_blank" rel="noopener noreferrer">Odpri lokacijo v Google Zemljevidih {ARROW}</a>
          </div>
        </div>
      </div>
    </div>

    <div class="form-card reveal">
      <h2>Povpraševanje</h2>
      <p>Izpolnite obrazec – odprl se bo vaš e-poštni program s pripravljenim sporočilom. Podatki se ne pošiljajo na strežnik.</p>
      <form id="contactForm" data-mailto="{MAIL}" novalidate>
        <div class="field-row">
          <div class="field">
            <label for="ime">Ime in priimek</label>
            <input id="ime" name="ime" type="text" autocomplete="name" required>
          </div>
          <div class="field">
            <label for="telefon">Telefon</label>
            <input id="telefon" name="telefon" type="tel" autocomplete="tel" inputmode="tel">
          </div>
        </div>
        <div class="field">
          <label for="storitev">Kaj potrebujete?</label>
          <select id="storitev" name="storitev">
            <option>Prenova kopalnice</option>
            <option>Polaganje ploščic</option>
            <option>Kuhinja ali bivalni prostor</option>
            <option>Poslovni prostor</option>
            <option>Vodovodna dela</option>
            <option>Zidarska dela</option>
            <option>Drugo</option>
          </select>
        </div>
        <div class="field">
          <label for="sporocilo">Opis projekta</label>
          <textarea id="sporocilo" name="sporocilo" required placeholder="Kaj želite prenoviti, okvirna velikost prostora, želen termin …"></textarea>
        </div>
        <button class="btn btn--primary btn--block" type="submit">Odpri e-poštni program {ARROW}</button>
        <p class="form-note">S pošiljanjem se strinjate z obdelavo podatkov za namen odgovora na povpraševanje. Več v <a href="zasebnost.html" class="form-privacy-link">politiki zasebnosti</a>.</p>
      </form>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="wrap faq-layout">
    <div class="faq-intro reveal">
      <p class="section-index"><b>02</b> Pred klicem</p>
      <h2>Kaj nam pomaga, da se hitro dogovorimo.</h2>
      <p class="lead">Ni treba imeti vsega pripravljenega – dovolj je približna predstava.</p>
    </div>
    <div class="faq reveal">
      <details>
        <summary>Kaj naj pripravim za povpraševanje?</summary>
        <p>Nekaj fotografij prostora, približne mere in opis, kaj želite spremeniti. Če imate izbrane ploščice ali sanitarno opremo, priložite povezavo ali fotografijo.</p>
      </details>
      <details>
        <summary>Ali je ogled plačljiv?</summary>
        <p>Ogled in priprava predračuna sta brezplačna in brez obveznosti.</p>
      </details>
      <details>
        <summary>Kako hitro lahko začnete?</summary>
        <p>Odvisno od zasedenosti in obsega del. Termin potrdimo ob ponudbi – za manjša dela je pogosto možen tudi krajši rok.</p>
      </details>
      <details>
        <summary>Ali se lahko dogovorimo za večji projekt?</summary>
        <p>Da. Izvajamo tudi večje površine in poslovne prostore. Za takšne projekte pripravimo fazni načrt izvedbe.</p>
      </details>
    </div>
  </div>
</section>
</main>'''

open(os.path.join(BASE, "kontakt.html"), "w", encoding="utf-8").write(
    shell(
        "Kontakt – Keramika Alea | Preglov trg 1, Ljubljana",
        "Kontakt: 051 607 455, keramika.alea@gmail.com. Preglov trg 1, 1000 Ljubljana. Pošljite povpraševanje za prenovo kopalnice ali polaganje ploščic.",
        kontakt_body,
        active="kontakt.html",
    )
)

# ---------------------------------------------------------------- PRAVNO
def legal_page(filename, title, desc, h1, intro, sections, active=""):
    body = f'''<main id="vsebina">
<section class="page-head">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Drobna navigacija"><a href="index.html">Domov</a><span>/</span><span>{h1}</span></nav>
    <h1>{h1}</h1>
    <p class="lead">{intro}</p>
  </div>
</section>
<section class="legal">
  <div class="wrap legal-wrap">
    <p class="updated">Zadnja sprememba: 29. november 2026</p>
{sections}
  </div>
</section>
</main>'''
    open(os.path.join(BASE, filename), "w", encoding="utf-8").write(
        shell(title, desc, body, active=active)
    )


zasebnost_sections = f'''    <h2>1. Upravljavec osebnih podatkov</h2>
    <p>Upravljavec osebnih podatkov je <strong>KERAMIKA ALEA, zaključna gradbena dela, Milenko Savić s.p.</strong>, Preglov trg 1, 1000 Ljubljana, davčna številka 47475277, matična številka 6876013.</p>
    <p>Kontakt za vprašanja o zasebnosti: <a href="mailto:{MAIL}">{MAIL}</a>, telefon <a href="tel:{TEL}">{PHONE}</a>.</p>

    <h2>2. Katere podatke obdelujemo</h2>
    <h3>Podatki, ki nam jih posredujete</h3>
    <ul>
      <li>ime in priimek,</li>
      <li>telefon in e-poštni naslov,</li>
      <li>naslov izvedbe oziroma lokacija projekta,</li>
      <li>opis projekta in fotografije prostora, ki jih pošljete,</li>
      <li>podatki, potrebni za izdajo ponudbe in računa.</li>
    </ul>
    <h3>Podatki o obisku spletne strani</h3>
    <p>Strežnik gostitelja (Cloudflare) ob vsakem obisku zabeleži tehnične podatke: IP naslov, datum in uro, zahtevano stran, vrsto brskalnika in naprave ter morebitno napako. Ti podatki se uporabljajo za varnost, preprečevanje zlorab in odpravo napak.</p>

    <h2>3. Nameni in pravne podlage obdelave</h2>
    <ul>
      <li><strong>Odgovor na povpraševanje in priprava ponudbe</strong> – obdelava je potrebna za izvedbo ukrepov pred sklenitvijo pogodbe (6. člen (1)(b) GDPR).</li>
      <li><strong>Izvedba naročila, izdaja računov in vodenje evidenc</strong> – izpolnitev pogodbe in zakonskih obveznosti (6. člen (1)(b) in (c) GDPR).</li>
      <li><strong>Uveljavljanje ali obramba pravnih zahtevkov</strong> – zakoniti interes (6. člen (1)(f) GDPR).</li>
      <li><strong>Analitika obiska</strong> – samo na podlagi vaše privolitve (6. člen (1)(a) GDPR). Analitike trenutno ne uporabljamo.</li>
    </ul>

    <h2>4. Koliko časa hranimo podatke</h2>
    <ul>
      <li>Povpraševanja, ki ne privedejo do naročila: največ 12 mesecev od zadnjega stika.</li>
      <li>Pogodbeni in računovodski podatki: 10 let po zaključku poslovnega leta, v skladu z zakonodajo.</li>
      <li>Strežniški dnevniki: do 30 dni, razen kadar so potrebni za preiskavo varnostnega incidenta.</li>
    </ul>

    <h2>5. Komu posredujemo podatke</h2>
    <p>Podatke posredujemo le tistim, ki jih potrebujejo za izvedbo storitve ali zakonskih obveznosti:</p>
    <ul>
      <li>ponudnik gostovanja spletne strani (Cloudflare, Inc.),</li>
      <li>ponudnik e-poštne storitve (Google Ireland Limited),</li>
      <li>računovodski servis,</li>
      <li>pooblaščeni izvajalci, kadar je to potrebno za izvedbo del.</li>
    </ul>
    <p>Podatkov ne prodajamo in jih ne posredujemo v trženjske namene tretjih oseb.</p>

    <h2>6. Prenosi v tretje države</h2>
    <p>Nekateri ponudniki storitev imajo sedež zunaj Evropskega gospodarskega prostora, predvsem v ZDA. Prenosi se izvajajo na podlagi standardnih pogodbenih klavzul Evropske komisije oziroma veljavnega okvira za prenos podatkov med EU in ZDA (Data Privacy Framework), kjer je ponudnik vključen vanj.</p>

    <h2>7. Vaše pravice</h2>
    <p>V zvezi z vašimi podatki imate pravico do:</p>
    <ul>
      <li>dostopa do podatkov in kopije,</li>
      <li>popravka netočnih podatkov,</li>
      <li>izbrisa (pravica do pozabe),</li>
      <li>omejitve obdelave,</li>
      <li>ugovora obdelavi na podlagi zakonitega interesa,</li>
      <li>prenosljivosti podatkov,</li>
      <li>preklica privolitve, kadar obdelava temelji na privolitvi.</li>
    </ul>
    <p>Zahtevo pošljite na <a href="mailto:{MAIL}">{MAIL}</a>. Odgovorimo v enem mesecu od prejema zahteve; v zapletenih primerih se ta rok lahko podaljša za dodatna dva meseca, o čemer vas obvestimo.</p>

    <h2>8. Pravica do pritožbe</h2>
    <p>Če menite, da obdelava ni v skladu s predpisi, se lahko pritožite pri <strong>Informacijskem pooblaščencu Republike Slovenije</strong>, Dunajska cesta 22, 1000 Ljubljana, <a href="https://www.ip-rs.si" target="_blank" rel="noopener noreferrer">www.ip-rs.si</a>, e-pošta <a href="mailto:gp.ip@ip-rs.si">gp.ip@ip-rs.si</a>.</p>

    <h2>9. Piškotki</h2>
    <p>O piškotkih in shrambi brskalnika podrobneje pišemo v <a href="piskotki.html">politiki piškotkov</a>.</p>

    <h2>10. Varnost</h2>
    <p>Podatke varujemo z ustreznimi tehničnimi in organizacijskimi ukrepi: šifriranim prenosom (HTTPS), omejenim dostopom in rednimi varnostnimi posodobitvami. Dostop do podatkov imajo le osebe, ki ga potrebujejo za izvedbo nalog.</p>

    <h2>11. Spremembe politike</h2>
    <p>Politiko lahko občasno posodobimo, na primer ob spremembi storitev ali zakonodaje. Veljavna različica je vedno objavljena na tej strani z datumom zadnje spremembe.</p>'''

legal_page(
    "zasebnost.html",
    "Politika zasebnosti | Keramika Alea",
    "Kako Keramika Alea obdeluje osebne podatke: nameni, pravne podlage, hramba, prejemniki in vaše pravice po GDPR.",
    "Politika zasebnosti",
    "Kako ravnamo z osebnimi podatki, ki nam jih zaupate. Besedilo je pripravljeno v skladu s Splošno uredbo o varstvu podatkov (GDPR).",
    zasebnost_sections,
)

piskotki_sections = f'''    <h2>1. Kaj so piškotki</h2>
    <p>Piškotki so majhne besedilne datoteke, ki jih spletna stran shrani v vaš brskalnik. Podobno vlogo ima lokalna shramba (<em>localStorage</em>), ki v brskalniku shrani nastavitve, ne da bi jih pošiljala strežniku.</p>

    <h2>2. Katere piškotke in shrambo uporabljamo</h2>
    <p>Ta stran ne uporablja oglaševalskih ali sledilnih piškotkov. Uporabljamo le shrambo, ki si zapomni vašo izbiro glede piškotkov, in – izključno ob vaši privolitvi – zunanjo vsebino z zemljevidom.</p>
    <div class="table-wrap">
    <table class="legal-table">
      <thead><tr><th>Ime</th><th>Namen</th><th>Trajanje</th><th>Kategorija</th></tr></thead>
      <tbody>
        <tr><td data-label="Ime"><code>alea:consent</code></td><td data-label="Namen">Shrani vašo izbiro (nujni / zunanje vsebine), da se obvestilo ne prikaže ob vsakem obisku.</td><td data-label="Trajanje">6 mesecev</td><td data-label="Kategorija">Nujno</td></tr>
        <tr><td data-label="Ime">OpenStreetMap</td><td data-label="Namen">Zemljevid na kontaktni strani; naloži se le, če dovolite zunanje vsebine. Ponudnik lahko nastavi svoje piškotke.</td><td data-label="Trajanje">odvisno od ponudnika</td><td data-label="Kategorija">Zunanje vsebine</td></tr>
      </tbody>
    </table>
    </div>
    <p>Shramba <code>alea:consent</code> ne vsebuje osebnih podatkov, le vašo izbiro in čas izbire.</p>

    <h2>3. Analitika</h2>
    <p>Analitike obiska ne uporabljamo. Če jo bomo kdaj uvedli, se bo naložila le po vaši izrecni privolitvi, ki jo boste lahko kadar koli preklicali.</p>

    <h2>4. Kako spremenite ali prekličete izbiro</h2>
    <p>Nastavitve lahko kadar koli odprete s povezavo <button type="button" class="legal-consent-btn" data-consent-open>Nastavitve piškotkov</button> v nogi strani. Izbira velja 6 mesecev oziroma do preklica.</p>
    <p>Piškotke lahko izbrišete tudi v nastavitvah brskalnika. Navodila najdete v pomoči brskalnika (Chrome, Firefox, Safari, Edge). Če shrambo izbrišete, se bo obvestilo ob naslednjem obisku prikazalo znova.</p>

    <h2>5. Pravna podlaga</h2>
    <p>Za shranjevanje izbire in nalaganje zunanjih vsebin uporabljamo vašo privolitev v skladu s 5. členom Zakona o elektronskih komunikacijah (ZEKom-1) in 6. členom (1)(a) GDPR. Nujna shramba, brez katere stran ne bi delovala pravilno, je izvzeta iz soglasja.</p>

    <h2>6. Več informacij</h2>
    <p>O obdelavi osebnih podatkov in vaših pravicah več piše v <a href="zasebnost.html">politiki zasebnosti</a>. Za vprašanja smo dosegljivi na <a href="mailto:{MAIL}">{MAIL}</a>.</p>'''

legal_page(
    "piskotki.html",
    "Politika piškotkov | Keramika Alea",
    "Katero shrambo in piškotke uporablja spletna stran Keramika Alea, kako jih upravljate in na kateri pravni podlagi.",
    "Politika piškotkov",
    "Pregled piškotkov in shrambe brskalnika, ki jih uporablja ta stran, ter načinov, kako jih upravljate.",
    piskotki_sections,
)

pravno_sections = f'''    <h2>Podatki o ponudniku storitev</h2>
    <dl class="legal-card">
      <div><dt>Polni naziv</dt><dd>KERAMIKA ALEA, zaključna gradbena dela, Milenko Savić s.p.</dd></div>
      <div><dt>Skrajšano ime</dt><dd>Keramika Alea</dd></div>
      <div><dt>Pravna oblika</dt><dd>Samostojni podjetnik posameznik</dd></div>
      <div><dt>Naslov</dt><dd>{ADDR}</dd></div>
      <div><dt>Zastopnik</dt><dd>Milenko Savić</dd></div>
      <div><dt>Telefon</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
      <div><dt>E-pošta</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      <div><dt>Davčna številka</dt><dd>47475277</dd></div>
      <div><dt>Matična številka</dt><dd>6876013</dd></div>
      <div><dt>Dejavnost</dt><dd>Zaključna gradbena dela, keramičarstvo, zidarstvo, vodovodne inštalacije</dd></div>
    </dl>

    <h2>Odgovornost za vsebino</h2>
    <p>Vsebino strani pripravljamo skrbno in jo redno preverjamo. Kljub temu ne moremo jamčiti, da so podatki vedno popolni, točni in najnovejši. Za vsebino zunanjih povezav odgovarjajo njihovi upravljavci.</p>

    <h2>Avtorske pravice</h2>
    <p>Besedila, fotografije, logotip in oblikovanje strani so avtorsko zaščiteni. Fotografije prikazujejo naše izvedbe in so last podjetja. Uporaba vsebine brez predhodnega pisnega soglasja ni dovoljena, razen za zasebno, nekomercialno uporabo.</p>

    <h2>Zunanje povezave</h2>
    <p>Stran vsebuje povezave na zunanje spletne strani (na primer zemljevide). Za njihovo vsebino in zasebnost ne odgovarjamo; veljajo pogoji uporabe teh ponudnikov.</p>

    <h2>Dostopnost</h2>
    <p>Spletno stran smo zasnovali tako, da je uporabna tudi za osebe z omejitvami – s kakovostno strukturo, berljivimi kontrasti, delovanjem s tipkovnico in spoštovanjem nastavitve za zmanjšano gibanje. Če naletite na oviro, nam pišite na <a href="mailto:{MAIL}">{MAIL}</a>; opis bomo preverili in odpravili.</p>

    <h2>Reševanje sporov</h2>
    <p>Morebitne spore bomo poskušali rešiti sporazumno. Če to ne bo mogoče, je za odločanje pristojno stvarno pristojno sodišče v Ljubljani.</p>

    <h2>Veljavna zakonodaja</h2>
    <p>Za to spletno stran velja zakonodaja Republike Slovenije, pri obdelavi osebnih podatkov pa Splošna uredba o varstvu podatkov (GDPR). Podrobnosti so v <a href="zasebnost.html">politiki zasebnosti</a> in <a href="piskotki.html">politiki piškotkov</a>.</p>'''

legal_page(
    "pravno-obvestilo.html",
    "Pravno obvestilo | Keramika Alea",
    "Podatki o ponudniku storitev, avtorske pravice, odgovornost za vsebino in dostopnost spletne strani Keramika Alea.",
    "Pravno obvestilo",
    "Podatki o ponudniku, pogoji uporabe vsebine in informacije o dostopnosti strani.",
    pravno_sections,
)

# ---------------------------------------------------------------- 404
notfound_body = f'''<main id="vsebina">
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">Napaka 404</p>
    <h1>Te strani ni.</h1>
    <p class="lead">Povezava je morda zastarela ali pa se je stran premaknila. Vrnite se na začetek ali poglejte naša dela.</p>
    <div class="hero-actions" class="hero-actions notfound-actions">
      <a class="btn btn--primary" href="index.html">Na začetno stran {ARROW}</a>
      <a class="btn btn--ghost" href="galerija.html">Galerija</a>
    </div>
  </div>
</section>
</main>'''

open(os.path.join(BASE, "404.html"), "w", encoding="utf-8").write(
    shell(
        "Stran ne obstaja | Keramika Alea",
        "Iskane strani ni mogoče najti.",
        notfound_body,
    )
)

print("Strani generirane.")


# ---------------------------------------------------------------- SITEMAP.XML
pages = [
    ("index.html", "1.0", "weekly"),
    ("storitve.html", "0.9", "monthly"),
    ("galerija.html", "0.9", "weekly"),
    ("o-nas.html", "0.8", "monthly"),
    ("kontakt.html", "0.8", "monthly"),
    ("zasebnost.html", "0.3", "yearly"),
    ("piskotki.html", "0.3", "yearly"),
    ("pravno-obvestilo.html", "0.3", "yearly"),
]

sitemap_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for page, prio, freq in pages:
    loc_page = "" if page == "index.html" else page
    sitemap_lines.append(f"  <url>")
    sitemap_lines.append(f"    <loc>https://keramika-alea.si/{loc_page}</loc>")
    sitemap_lines.append(f"    <changefreq>{freq}</changefreq>")
    sitemap_lines.append(f"    <priority>{prio}</priority>")
    sitemap_lines.append(f"  </url>")
sitemap_lines.append("</urlset>")

open(os.path.join(BASE, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sitemap_lines))
print("sitemap.xml uspešno generiran")
