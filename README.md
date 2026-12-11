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

## Gebruik
Open `index.html` in een browser (Chrome, Edge, Safari of Firefox). Niets installeren.
Alles staat in deze map, ook three.js en de lettertypes: de app doet geen verzoeken naar
andere websites (geen CDN, geen Google Fonts) en werkt lokaal ook zonder internet.

## Snijbestand
- Rood (#FF0000): snijden.
- Blauw (#0000FF): graveren of scoren (namen, labels, lijmlijnen voor binnenmuren).
- Binnenmaat standaard 200 × 100 × 50 mm, karton 3 mm. De maten komen uit de link
  (zie "Maten instellen").
- De gebruikte maten staan in de bestandsnaam (`tinyhouse_1B_Sam_200x100x50_karton3.svg`),
  in het gegraveerde vloerlabel en in de `<desc>` van het SVG-bestand.
- Past het niet op één plaat van de P2S (600 × 308 mm), dan krijgt de leerling één
  bestand per plaat (`…_plaat1van2.svg`, `…_plaat2van2.svg`).
- Vingerverbindingen: ongeveer 22 mm per vinger, altijd een oneven aantal.
  Verticale hoeken: 3 delen, middelste deel als tab in de korte muur.

## Maten instellen (docent)
Leerlingen werken op hun eigen apparaat, dus de maten staan in de link die je deelt:

```
https://tiny-house-creator.vercel.app/?L=200&W=100&H=50&T=3&labels=1
```

| Parameter | Betekenis | Standaard | Bereik |
|---|---|---|---|
| `L` | binnenlengte (mm) | 200 | 80–400 |
| `W` | binnenbreedte (mm) | 100 | 60–250 |
| `H` | binnenhoogte (mm) | 50 | 30–120 |
| `T` | kartondikte (mm) | 3 | 1–6 |
| `labels` | namen en lijmlijnen graveren (`1` aan, `0` uit) | 1 | |

- Ontbreekt een parameter, dan geldt de standaardwaarde. De link wint altijd van wat op het
  apparaat bewaard is, ook bij het openen van een reservekopie.
- Leerlingen zien het blok "Instellingen docent" niet. Open de app met `?docent=1` om het te zien,
  kies de maten en klik op **Kopieer link voor leerlingen**. Die link (zonder `docent=1`) deel je met de klas.
- Muren die niet meer passen na een maatwijziging worden weggehaald.

## Opslag
Het project wordt automatisch bewaard in de browser (localStorage, sleutel `tinyhouse-v1`).
Met "Reservekopie maken" en "Reservekopie openen" gaat het via een .json bestand.
