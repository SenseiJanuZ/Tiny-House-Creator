# Vergelijking: mijn versie en die van de collega

> **Stand na het bouwen (11 december 2026):** alles uit dit advies en de open punten uit AUDIT.md en
> REVIEW-DIDACTIEK-UX.md zijn gebouwd (commits `f8c4565` t/m `c5cd5e0`). Bewust niet gedaan: muren inkorten bij
> een maatwijziging (besluit docent), graveren standaard uitzetten (eerst testen op de P2S), kamernamen
> (vervangen door het veld "Wat is jouw idee?") en `touch-action` alleen tijdens slepen (nodig voor het verslepen van muren).

Datum: 11 december 2026
- **Mijn versie:** `index.html` in deze repo (commit `6ae9714`).
- **Collega:** map `tinyhouse-bouwplaat 2` (`index.html`, 414 regels). Die staat naast de repo en niet erin, dus hij hoeft niet in `.gitignore`.

Alleen advies, er is geen code veranderd. Beide versies zijn helemaal gelezen en in Playwright geopend met hetzelfde voorbeeldhuisje
(194 × 98 × 50, twee binnenmuren, een deur, een raam, een deur in B1), op 1300 px met de muis en op 390 px met touch.
De screenshots staan in [`docs/vergelijking/`](docs/vergelijking/) (`mijn_…` en `collega_…`, telkens `start`, `muur_gekozen` en `eind`).
De bevindingen uit [AUDIT.md](AUDIT.md), [AUDIT-UX.md](AUDIT-UX.md) en [REVIEW-DIDACTIEK-UX.md](REVIEW-DIDACTIEK-UX.md) zijn meegenomen.

De collega is uitgegaan van dezelfde eerste versie als ik. De meeste code (vingers, uitslag, 3D) is nog gelijk, en daardoor is overnemen relatief eenvoudig.

## Top 5 om eerst over te nemen
1. **Binnenmuren verslepen, met een magneet tegen de zijkant van andere muren.** Het grootste gemis in mijn versie: nu moet een leerling een
   verkeerd geplaatste muur weghalen en opnieuw tekenen. *Middel werk.*
2. **Muur langer of korter maken met sleepbolletjes en een lengteveld, met een duidelijke melding als het niet kan.** Dit lost ook
   review-punt 4.4 op (getallen die stil worden aangepast). *Middel werk.*
3. **De A- en B-rondjes op de uiteinden, en "Andere kant bekijken".** Dat helpt bij ruimtelijk inzicht: welke kant van de muur zie ik?
   Dit sluit aan op review-punt 1.3. *Klein tot middel werk.*
4. **Pijltjestoetsen: 1 mm schuiven, met Shift 5 mm.** Precies werken op een Chromebook zonder te slepen. *Klein werk.*
5. **Gravering heroverwegen.** De collega graveert bewust niets, omdat graveren bij 3 mm karton te veel warmte zou geven. Test dit op de P2S. Klopt het,
   zet dan in mijn versie de standaard op `labels=0`, of graveer alleen de naam klein op de vloer. *Klein werk.*

---

## Tabel per functie

✔ = aanwezig, ✘ = niet aanwezig. "Hoe goed" is gemeten of bekeken in de Playwright-run.

| Functie | Mijn versie | Collega | Hoe goed (mijn / collega) |
|---|---|---|---|
| **Gereedschappen** | | | |
| Binnenmuur tekenen | ✔ | ✔ + magneet | Gelijk; de collega klikt de muur tegen de zijkant van een andere muur (binnen 4 mm). |
| Binnenmuur verslepen | ✘ | ✔ | Gemeten: bij de collega verschuift slepen B2 van y = 60 naar 70 (met 5 mm-raster). Bij mij gebeurt er niets. |
| Binnenmuur langer/korter | ✘ (weghalen en opnieuw tekenen) | ✔ bolletjes + lengteveld (0,5 mm) + "welke kant blijft staan" | De bolletjes zijn **17,9 px** op 1300 px, maar maar **8,3 px** op 390 px: te klein voor een vinger. |
| Pijltjestoetsen | ✘ | ✔ 1 mm / Shift 5 mm | Gemeten: ↓ schuift B2 bij de collega 1 mm. |
| Deur/raam in binnenmuur via de plattegrond | ✔ | ✘ (alleen via de rij onderaan) | De collega geeft dan "Klik op een muur. Dat zijn de bruine stukken rond de vloer." |
| Raakvlak binnenmuur | ✔ ~20 px, schaalt mee | ✔ vast 4 mm aan elke kant | Beide goed op de laptop; mijn versie is iets ruimer op 390 px. |
| Deuren blijven op hun plek bij inkorten | n.v.t. | ✔ | Goed opgelost (de `u` schuift mee als kant A verandert). |
| Ongedaan maken | ✔ (1 stap) | ✘ | Bij de collega is werk echt weg. |
| Alles wissen | ✔ dubbelklik wist niets | ✘ **dubbelklik wist alles** (gemeten) | |
| **Meldingen en feedback** | | | |
| Gaten te dicht, muur op deur, muren op elkaar | ✔ | ✔ | De collega formuleert iets natuurlijker: "Op **de achterwand** zitten…" |
| Kruisende muren | ✔ | ✘ | |
| Muur te lang | ✘ (stil afgerond) | ✔ "Langer dan 72,5 mm kan niet, want dan komt de muur buiten de vloer." | Een goed voorbeeld van feedback met een reden (review 4.2). |
| Fouten op de bouwplaat aanwijzen | ✘ | ✘ | Bij beide open (review 4.1, hoog). |
| Hint bij Kiezen en schuiven | 19 woorden | **67 woorden** | Bij de collega neemt de hint op 390 px bijna een half scherm in ([collega_390_muur_gekozen](docs/vergelijking/collega_390_muur_gekozen.png)). |
| **3D** | | | |
| 3D + muren omhoog klappen | ✔ | ✔ | Vrijwel gelijke code. |
| T-aansluiting binnenmuren klopt | ✔ via inkorten (T/2) | ✔ via magneet (muur stopt tegen de zijkant) | Werkt beide. Bij de collega alleen als de magneet pakt (binnen 4 mm); handmatig op de hartlijn zetten kan nog. |
| Zelf gehost (werkt zonder CDN) | ✔ | ✘ (cdnjs, jsDelivr, Google Fonts) | Gemeten: 0 tegen 4 externe verzoeken. |
| **Snijbestand** | | | |
| Maten in mm, rood = snijden | ✔ | ✔ | Bij beide 522 × 171 mm voor het voorbeeld. |
| Vingerverbindingen | ✔ | ✔ | Zelfde algoritme. |
| Kerf-compensatie | ✘ | ✘ | Bij geen van beide (AUDIT 1.4, laag). |
| Gravering (naam, onderdeel, lijmlijnen) | ✔ (12 blauwe elementen, uit te zetten met `labels=0`) | ✘ bewust niets | Zie top 5 punt 5. |
| Tekst past op het onderdeel | ✔ | n.v.t. | |
| Bestandsnaam | `tinyhouse_1B_Sam_194x98x50_karton3.svg` | **altijd `tinyhouse.svg`** | Bij de collega krijg je 30 bestanden met dezelfde naam. |
| Meerdere platen als het niet past | ✔ | ✘ (alleen een melding) | |
| Binnenmuur gespiegeld snijden ("andere kant") | ✘ | ✔ | Het snijbestand volgt de gekozen kant. |
| **Bewaren en openen** | | | |
| Vanzelf bewaren | ✔ | ✔ | |
| Kopie bewaren/openen | ✔ ("Reservekopie", ook met Tab) | ✔ ("Project", label niet met Tab te bereiken) | |
| Bestand controleren bij openen (XSS) | ✔ `schoon()` | ✘ | AUDIT 2.1 geldt nog bij de collega. |
| Oude projecten 200×100 omzetten | ✘ (muren die niet passen gaan weg; zo besloten) | ✔ muren worden ingekort | Ik heb hier bewust "nee" op gezegd. |
| **Docent** | | | |
| Maten via de link (`?L=…`) | ✔ | ✘ | |
| Docentblok verborgen voor leerlingen | ✔ (alleen met `?docent=1`) | ✘ zichtbaar voor iedereen | |
| Naam en klas | ✔ | ✘ **geen naamveld** | De docent ziet niet van wie een bestand is. |
| **Teksten en uitleg** | | | |
| Intro | ✔ lasersnijder en karton genoemd | ✔ korter: "Je huisje is opengeklapt…" | De intro van de collega is korter en past beter bij review 3.1. |
| Stappenbalk | ✔ vinkt af, met links | ✘ alleen versiering (4 stappen) | |
| Vraag "Ga verder met…?" | ✔ (review 6.2: op een eigen device overbodig) | ✘ | Hier is de collega zonder deze vraag eigenlijk beter af. |
| **Touch en kleine schermen** | | | |
| Aanpassen-paneel onder de bouwplaat op < 900 px | ✔ | ✘ | |
| Knoppen ≥ 44 px | ✔ | ✔ | |
| Sleepbolletjes groot genoeg | n.v.t. | ✘ 8,3 px op 390 px | |

---

## Wat ik kan overnemen

### 1. Binnenmuren verslepen + magneet
- **Wat:** met Kiezen en schuiven een binnenmuur verslepen (horizontaal of verticaal, per 5 mm). Komt hij binnen 4 mm van een andere muur,
  dan klikt hij tegen de zijkant aan, rekening houdend met de kartondikte (`endTargets`, `lineTargets`, `mag` bij de collega).
- **Waarom voor klas 1:** 12-jarigen ontwerpen door te proberen en te schuiven, niet door vooraf precies te plannen. Nu moet een leerling een muur
  weghalen en opnieuw tekenen, en dat ontmoedigt. De magneet voorkomt kieren en overlap zonder dat de leerling hoeft te rekenen.
- **Werk:** middel (~40 regels).
- **Botst met:** mijn `trims()` (inkorten op de hartlijn). Dat zit elkaar niet in de weg: een muur die tegen de zijkant geklikt is, ligt niet op de
  hartlijn, dus `trims()` geeft dan 0. Houd `trims()` voor oude projecten. Verder nodig: `pushUndo()` aan het begin van het slepen,
  een kleine drempel (3 px) voordat slepen begint (anders schuift een tik op een iPad de muur al), en `scrollProps()` pas na het loslaten (werkt al zo).

### 2. Langer/korter: sleepbolletjes + lengteveld + melding
- **Wat:** twee gele bolletjes op de uiteinden van de gekozen muur. In het paneel een lengteveld (stappen van 0,5 mm), een keuze "Welke kant blijft
  staan?" en een rode melding als het niet kan ("Langer dan … mm kan niet, want dan komt de muur buiten de vloer").
- **Waarom:** direct manipuleren (bolletjes) past bij deze leeftijd. De melding met een reden is precies wat review 4.2 en 4.4 vragen.
- **Werk:** middel (~30 regels).
- **Botst met:** niets. Wel aanpassen: maak de bolletjes even groot als mijn raakvlak (~20 px op het scherm). Bij de collega zijn ze op 390 px maar 8,3 px.
  "Welke kant blijft staan?" met een keuzelijst is voor 12 jaar abstract. Laat hem alleen zien als geen van beide kanten tegen een muur zit,
  en kies anders automatisch de kant die tegen een muur zit (de collega doet dat al als startwaarde).

### 3. A- en B-rondjes + "Andere kant bekijken"
- **Wat:** duidelijke rondjes met A en B op de uiteinden van elke binnenmuur, zowel in de plattegrond als bij het onderdeel eronder. Met een knop
  draai je de tekening van het onderdeel om, en het snijbestand volgt dezelfde kant.
- **Waarom:** de leerling ziet welke kant van de muur hij bekijkt. Dat is precies de verwarring uit review 1.3 ("Afstand van links"). In mijn
  versie zijn A en B piepkleine letters (3,3 px op 390 px). De rondjes van de collega zijn op de laptop goed leesbaar
  ([collega_1300_muur_gekozen](docs/vergelijking/collega_1300_muur_gekozen.png)).
- **Werk:** klein voor de rondjes (een functie `badge`), middel voor het omdraaien (`flip` in `toNet`/`fromNet`, export en vensters).
- **Botst met:** mijn label "A links, B rechts" boven het onderdeel. Vervang dat door de rondjes. Bij het omdraaien moet `graveer()` de tekst niet
  spiegelen. Dat gebeurt niet, want alleen de x-coördinaten van de vormen draaien om. Test het wel met een deur erin.

### 4. Pijltjestoetsen
- **Wat:** wat gekozen is, schuift 1 mm op (met Shift 5 mm). Dat werkt voor muren, deuren en ramen.
- **Waarom:** precies werken zonder fijne motoriek; handig op een Chromebook en voor leerlingen die moeite hebben met slepen.
- **Werk:** klein (~10 regels in de bestaande `keydown`).
- **Botst met:** mijn Ctrl/⌘+Z in dezelfde handler (dat gaat samen). Let op: `pushUndo()` per toetsdruk zou de enige stap terug opmaken.
  Bewaar daarom alleen bij de eerste druk van een reeks (bijv. pas weer na 1 s zonder toets).

### 5. Gravering: standaard uit, of minder
- **Wat:** de collega graveert niets ("graveren geeft bij 3 mm karton te veel warmte").
- **Waarom:** als dat klopt, voorkom je verbrande of zwakke plekken in het karton. Ik kon het niet testen.
- **Werk:** klein. Zet in `urlMaten()` de standaard voor `labels` op 0, of graveer alleen de naam op de vloer (één regel in `exportSVG`).
- **Botst met:** de naam op elk onderdeel helpt de docent bij het uitzoeken na het snijden. Valt de gravering weg, laat de bestandsnaam en de
  `<desc>` dan de naam blijven dragen (dat doen ze al).

### Kleinere dingen
- **Natuurlijke zinnen in meldingen** (`wzin`: "op de achterwand" in plaats van "Achterwand:"). *Klein, botst niet.*
- **Kortere intro:** "Je huisje is opengeklapt. De muren liggen plat rond de vloer." Combineer met mijn zin over de lasersnijder. *Klein.*
- **Niet overnemen:** de hint van 67 woorden (te veel voor 12 jaar; verdeel hem liever over de situatie: muur gekozen → hint over bolletjes),
  de vaste naam `tinyhouse.svg`, het ontbrekende naamveld en de CDN-links.

---

## Wat mijn versie beter doet (niet kwijtraken)
- **Docent:** maten via de link, het docentblok verborgen, naam en klas, en de maten in de bestandsnaam en `<desc>`.
- **Werk niet kwijtraken:** Ongedaan maken (Ctrl/⌘+Z), Alles wissen bestand tegen dubbelklikken.
- **Snijbestand:** verdeeld over P2S-platen, tekst die op het onderdeel past, binnenmuren die op een binnenmuur aansluiten T/2 korter, en een melding bij kruisende muren.
- **Robuust:** geen externe verzoeken (offline en AVG), en een project wordt gecontroleerd bij openen (geen XSS of onzinmaten).
- **Touch en klein scherm:** het Aanpassen-paneel staat onder de bouwplaat en schuift vanzelf in beeld; een deur in een binnenmuur zet je via de plattegrond.
- **Uitleg:** een stappenbalk die afvinkt en een korte hint per situatie.

## Wat bij beide nog open staat (uit de audits en de review)
- Fouten op de bouwplaat aanwijzen (review 4.1, **hoog**).
- De vraag "Ga verder met…?" weghalen nu leerlingen een eigen device hebben (review 6.2, **hoog**; geldt alleen voor mijn versie).
- Meer dan één stap terug (review 8.2).
- Een 3D-weergave die alleen tekent als er iets verandert, en het vrijgeven van geheugen (AUDIT 3.1, 3.3; bij beide gelijk).
- Een fallback voor `light-dark()` op oudere iPads en Chromebooks (AUDIT 4.3; bij beide gelijk).
- Kerf-compensatie (AUDIT 1.4; bij beide niet).

Alles hierboven past in één `index.html`, zonder framework of build-stap.
