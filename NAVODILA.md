# Navodila za postavitev in objavo spletne strani (Keramika Alea)

Spletna stran za **Keramika Alea** (Milenko Savić s.p.) je izdelana kot sodobna, hitra in odzivna statična stran (HTML5, čist CSS, vanilla JS) brez zapletenih gradnikov (brez gradbenih okvirov, kot sta React ali Vue), kar zagotavlja izjemno hitrost nalaganja, odlično uvrstitev v iskalnikih ter enostavno in brezplačno gostovanje na **Cloudflare Pages**.

---

## 1. Struktura datotek v mapi projekta

Vse datoteke se nahajajo v mapi projekta:
- `index.html` – Začetna stran (hero, storitve, postopek, galerija, o nas, merila, FAQ, CTA).
- `storitve.html` – Podrobnosti o vseh storitvah s pogostimi vprašanji.
- `galerija.html` – Galerija vseh izvedb s filtri po kategorijah (kopalnice, kuhinje, poslovni prostori, izvedba) in dostopno svetlobno komoro (`<dialog>` lightbox).
- `o-nas.html` – O podjetju, načela dela, podatki o s.p.
- `kontakt.html` – Kontaktni podatki, interaktivni zemljevid (zasebnostno zaščiten) in obrazec z `mailto:` povezavo.
- `zasebnost.html`, `piskotki.html`, `pravno-obvestilo.html` – EU / GDPR pravna besedila.
- `404.html` – Stran za napako (manjkajoča stran).
- `assets/`
  - `css/style.css` – Celoten oblikovni sistem, tipografija, animacije, odzivni prelomi in pogojni prikaz.
  - `js/site.js` – Navigacija, mobilni meni, lightbox, filtri galerije, `mailto` obdelava obrazca, avtomatsko posodabljanje letnice v nogi.
  - `js/consent.js` – Piškotki, banner za privolitev, nastavitveni modal (`<dialog>`), upravljanje shrambe v `localStorage` (`alea:consent`), odloženo nalaganje OpenStreetMap zemljevida.
  - `fonts/` – Samostojno gostovani pisavi **Inter** (besedilo) in **Fraunces** (naslovi), vključno z latin-ext tabelami za slovenske znake (č, š, ž).
  - `img/` – Optimizirane slike v formatu WebP (kartice za galerijo v ločljivosti do 760px, polne slike v 1600px, hero slika v več velikostih, logotip, favicon in Open Graph vizual za deljenje na družbenih omrežjih `og.jpg`).
- `site.webmanifest` – Manifest za namestitev spletne aplikacije (PWA ikone).
- `robots.txt` – Pravila za iskalnike.
- `_headers` – Cloudflare Pages varnostna glava (Security Headers, CSP, pravilniki predpomnjenja).

---

## 2. Kako objaviti stran na Cloudflare Pages

Ker domena še ni kupljena (ali pa se uporablja začasna Cloudflare stran), je stran pripravljena za takojšnjo objavo:

1. Prijavite se v [Cloudflare Dashboard](https://dash.cloudflare.com/).
2. V lepem meniju izberite **Workers & Pages** -> **Create application** -> **Pages** -> **Connect to Git** (če boste kodo naložili na GitHub/GitLab) ali **Upload assets** (za neposredno nalaganje mape).
3. **Neposredno nalaganje (Direct Upload):**
   - Ustvarite nov projekt (npr. `keramika-alea`).
   - Povlecite celotno vsebino mape projekta (vse html datoteke, mapo `assets`, `site.webmanifest`, `robots.txt`, `_headers`) v okno za nalaganje.
   - Kliknite **Deploy site**. Stran bo takoj dostopna na naslovu `https://keramika-alea.pages.dev` (ali podobnem).
4. **Povezava z GitHubom (priporočeno za prihodnost):**
   - Ustvarite zasebni ali javni repozitorij na GitHubu in vanj potisnite vsebino mape.
   - V Cloudflare Pages izberite repozitorij. Nastavitve gradnje (Build settings):
     - **Framework preset:** None (Statična stran)
     - **Build command:** *(prazno)*
     - **Build output directory:** `/` (korenski imenik)
   - Kliknite **Save and Deploy**.

---

## 3. Prilagoditev domene in Open Graph slike (`og.jpg`)

Ko boste kupili lastno domeno (npr. `keramika-alea.si`):
1. V Cloudflare Pages odprite projekt -> **Custom domains** -> **Set up a custom domain** in vnesite domeno. Cloudflare bo samodejno uredil DNS zapise in brezplačni SSL certifikat.
2. **Open Graph slike:** V vseh HTML datotekah je metaoznaka `og:image` nastavljena kot relativna pot (`assets/img/brand/og.jpg`). Ko bo domena aktivna, Cloudflare in družbena omrežja (Facebook, LinkedIn, Viber) raje vidijo absolutni URL. V vsaki HTML datoteki lahko v glavi (`<head>`) popravite vrstico:
   ```html
   <meta property="og:image" content="https://www.vasa-domena.si/assets/img/brand/og.jpg">
   ```
   *(To ni nujno, saj številni brskalniki in platforme razrešijo relativne poti glede na trenutno domeno, vendar je absolutni URL zanesljivejši).*

---

## 4. Kako deluje kontaktni obrazec (Brez zalednega strežnika)

Zaradi popolne skladnosti z GDPR (brez shranjevanja podatkov strank na neznanih strežnikih in brez tveganja vdora) kontaktni obrazec uporablja **nativno `mailto:` povezavo**:
- Ko stranka izpolni obrazec in klikne »Odpri e-poštni program«, se ji v njenem napravi (telefonu ali računalniku) samodejno odpre privzeti e-poštni odjemalec (Outlook, Apple Mail, Gmail app ipd.) z vnaprej izpolnjenim prejemnikom (`keramica.kerla@gmail.com`), zadevo ter besedilom sporočila.
- Stranka sporočilo le še pošlje.
- **Prednost:** Nobeni osebni podatki strank se ne zbirajo na spletnem strežniku, zato ni potrebe po zapletenih pogodbah o obdelavi podatkov za kontaktni obrazec.

---

## 5. EU / GDPR in Piškotki

Stran v celoti spoštuje slovensko zakonodajo (ZEKom-1) in GDPR:
- Privzeti piškotek **ne shranjuje nobenih sledilnih ali oglaševalskih piškotkov**.
- Uporablja se le lokalna shramba (`localStorage`, ključ `alea:consent`), ki si zapomni uporabnikovo izbiro glede piškotkov (6 mesecev).
- **Zemljevid OpenStreetMap** na kontaktni strani je privzeto skrit za pasico z obvestilom. Naloži se šele, ko uporabnik izrecno dovoli "Zunanje vsebine" (s klikom na gumb v pasici ali v nastavitvah).
- V nogi strani je gumb **"Nastavitve piškotkov"**, s katerim lahko obiskovalec kadar koli spremeni svojo izbiro.
- Vključene so popolne in strokovno pripravljene pravne strani: Politika zasebnosti (`zasebnost.html`), Politika piškotkov (`piskotki.html`) in Pravno obvestilo (`pravno-obvestilo.html`) s točnimi podatki podjetja (*KERAMIKA ALEA, zaključna gradbena dela, Milenko Savić s.p., Preglov trg 1, Ljubljana, davčna št. 47475277, matična št. 6876013*).

---

## 6. Dodatna analitika (po želji)

Če boste kdaj želeli vključiti analitiko obiska (npr. Cloudflare Web Analytics ali Plausible):
1. Vstavite skripto za analitiko v `<head>` vseh HTML datotek ali v `gen.py` generator.
2. V `assets/js/consent.js` lahko vključite preverjanje privolitve za analitiko, saj je tam že pripravljena podpora in stikalo v nastavitvenem oknu piškotkov.
