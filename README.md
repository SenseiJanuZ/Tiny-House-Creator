# Tiny House bouwplaat

Webapp voor het Tiny House project (D&T, brugklas). Leerlingen tekenen binnenmuren,
zetten deuren en ramen op een uitgeklapte bouwplaat, bekijken het huisje in 3D en
downloaden een snijbestand (SVG, in mm) voor de xTool P2S.

## Bestanden
- `index.html`: de hele app in één bestand (HTML, CSS en JavaScript).
- `vendor/`: three.js r128 en OrbitControls (MIT), zelf gehost.
- `fonts/`: lettertypes Baloo 2 en Nunito (SIL Open Font License), zelf gehost.
- `voorbeeld_snijbestand.svg`: voorbeeld van wat de app exporteert.
- `test/test_app.py`: testscript met Playwright (screenshot en download).
- `.vercelignore`: houdt test, audits en screenshots van de website af.

## Gebruik
Open `index.html` in een browser (Chrome, Edge, Safari of Firefox). Niets installeren.
Alles staat in deze map, ook three.js en de lettertypes: de app doet geen verzoeken naar
andere websites (geen CDN, geen Google Fonts) en werkt lokaal ook zonder internet.

## Wat leerlingen kunnen
- **Binnenmuren** tekenen, verslepen en langer of korter maken (gele bolletjes of het lengteveld).
  Een muur klikt vanzelf tegen een andere muur (magneet, rekening houdend met de kartondikte).
- **Deuren en ramen** zetten op de vier muren en op binnenmuren, verslepen, en groter of kleiner maken met − en +.
- **Pijltjestoetsen**: wat gekozen is 1 mm verschuiven, met Shift 5 mm.
- **A en B** op de uiteinden van elke binnenmuur; met "Andere kant bekijken" draai je het onderdeel om.
  Het snijbestand volgt dezelfde kant.
- **Ongedaan maken** (knop of Ctrl/⌘+Z), tot 10 stappen terug.
- **Fouten** (gaten te dicht bij elkaar, muur op een raam, kruisende muren) krijgen een rode rand op de bouwplaat
  en een melding die zegt waarom. Downloaden met een fout kan pas na "Toch downloaden"; de melding gaat mee in het bestand.
- **Plattegrond laden**: een foto of scan van een eigen schets komt als onderlegger op de vloer, met een
  schuifregelaar voor de zichtbaarheid. De verhouding blijft gelijk (niet uitgerekt), dus een schets van 193 × 97 mm
  past precies. Onder "Plattegrond aanpassen" kun je hem verschuiven (slepen), in verhouding groter of kleiner maken,
  per 90° draaien en aan elke kant bijsnijden. De foto zelf blijft heel: "Terug naar begin" zet alles terug. De plattegrond komt niet in het snijbestand, wel in de kopie (.json). Hij wordt verkleind tot max. 1400 px,
  blijft op het apparaat en hoort niet bij Ongedaan maken.
- **Bekijk een voorbeeld** laadt een kant-en-klaar huisje (terug met Ongedaan maken).
- **Uitdagingen** voor snelle leerlingen, en een veld **Wat is jouw idee?** (komt op de vloer en in het bestand).
- **3D**: draaien, zoomen en de muren omhoog klappen. "VOOR" staat bij de voorwand; wat gekozen is, is geel.

## Leerdoelen
De app oefent:
1. uitslag ↔ ruimtelijke vorm (de schuifregelaar klapt de muren omhoog);
2. plattegrond (bovenaanzicht) ↔ aanzicht van een muur;
3. jezelf in het huisje verplaatsen ("links" is per muur anders, zie het pijltje ← links);
4. maten in mm en cm, en verhoudingen (1 hokje = 1 cm);
5. ontwerpen met eisen: het moet te maken zijn (genoeg karton tussen gaten, muren die niet kruisen).

## Lesopzet (voorstel)
1. **Les 1**: een uitslag van papier vouwen. Koppel dat aan de schuifregelaar "Muren omhoog klappen".
2. **Les 2**: ontwerpen in de app. Begin eventueel met "Bekijk een voorbeeld". Snelle leerlingen doen de uitdagingen.
3. **Les 3**: snijden en bouwen. De bestandsnaam zegt van wie het is, de onderdelen zijn gegraveerd.
4. **Les 4**: terugkijken. Klopt het 3D-beeld met het echte huisje? Wat zou je anders doen?

## Snijbestand
- Rood (#FF0000): snijden.
- Blauw (#0000FF): graveren of scoren (namen, labels, lijmlijnen voor binnenmuren).
- Binnenmaat standaard 194 × 98 × 50 mm, karton 3 mm. De maten komen uit de link
  (zie "Maten instellen").
- De gebruikte maten staan in de bestandsnaam (`tinyhouse_1B_Sam_194x98x50_karton3.svg`),
  in het gegraveerde vloerlabel en in de `<desc>` van het SVG-bestand.
- Past het niet op één plaat van de P2S (600 × 308 mm), dan krijgt de leerling één
  bestand per plaat (`…_plaat1van2.svg`, `…_plaat2van2.svg`).
- Vingerverbindingen: ongeveer 22 mm per vinger, altijd een oneven aantal.
  Verticale hoeken: 3 delen, middelste deel als tab in de korte muur.
- Onder een deur loopt de vloerrand dicht door (een drempel zonder gaatjes).
- Een binnenmuur die tegen een andere binnenmuur stopt, sluit op het karton aan (niet op het midden).
- Kerf-compensatie (optioneel, `kerf` in de link): buitenranden schuiven kerf/2 naar buiten en gaten kerf/2 naar binnen.
- Graveren gaat uit met `labels=0`. Een collega graveert bewust niets, omdat graveren op 3 mm karton heet kan worden.
  Probeer het eerst op een restje karton.

## Maten instellen (docent)
Leerlingen werken op hun eigen apparaat, dus de maten staan in de link die je deelt:

```
https://tiny-house-creator.vercel.app/?L=194&W=98&H=50&T=3&labels=1
```

| Parameter | Betekenis | Standaard | Bereik |
|---|---|---|---|
| `L` | binnenlengte (mm) | 194 | 80–400 |
| `W` | binnenbreedte (mm) | 98 | 60–250 |
| `H` | binnenhoogte (mm) | 50 | 30–120 |
| `T` | kartondikte (mm) | 3 | 1–6 |
| `kerf` | wat de laser wegbrandt (mm); alleen invullen als de vingers te los zitten | 0 | 0–0,5 |
| `labels` | namen en lijmlijnen graveren (`1` aan, `0` uit) | 1 | |

- Ontbreekt een parameter, dan geldt de standaardwaarde. De link wint altijd van wat op het
  apparaat bewaard is, ook bij het openen van een kopie.
- Leerlingen zien het blok "Instellingen docent" niet. Open de app met `?docent=1` om het te zien,
  kies de maten en klik op **Kopieer link voor leerlingen**. Die link (zonder `docent=1`) deel je met de klas.
- Muren die niet meer passen na een maatwijziging worden weggehaald.

## Opslag
Het project wordt automatisch bewaard in de browser (localStorage, sleutel `tinyhouse-v1`).
Met "Kopie bewaren" en "Kopie openen" gaat het via een .json bestand.
Naam, klas en idee horen niet bij Ongedaan maken: wat je typt blijft staan.

## Werkt op
Chrome, Edge, Safari en Firefox, ook op oudere iPads en Chromebooks (die krijgen alleen geen donkere modus).
Op een telefoon werkt alles, maar de bouwplaat is dan erg klein.
