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
- Binnenmaat standaard 200 × 100 × 50 mm, karton 3 mm. Aan te passen onder
  "Instellingen docent".
- Vingerverbindingen: ongeveer 22 mm per vinger, altijd een oneven aantal.
  Verticale hoeken: 3 delen, middelste deel als tab in de korte muur.

## Opslag
Het project wordt automatisch bewaard in de browser (localStorage, sleutel `tinyhouse-v1`).
Met "Reservekopie maken" en "Reservekopie openen" gaat het via een .json bestand.
