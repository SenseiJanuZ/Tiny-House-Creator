# Tiny House bouwplaat

Webapp voor het Tiny House project (D&T, brugklas). Leerlingen tekenen binnenmuren, zetten
deuren en ramen op een uitgeklapte bouwplaat, bekijken het huisje in 3D en downloaden een
snijbestand voor de lasersnijder.

## Belangrijk
- **Eén bestand**: de hele app zit in `index.html` (HTML, CSS en JavaScript). Geen build-stap, geen frameworks om te installeren.
- **Geen externe verzoeken**: three.js staat in `vendor/`, de lettertypes in `fonts/`. Niet aanpassen; geen CDN's of Google Fonts terugzetten (betrouwbaarheid op schoolnetwerken, AVG).
- **Nederlandstalig, voor brugklassers**: alle teksten in de app in eenvoudig Nederlands. Communicatie met de docent ook in het Nederlands.
- **Export in mm voor de xTool P2S**: het snijbestand is een SVG met maten in millimeters.
- **Kleuren in het snijbestand**: rood `#FF0000` = snijden, blauw `#0000FF` = graveren/scoren. Niet veranderen.
- `voorbeeld_snijbestand.svg` laat zien wat de app exporteert.

## Testen
```
pip install playwright && playwright install chromium
python test/test_app.py
```
Het script opent de app headless, laadt een voorbeeldproject, maakt `test/screenshot.png` en
downloadt `test/snijbestand.svg` (beide staan in `.gitignore`). Het moet eindigen met
`Fouten: geen`. Bekijk na een wijziging de screenshot en het snijbestand.

## Afspraak: committen en pushen
Na elke afgeronde verbetering: commit met een duidelijke Nederlandse commitboodschap
(bijv. "Ramen kunnen nu ook op de zijmuren") en push naar `main`.
Vercel zet `main` automatisch online, dus push alleen werk dat af is en getest.
