# Technische audit – Tiny House bouwplaat

Datum: 11 december 2026 · Onderzocht: `index.html` (372 regels, commit `2c6e96a`)
Alleen gerapporteerd, er is geen code veranderd. Regelnummers verwijzen naar `index.html`.

## Hoe getest
- Alle code gelezen en de geometrie (vingers, hoeken, binnenmuren) nagerekend.
- `test/test_app.py` gedraaid met Playwright (Chromium): **slaagt, `Fouten: geen`**.
- Een extra controlescript (niet in de repo) heeft het volgende gedaan: het snijbestand met verschillende maten exporteren en meten, tekst
  meten tegen de randen van elk onderdeel, slepen en 3D-opbouw meten, kapotte en kwaadaardige projectbestanden openen,
  de Tab-volgorde aflopen en screenshots maken op 390 px (telefoon, touch) en 1300 px.

## Wat goed is (gecontroleerd)
- **Vingerverbindingen kloppen.** Het aantal vingers is altijd oneven en vloer en wand gebruiken dezelfde verdeling (`fingers()`, r. 150).
  De lipjes van de vloer vallen precies in de uitsparingen van de wand. Nagemeten in het geëxporteerde
  bestand: vloerlip 22,22 mm ↔ wandsleuf 22,22 mm, en de verticale hoekverbinding valt in drie gelijke delen van (H+T)/3.
- **Maten in mm.** `width="…mm"` en een `viewBox` in dezelfde eenheden (r. 317). De lijndikte is 0,1 mm.
- **Kleuren:** precies `#ff0000` voor snijden en `#0000ff` voor graveren (r. 304–312).
- **Binnenkant-aanzicht** van alle vier de wanden staat goed: links en rechts zijn niet gespiegeld. Ramen en lijmlijnen komen op de juiste plek.
- **Onderdelen overlappen nooit** in de export (gemeten bij standaard-, midden- en maximale maten).
- Standaardproject (200 × 100 × 50): het snijbestand is **536 × 173 mm** en past op de P2S.
- Op 390 px loopt niets buiten het scherm (`scrollWidth` = 390). De knoppen zijn ≥ 44 px hoog en de invoervelden 16 px, dus iOS zoomt niet in.
- Zonder 3D-bibliotheek blijven de bouwplaat en het downloaden werken (r. 339, r. 368).

---

## Bevindingen

### 1. Snijbestand

**1.1 Bij grotere maten past het bestand niet op de P2S. Er volgt alleen een waarschuwing** – ernst: **hoog**
- Waar: r. 314–316 (indelen), r. 323 (melding).
- Probleem: de indeling breekt alleen af op de breedte (590 mm). In de hoogte is er geen grens. Gemeten:
  300 × 200 × 80 mm geeft **526 × 474 mm**, en de maximale instellingen (400 × 250 × 120, karton 6) geven **526 × 1040 mm**.
  Het werkvlak is 600 × 308 mm. De melding controleert ook op `SH>300` en niet op 308, terwijl de tekst 308 noemt.
  De leerling krijgt dan het advies "Verdeel de onderdelen over twee platen", maar dat moet nu met de hand in XCS.
- Kleinste oplossing: neem in dezelfde indeel-lus ook een hoogtegrens op (bijv. 298 mm). Past een onderdeel er niet meer onder, begin dan
  een nieuwe plaat en exporteer één SVG per plaat (`…_plaat1.svg`, `…_plaat2.svg`). Gebruik 308 in de melding.
  Overweeg ook om de maximale waarden onder Instellingen docent zo te zetten dat het geheel op hooguit 2 platen past.

**1.2 Gegraveerde tekst valt buiten het onderdeel** – ernst: **middel**
- Waar: r. 311 (tekst op de wand), r. 305 (vloer).
- Probleem: de tekst "naam klas · Binnenmuur Bx · binnenkant" heeft een vaste lettergrootte en wordt in het midden gezet. Gemeten met de naam
  "Mohammed-Ali van den Berghe 1B": de tekst is **101,9 mm** breed, op binnenmuren van 100, 80 en **20 mm**. De tekst steekt dan
  aan beide kanten tot ~40 mm uit en de laser graveert hem op de onderdelen ernaast (die liggen maar 4 mm verderop).
- Kleinste oplossing: maak de tekst nooit breder dan het onderdeel min 4 mm. Gebruik `textLength` en
  `lengthAdjust="spacingAndGlyphs"`, of laat de naam weg op korte onderdelen ("B3" is dan genoeg).

**1.3 Een binnenmuur die op een andere binnenmuur aansluit, is T/2 te lang** – ernst: **middel**
- Waar: r. 149 (`wlen`), r. 266–268 (tekenen), r. 304 (lijmlijn op de vloer).
- Probleem: een muur die op een andere binnenmuur stopt, loopt door tot de **hartlijn** van die muur. In het testproject begint B2 op
  x = 120, het midden van B1, en is daardoor 80 mm in plaats van 78,5 mm. De lijmlijn op de vloer overlapt B1. Bij karton van
  6 mm is het verschil 3 mm. Muren die elkaar **kruisen** (een plusvorm) worden ook niet gemeld (r. 295–296 meldt alleen muren
  die op dezelfde lijn over elkaar liggen). Zo'n kruising is niet in elkaar te zetten zonder halfhoutse sleuven.
- Kleinste oplossing: kort bij de export (en in `wlen`) een uiteinde met T/2 in als het tegen een andere binnenmuur ligt.
  Voeg in `checks()` een melding "B1 en B2 kruisen elkaar" toe.

**1.4 Geen kerf-compensatie** – ernst: **laag**
- Waar: r. 150, 160–178.
- Probleem: de P2S snijdt ~0,1–0,2 mm weg, waardoor de vingers iets los zitten. Bij karton en lijm is dat meestal geen probleem.
- Kleinste oplossing: niets doen, tenzij de verbindingen in de praktijk te los blijken. Voeg dan één docentveld "kerf (mm)" toe dat
  de lipjes met kerf/2 verbreedt.

**1.5 Gaatjes in de drempel onder een deur** – ernst: **laag**
- Waar: r. 165–167 (`profile` met deur + vingers).
- Probleem: onder een deur verdwijnen de wandlipjes. De vloerlipjes steken dan wel uit in de deuropening, maar daartussen zitten 3 mm
  diepe inkepingen. Dat is alleen een cosmetisch probleem.
- Kleinste oplossing: maak de vloerrand gesloten (geen lipjes) waar een deur zit, of accepteer het zo.

**1.6 Tekst als `<text>` in de SVG** – ernst: **laag** (eerst checken)
- Waar: r. 305, r. 311.
- Probleem: hoe xTool Creative Space `<text>` met `font-family="Arial"` importeert, hangt af van de versie. Ik kon dat hier niet testen.
- Kleinste oplossing: importeer `voorbeeld_snijbestand.svg` één keer in XCS en kijk of de tekst op de blauwe laag goed staat.

### 2. Robuustheid

**2.1 Project openen kan HTML/script injecteren (XSS)** – ernst: **middel**
- Waar: r. 325 (laden), r. 224 en r. 236 (`data-m="${m.id}"`, `data-o="${o.id}"` en getallen zonder escaping in `innerHTML`).
- Probleem: **bevestigd**. Een .json met een `id` als `9"/><image href="x" onerror="…"/>` voert script uit zodra het
  bestand geopend wordt. Er is geen backend en geen inlog, dus de schade blijft beperkt. Toch kan een leerling zo een "project" maken
  dat bij de docent iets doet. Na het openen staat het ook in localStorage en komt het bij elk bezoek terug.
- Kleinste oplossing: maak het projectbestand schoon bij het openen (zie 2.2): `id`, `u`, `w`, `h`, `vb` en de coördinaten met `Number()` naar
  getallen, `type` alleen `deur`/`raam`, `wall` alleen een bekende muur.

**2.2 Project openen controleert bijna niets** – ernst: **middel**
- Waar: r. 325, ook r. 132 (opstarten vanuit localStorage).
- Probleem: alleen "zijn `inner` en `open` arrays?" wordt gecontroleerd. Gevonden:
  - `L: "abc"` → de melding is "Dit bestand kan ik niet openen", maar `S` is dan al overschreven (`Object.assign`). De app staat
    in een kapotte toestand tot je de pagina herlaadt.
  - `L: 20000` wordt geaccepteerd (de grens onder Instellingen docent is 400): 8043 SVG-elementen, en dit wordt opgeslagen, dus de app blijft zwaar
    tot er een ander project geopend wordt.
  - Velden die in het bestand ontbreken, blijven staan uit het vorige project (`Object.assign` op het bestaande `S`).
- Kleinste oplossing: één functie `clean(d)` die een nieuw object bouwt met standaardwaarden, de maten clampt zoals r. 331,
  muren alleen recht en met a < b toelaat en de ids naar getallen zet. Gebruik die bij het openen **en** bij r. 132. Wijs pas toe aan `S` als alles goed is.

**2.3 Maten wijzigen onder Instellingen docent: binnenmuren verdwijnen of laten los, zonder melding** – ernst: **middel**
- Waar: r. 331–332.
- Probleem: **bevestigd**. Lengte 200 → 150: B2 (liep tot de rechterwand) wordt stil verwijderd, met de deuren en ramen erop.
  Lengte 200 → 250: B2 raakt de rechterwand niet meer en zweeft dan 50 mm los. Bij een kleinere breedte kan een muur dichter dan T bij de
  buitenwand komen (de grens van 5 mm wordt niet opnieuw toegepast).
- Kleinste oplossing: verschuif bij een maatwijziging een uiteinde dat op 0/L/W lag mee naar de nieuwe rand. Clamp de andere uiteinden en de ligging
  (5 … L−5). Zet in `#msg` hoeveel muren er zijn aangepast of verwijderd.

**2.4 localStorage** – ernst: **laag**
- Waar: r. 132, r. 141.
- Goed: het lezen en schrijven zit in try/catch, dus de privémodus en een volle opslag geven geen crash.
- Probleem: er wordt bij elke `render()` geschreven, dus ook bij elke pointermove (gemeten: 62 schrijfacties bij 60 bewegingen).
  Dit is goedkoop, maar overbodig.
- Kleinste oplossing: `save()` alleen bij pointerup en bij `change` (zie 3.2).

### 3. Prestaties

**3.1 De 3D-weergave tekent zichzelf 60 keer per seconde opnieuw, ook als er niets gebeurt** – ernst: **middel**
- Waar: r. 348 (`loop`).
- Probleem: gemeten **59,5 frames per seconde zonder dat er iets verandert**. Op Chromebooks en iPads kost dat accu en wordt het apparaat warm,
  de hele les lang.
- Kleinste oplossing: teken alleen als er iets verandert: `ctr.addEventListener('change', draw)`, plus `draw()` na `build3d()`, `fold()`
  en `fit()`. Zet `ctr.enableDamping` uit (staat al uit), dan is er geen lus meer nodig.

**3.2 `render()` bij elke pointermove** – ernst: **laag**
- Waar: r. 264–268, r. 243–244.
- Gemeten: één `render()` kost gemiddeld **0,32 ms** (desktop-Chromium). Ook op een Chromebook die 10× trager is, is dat nog ruim
  binnen een frame. Wel worden bij elke beweging het hele SVG, de eigenschappen en localStorage opnieuw gemaakt.
- Kleinste oplossing (pas nodig als het hapert): bundel de beweging in `requestAnimationFrame` en laat `save()` weg tijdens het slepen.
  Herschrijven is niet nodig.

**3.3 three.js: geometrie en materialen worden niet vrijgegeven** – ernst: **laag**
- Waar: r. 351 (`MAT()` maakt bij elke opbouw nieuwe materialen), r. 356 (`root.remove` zonder `dispose`).
- Gemeten: na 300× `build3d()` groeit de JS-heap niet (0,0 MB), maar `dispose()` wordt **0 keer** aangeroepen. De GPU-buffers blijven
  dus staan tot de pagina sluit. In headless Chromium kon ik het GPU-geheugen niet meten. Per opbouw gaat het om weinig.
- Kleinste oplossing: maak de materialen één keer aan bij `init3d`. Doe bij het opruimen
  `root.traverse(o=>{o.geometry&&o.geometry.dispose()})`.
- Ook: bij alleen een selectie (klikken in Selecteren) wordt 3D ook opnieuw opgebouwd (r. 244). De camera wordt na een maatwijziging
  niet opnieuw gericht (r. 350 alleen bij init).

### 4. Bruikbaarheid op Chromebook en iPad

**4.1 Binnenmuren zijn bijna niet aan te tikken** – ernst: **middel**
- Waar: r. 224 (`rect data-m`, precies T breed).
- Gemeten: op 390 px is een binnenmuur **2,8 px** dik (0,95 px per mm). Op een iPad is dat ongeveer 5 px. Met een vinger is hij
  bijna niet te selecteren, en dat is nodig om hem te verwijderen.
- Kleinste oplossing: teken over elke binnenmuur een onzichtbare lijn als raakvlak (`stroke="transparent" stroke-width="8"`, `data-m`).

**4.2 "Project openen" is niet met het toetsenbord te bereiken** – ernst: **middel**
- Waar: r. 108 (`<label>` met een verborgen `<input type=file>`).
- Bevestigd met Tab: na "Project bewaren" springt de focus naar "Instellingen docent" en "Project openen" wordt overgeslagen.
- Kleinste oplossing: maak er een `<button>` van die `$('load').click()` aanroept.

**4.3 Oudere iPads en Chromebooks: `light-dark()` niet ondersteund** – ernst: **middel** (eerst checken welke apparaten er zijn)
- Waar: r. 16 (alle kleurvariabelen).
- Probleem: `light-dark()` werkt pas vanaf Chrome 123, Safari 17.5 en Firefox 120 (2024). Een iPad die niet verder kan dan iPadOS 16, of een
  Chromebook met een verlopen updatedatum, ziet dan geen achtergrondkleuren. De SVG-vlakken met `fill="var(--card)"`
  worden zwart, en ook de groene kop valt weg. Dit kon ik hier niet testen (Playwright heeft alleen een nieuwe Chromium).
- Kleinste oplossing: zet eerst gewone lichte waarden in `:root` en zet de `light-dark()`-regels in
  `@supports (color: light-dark(#000,#fff)) { … }`.

**4.4 Telefoon (390 px): bouwplaat klein, scrollen over de mat geblokkeerd** – ernst: **laag**
- Waar: r. 51 (`touch-action:none` op de hele mat), r. 213/219 (tekstgrootte 5–6 mm).
- Op 390 px is de mat 399 px hoog en zijn de wandnamen ~6 px groot, dus onleesbaar. Met elke binnenmuur wordt de mat langer en die
  blokkeert dan het scrollen. Telefoons zijn geen doelgroep, op een iPad valt het mee.
- Kleinste oplossing: `touch-action:none` alleen zetten tijdens een tekenactie, of alleen als `tool!=='sel'`.

**4.5 Overige toegankelijkheid** – ernst: **laag**
- De bouwplaat werkt alleen met muis of touch. Openingen zijn wel met getallen aan te passen bij Eigenschappen, binnenmuren niet. Prima voor dit doel.
- `#warn` en `#msg` hebben geen `aria-live="polite"`, dus een schermlezer leest de meldingen niet voor.
- De rode downloadknop (`#e8352b`, wit vet 16 px) heeft een contrast van **4,2 : 1**, net onder de AA-norm van 4,5 : 1. Een iets donkerder rood (`#d42a20`) is genoeg.
- De tekst "Scroll om in of uit te zoomen" klopt niet op een iPad (daar knijp je met twee vingers).
- In de plattegrond valt het vloerlabel "vloer 200 × 100" deels achter binnenmuur B1 (zie de screenshot op 1300 px).

### 5. Afhankelijkheden en hosting

**5.1 CDN-scripts blokkeren de hele app** – ernst: **hoog**
- Waar: r. 126–127.
- Probleem: three.js (603 kB, cdnjs) en OrbitControls (26 kB, jsDelivr) zijn gewone, blokkerende `<script>`-tags vóór de app-code.
  Als een schoolfilter of een trage verbinding zo'n verzoek laat **hangen** (in plaats van direct te weigeren), start de hele
  bouwplaat pas na de time-out. De belofte "zonder internet werkt de bouwplaat" geldt dus alleen als het verzoek direct mislukt. Er staat
  ook geen `integrity` (SRI) op, dus de app vertrouwt twee externe partijen blind.
- Kleinste oplossing: zet `three.min.js` en `OrbitControls.js` (r128) zelf in de repo (bijv. `vendor/`) en laad ze met `defer`.
  Vercel serveert ze dan van hetzelfde domein. Er is geen build-stap nodig.

**5.2 Google Fonts: blokkerend en AVG** – ernst: **middel**
- Waar: r. 8–9.
- Probleem: de CSS van Google Fonts blokkeert de eerste weergave tot hij geladen is. Elk bezoek stuurt ook het IP-adres van de leerling naar
  Google. Duitse rechters hebben dat in 2022 al als AVG-overtreding gezien, en voor een schoolapp is dat een onnodig risico.
- Kleinste oplossing: zet de woff2-bestanden van Baloo 2 en Nunito in `fonts/` met een eigen `@font-face`, of gebruik alleen
  `system-ui`.

**5.3 Offline gebruik** – ernst: **laag**
- Via Vercel werkt de app niet zonder internet. Lokaal `index.html` openen werkt wel (behalve 3D, en na 5.1 ook 3D).
  Een service worker zou hier overengineering zijn, tenzij er echt lessen zonder wifi zijn.

**5.4 Vercel serveert ook bestanden die niet openbaar hoeven** – ernst: **laag**
- Bevestigd: `/test/test_app.py` en `/CLAUDE.md` zijn openbaar bereikbaar (HTTP 200). Er staat niets geheims in.
- Kleinste oplossing: een `.vercelignore` met `test/`, `CLAUDE.md` en `AUDIT.md`.

**5.5 Restanten uit de ontwikkelomgeving** – ernst: **laag**
- `window.claude.use('downloads')` (r. 320), `S.sketch`/`S.op` (r. 131), `<meta name="claude:search">` (r. 7) en de ongebruikte
  `data-theme`-regels (r. 17). Ze doen geen kwaad, maar de foutmelding "Open de app als bestand in je browser" (r. 323)
  klopt niet op Vercel.
- `URL.createObjectURL` wordt nooit vrijgegeven (r. 321): een klein lek per download. Gebruik
  `setTimeout(()=>URL.revokeObjectURL(a.href),1000)`.

---

## Top 5 om eerst te doen
1. **Snijbestand per plaat van maximaal 600 × 308 mm** (1.1). Dit gaat over het belangrijkste product van de app. Bij andere maten dan de standaard gaat het nu mis.
2. **Tekst binnen het onderdeel houden** (1.2). Nu graveert de laser over andere onderdelen heen bij lange namen of korte muren.
   Dit is met één regel te verhelpen.
3. **three.js, OrbitControls en de lettertypes zelf hosten** (5.1 + 5.2). Dit maakt de app betrouwbaarder op schoolnetwerken, haalt het AVG-risico weg
   en maakt 3D offline mogelijk. Er is geen build-stap voor nodig.
4. **Projectbestand en localStorage opschonen bij het laden** (2.1 + 2.2). Dit dicht het XSS-lek en voorkomt dat een kapot bestand
   de app vastzet.
5. **Binnenmuur die op een binnenmuur aansluit T/2 korter maken, en kruisende muren melden** (1.3). Dan passen de onderdelen echt.

Direct daarna: check welke iPads en Chromebooks er op school zijn (4.3), stop de 3D-lus als er niets verandert (3.1), en maak een groter
raakvlak voor binnenmuren (4.1).
