# UX-audit – Tiny House bouwplaat (brugklas, 12–13 jaar)

Datum: 11 december 2026 · Onderzocht: `index.html` (commit `289a10b`)
Alleen gerapporteerd, er is geen code veranderd. Zie [AUDIT.md](AUDIT.md) voor de technische audit.

## Hoe getest
De hele flow is als leerling doorlopen met Playwright (Chromium) op **1300 px** (laptop/Chromebook), **390 px** (telefoon, touch)
en **820 px** (iPad staand, touch). Daarbij zijn foute klikken, foute invoer, de Delete-toets, dubbelklikken en het downloaden geprobeerd.
De screenshots staan in [`docs/audit-ux/`](docs/audit-ux/).

## Wat al goed werkt
- Het idee van de **uitgeklapte bouwplaat met 3D ernaast** is sterk. De schuifregelaar "Muren omhoog klappen" laat precies zien hoe
  de bouwplaat het huisje wordt. Het 3D-beeld werkt direct met wat je tekent.
- Het actieve gereedschap is goed te zien (groen gevuld). Alle knoppen zijn ≥ 44 px hoog.
- De meldingen zijn al in gewone taal ("Houd minstens 3 mm karton ertussen", "Die muur is te kort").
- Bij een lege naam staat er meteen een vriendelijke melding. Het bestand krijgt een goede naam: `tinyhouse_1B_Test_Leerling.svg`.
- Het snijbestand is voor de docent goed leesbaar: elk onderdeel heeft naam, klas en welk onderdeel het is
  ([06](docs/audit-ux/06_snijbestand_docent.png)).

![Start op 1300 px](docs/audit-ux/01_start_1300.png)

---

## Bevindingen

### 1. Context: snapt een leerling wat dit is?

**1.1 Nergens staat waarvoor het is: karton, lasersnijder, zelf in elkaar zetten** – ernst: **middel**
- Waar: de kop (de introtekst onder de titel).
- Probleem: "Klap je huisje open: de muren liggen om de vloer heen. Wat je op de vloer tekent, loopt over de rand door naar de muur."
  Een leerling leest hier niet dat er een **echte kartonnen maquette** uit komt, dat de **lasersnijder** de onderdelen uitsnijdt, en
  waarom de muren plat om de vloer liggen. De tweede zin is vaag (wát loopt door?).
- Nieuwe tekst:
  > Ontwerp je eigen tiny house. Hieronder zie je het huisje **opengeklapt**: de vloer in het midden, de vier muren eromheen.
  > Teken binnenmuren, zet deuren en ramen, en download je bestand. De lasersnijder snijdt de onderdelen dan uit karton
  > en jij zet ze in elkaar.

**1.2 De stappenbalk is versiering en geen leidraad** – ernst: **middel**
- Waar: de kop, "1 Naam … 5 Download snijbestand".
- Probleem: de stappen zijn niet aan te klikken, laten niet zien wat al klaar is en staan los van de schermdelen. Ze lijken wel op
  knoppen: bij het testen klikte een selector op "Deuren en ramen" in plaats van op de knop Deur, en een leerling zal hetzelfde proberen.
  Op 390 px nemen ze een half scherm in ([07](docs/audit-ux/07_start_390.png)).
- Kleinste oplossing: maak er een checklist van die zichzelf afvinkt bij elke `render()`: naam ingevuld ✓, minstens één binnenmuur ✓,
  minstens één deur ✓, gedownload ✓. Elke stap wordt een link naar het juiste deel (`#naam`, `#ed`, `#three`, `#dl`).
  Geef de stappen een andere vorm dan de knoppen (bijv. geen pilvorm, maar een genummerde regel).

**1.3 De plattegrond en de "rij onder de bouwplaat" worden niet uitgelegd** – ernst: **middel**
- Waar: de bouwplaat. De binnenmuren staan twee keer: als zwarte streep op de vloer en als losse plaat onderaan.
- Probleem: een leerling snapt niet dat de zwarte streep "van bovenaf gezien" is en dat de plaat onderaan het onderdeel zelf is.
  Het label "Binnenmuur B1 · 100 mm lang · A links, B rechts" helpt niet: A en B zijn op een laptop 7 px groot, op een telefoon 3 px.
- Nieuwe labeltekst: **"Binnenmuur B1 (100 mm) – dit wordt het onderdeel"**. Zet boven de vloer een klein bijschrift:
  **"Vloer – van bovenaf gezien"**. Laat A/B weg of maak ze even groot als "B1".

### 2. Tekst: korter, gewoner, zonder vakjargon

| Waar | Nu | Voorstel |
|---|---|---|
| Gereedschap | Selecteren en schuiven | **Kiezen en schuiven** |
| Gereedschap | Binnenmuur tekenen | Binnenmuur tekenen (goed zo) |
| Gereedschap | Deur / Raam | **Deur zetten / Raam zetten** |
| Hint Kiezen | Klik op een deur, raam of binnenmuur om die te kiezen. Sleep een deur of raam om hem te verschuiven. | **Tik op een deur, raam of binnenmuur om hem aan te passen. Deuren en ramen kun je ook verslepen.** |
| Hint Muur | Sleep op de vloer om een binnenmuur te tekenen. De muur springt per 5 mm en loopt altijd recht. | **Sleep over de vloer (het grote vlak in het midden). De muur loopt altijd recht.** |
| Hint Deur | Klik op een muur om daar een deur te zetten. Een deur begint altijd bij de vloer. | **Tik op een muur rond de vloer. Deur in een binnenmuur? Tik dan op die muur in de rij onderaan.** |
| Hint Raam | Klik op een buitenmuur of binnenmuur om daar een raam te zetten. | **Tik op een muur rond de vloer, of op een binnenmuur in de rij onderaan.** |
| Fout: mis geklikt | Klik precies op een muur (bruin vlak rond de vloer). | **Dat is de vloer. Tik op een van de vier muren eromheen.** (de vloer is óók bruin, dus "bruin vlak" helpt niet) |
| Fout: binnenmuur in plattegrond | (zelfde melding) | **Wil je een deur in B1? Tik dan op B1 in de rij onderaan.** |
| Fout: te kort | Die muur is te kort. Sleep een langere lijn (minimaal 15 mm). | **Te kort! Sleep een langere muur (minstens anderhalf hokje).** |
| Paneel | Eigenschappen | **Aanpassen** |
| Paneelveld | Afstand tot linkerkant (mm) + "Linkerkant = zoals je de muur van binnenuit ziet." | **Afstand van links (mm)** + "**Links = als je in het huisje staat en naar deze muur kijkt.**" |
| Waarschuwing | Op Achterwand zitten twee openingen te dicht op elkaar. Houd minstens 3 mm karton ertussen. | **Achterwand: twee gaten zitten te dicht op elkaar. Schuif ze verder uit elkaar.** |
| Waarschuwing | Binnenmuur B1 komt tegen Voorwand precies waar een deur zit. | **Binnenmuur B1 komt precies op een deur in de voorwand. Schuif de deur opzij.** |
| Waarschuwing | Binnenmuur B1 en B2 liggen over elkaar. | **B1 en B2 liggen op dezelfde plek. Haal er één weg.** |
| Knop | Download snijbestand (SVG) | **Download voor de lasersnijder** ("SVG" zegt een brugklasser niets) |
| Na downloaden | Snijbestand gemaakt: 536 × 173 mm. Lever het in bij je docent. | **Klaar! Je bestand staat bij je Downloads: tinyhouse_1B_Test_Leerling.svg. Lever het in bij je docent.** |
| Te groot | … Let op: groter dan het werkvlak van de P2S (600 × 308 mm). Verdeel de onderdelen over twee platen. … | **Let op: je huisje past niet op één plaat van de lasersnijder. Laat dit aan je docent zien.** (een leerling kan zelf geen platen verdelen) |
| Download mislukt | Downloaden lukt hier niet. Open de app als bestand in je browser. | **Downloaden lukte niet. Vraag je docent om hulp.** |
| Knoppen | Project bewaren / Project openen | **Reservekopie maken / Reservekopie openen** + regel eronder: "**Je werk wordt vanzelf bewaard op dit apparaat.**" |
| Openen mislukt | Dit bestand kan ik niet openen. | **Dit bestand werkt niet. Kies het .json-bestand dat je eerder met "Reservekopie maken" hebt gemaakt.** |
| Knop | Alles wissen / Zeker weten? Klik nog eens | **Opnieuw beginnen / Echt alles weg? Tik nog een keer** (zie 4.1) |
| 3D | Sleep in het 3D beeld om het huisje te draaien. Scroll om in of uit te zoomen. | **Sleep om het huisje te draaien. Zoomen: scrollen, of knijpen met twee vingers.** |
| Snijbestand, vloer | … · vloer · voorkant | **… · vloer · deze kant = voorwand** ("voorkant" lijkt op "bovenkant/onderkant") |
| Snijbestand, muren | … · Achterwand · binnenkant | **… · Achterwand · binnen** (korter, en het past beter, zie AUDIT.md 1.2) |

Woorden die voor docenten mogen blijven (bij Instellingen docent): graveren, lijmlijnen, MakerCase, binnenmaten.

### 3. UI/UX: zien, tikken, lezen

**3.1 Op iPad (staand) en telefoon zie je het Aanpassen-paneel niet** – ernst: **hoog**
- Waar: `main` wordt onder 900 px één kolom. Een iPad staand is 820 px breed, en ook dan is het één kolom.
- Gemeten: na het tikken op een raam begint "Eigenschappen" op **1886 px** (iPad, scherm 1180 hoog) en op **1498 px** (telefoon,
  scherm 844). De leerling ziet alleen een dun geel randje om het raam en denkt dat er niets gebeurt. Verwijderen kan alleen in dat paneel.
- Screenshot: [08_selectie_390.png](docs/audit-ux/08_selectie_390.png).
- Kleinste oplossing: zet in de breedte < 900 px het paneel `#props` direct **onder de bouwplaat** (met CSS `order`, of
  door het in de eerste `section` te zetten), en scroll er bij een selectie naartoe met `scrollIntoView({block:'nearest'})`.

**3.2 Binnenmuren zijn te dun om aan te tikken** – ernst: **middel**
- Gemeten: op een laptop (1300 px) is een binnenmuur ~6 px dik, op een telefoon **2,8 px**. Met een vinger mis je hem bijna altijd.
- Kleinste oplossing: een onzichtbare, dikke lijn als raakvlak over elke binnenmuur (zie AUDIT.md 4.1).

**3.3 Kleine tekst en weinig contrast op de bouwplaat** – ernst: **middel**
- Gemeten op 390 px: wandnamen **5 px**, "Binnenmuur B1 …" **4,7 px**, A/B **3,3 px**. Op 1300 px is A/B 7 px. Het vloerlabel "vloer 200 × 100"
  is donkerbruin op lichtbruin met 70 % transparantie (contrast ~2 : 1) en valt deels achter B1.
- Kleinste oplossing: vaste minimale lettergrootte (bijv. `font-size` omrekenen zodat het ≥ 11 px blijft), A/B weglaten, en
  het vloerlabel niet transparant maken en naar linksboven in de vloer zetten.

**3.4 Fouten verschijnen ver van de plek waar het misgaat** – ernst: **middel**
- Waar: "Controle en downloaden" staat rechtsonder, onder 3D en Aanpassen. Op 1300 × 900 valt het onder de vouw, op iPad en telefoon
  drie schermen lager ([04](docs/audit-ux/04_waarschuwingen_wissen_1300.png)).
- Probleem: de leerling ziet niet dát er iets mis is, en ook niet wélk raam het is. Op de bouwplaat zelf is niets gemarkeerd.
- Kleinste oplossing: kleur de openingen of muren uit een waarschuwing rood omlijnd op de bouwplaat. Zet het aantal waarschuwingen in
  de hintbalk: "**⚠ 1 ding om te verbeteren – kijk bij Controle**".

**3.5 Getallen worden stil aangepast, en alleen na Enter** – ernst: **middel**
- Waar: Aanpassen-paneel (breedte, hoogte, afstand).
- Gemeten: een raamhoogte van 200 mm wordt zonder uitleg **37**. Een getypte breedte telt pas na Enter of na het verlaten van het veld,
  en daarna verliest het veld de focus (het hele paneel wordt opnieuw gebouwd).
- Kleinste oplossing: toon bij afronden een korte regel: "**Hoogte kan hier maximaal 37 mm zijn.**" Laat de focus in het veld staan
  door alleen de waarden bij te werken in plaats van het paneel opnieuw te bouwen.

**3.6 De foutmelding blijft staan** – ernst: **laag**
- Waar: de hintbalk ([02](docs/audit-ux/02_deur_op_vloer_1300.png)).
- Probleem: na een foute tik blijft "Klik precies op een muur…" staan, ook na een goede tik. Dat is verwarrend.
- Kleinste oplossing: zet bij elke geslaagde actie de normale hint terug (`$('hint').textContent=HINTS[tool]`).

**3.7 Gereedschap gedraagt zich verschillend** – ernst: **laag**
- Bevestigd: na het zetten van een deur springt het gereedschap terug naar Kiezen, na het tekenen van een muur blijft het op Muur staan.
- Kleinste oplossing: laat de hint na het zetten zeggen wat er gebeurde: "**Deur gezet! Nog een? Kies opnieuw Deur zetten.**"

**3.8 Contrast van de downloadknop** – ernst: **laag**
- Wit op `#e8352b` is 4,2 : 1 (onder de norm van 4,5 : 1). Met `#d42a20` is het opgelost.

### 4. Flow: waar ga je per ongeluk iets kapotmaken?

**4.1 Dubbelklikken op "Alles wissen" wist alles meteen** – ernst: **hoog**
- Bevestigd: met één **dubbelklik** zijn alle binnenmuren en openingen weg. De bevestiging ("Zeker weten? Klik nog eens") werkt
  alleen als je rustig twee keer klikt, en leerlingen dubbelklikken vaak. Er is geen ongedaan maken.
- Kleinste oplossing: accepteer de tweede klik pas na 600 ms, of gebruik `confirm('Echt alles weg? Dit kun je niet terugzetten.')`.
  Maak de knop in de bevestigingsstand rood, nu ziet hij er hetzelfde uit ([04](docs/audit-ux/04_waarschuwingen_wissen_1300.png)).

**4.2 Backspace/Delete verwijdert direct, ook als je denkt dat je ergens anders bent** – ernst: **middel**
- Bevestigd: met een raam geselecteerd en de focus op een gereedschapsknop verwijdert **Backspace** het raam. Dat gebeurt bijvoorbeeld als een leerling denkt
  dat ze in het naamveld zit. Er is geen ongedaan maken.
- Kleinste oplossing: één stap **Ongedaan maken** (knop + Ctrl/⌘+Z). Bewaar vóór elke wijziging `JSON.stringify(S)` in een variabele
  `vorige`. Dat is genoeg voor wissen, Delete en per ongeluk slepen.

**4.3 Gedeelde iPads/Chromebooks: je ziet het project van de vorige leerling** – ernst: **hoog** (als apparaten gedeeld worden)
- Waar: automatisch bewaren in de browser.
- Probleem: op een iPad uit de klassenkar opent de app met de naam en het huisje van de leerling van het vorige uur. "Alles wissen"
  laat de naam staan. Het risico is dat een leerling verder werkt in andermans ontwerp, of het per ongeluk wist.
- Kleinste oplossing: staat er bij het openen al een project met een naam, toon dan één vraag:
  "**Ga verder met het huisje van Test Leerling (1B)? [Ja, verder] [Nee, begin nieuw]**". "Begin nieuw" wist ook de naam en klas.

**4.4 Deur in een binnenmuur: vastlopen** – ernst: **hoog**
- Bevestigd: met Deur zetten op binnenmuur B1 in de plattegrond tikken geeft "Klik precies op een muur (bruin vlak rond de vloer)".
  Dat is logisch voor de computer, maar niet voor een leerling: B1 ís een muur. Dat het via de rij onderaan moet, staat alleen in
  het Aanpassen-paneel van de binnenmuur.
- Kleinste oplossing: herken een tik op een binnenmuur in de plattegrond en zet de deur dan gewoon op die muur (positie = waar
  getikt werd). Kan dat niet, gebruik dan de melding "**Wil je een deur in B1? Tik dan op B1 in de rij onderaan.**"

**4.5 "Project openen" overschrijft je werk zonder te vragen** – ernst: **laag**
- Kleinste oplossing: `confirm('Je huidige huisje wordt vervangen. Doorgaan?')` als er al muren of openingen zijn.

**4.6 Waar is mijn bestand?** – ernst: **laag**
- Op een iPad komt het bestand in de app Bestanden > Downloads, op een Chromebook in Bestanden > Downloads. Leerlingen weten dat vaak niet.
- Kleinste oplossing: noem de bestandsnaam en de map in de melding na het downloaden (zie de teksttabel).

**4.7 Binnenmuren kun je niet verplaatsen** – ernst: **laag**
- Alleen verwijderen en opnieuw tekenen. Dat is prima, maar zeg het: zet in het paneel van een binnenmuur
  "**Verkeerd getekend? Verwijder hem en teken een nieuwe.**"

### 5. Docentkant

**5.1 Maten instellen moet per apparaat, en leerlingen kunnen ze ook veranderen** – ernst: **middel**
- Waar: Instellingen docent ([05](docs/audit-ux/05_download_docent_1300.png)).
- Probleem: de maten worden per browser bewaard. Een docent die 120 × 80 × 40 wil, moet dat op 30 apparaten instellen. Elke leerling
  kan het paneel openen en de maten veranderen, en de docent ziet dat niet aan het ingeleverde bestand.
- Kleinste oplossing: lees de maten uit de link, bijv. `…vercel.app/?maten=200x100x50&karton=3`. De docent deelt dan één link. Graveer de maten
  in het vloerlabel: "**Test Leerling 1B · 200×100×50 · karton 3**". Toon het paneel alleen met `?docent` in de link.

**5.2 Een maatwijziging verwijdert stil binnenmuren** – ernst: **middel**
- Zie AUDIT.md 2.3. Voor de docent betekent dit dat een leerling na een maatwijziging muren kwijt is zonder te weten waarom.
- Kleinste oplossing: een melding "**2 binnenmuren pasten niet meer en zijn weggehaald.**"

**5.3 Waarschuwingen gaan niet mee in het bestand** – ernst: **laag**
- Een leerling kan downloaden terwijl er nog waarschuwingen zijn (bijv. twee ramen te dicht op elkaar). De docent ziet dat pas na het snijden.
- Kleinste oplossing: zet het aantal waarschuwingen in de bestandsnaam (`…_LET-OP.svg`), of laat de leerling bevestigen:
  "**Er is nog 1 ding om te verbeteren. Toch downloaden?**"

**5.4 Het snijbestand zelf** – ernst: **laag**
- Goed: rood en blauw zijn duidelijk, elk onderdeel heeft naam, klas en onderdeelnaam, en er is een lijmlijn voor elke binnenmuur
  ([06](docs/audit-ux/06_snijbestand_docent.png)).
- Te verbeteren: lange namen lopen buiten het onderdeel (AUDIT.md 1.2), en het bestand past niet altijd op één plaat (AUDIT.md 1.1).
  Zet de uitleg bij Instellingen docent ook in de README: rood = snijden, blauw = graveren met lage kracht.

---

## Top 5 om eerst te doen
1. **"Alles wissen" beveiligen tegen dubbelklikken + één stap Ongedaan maken** (4.1, 4.2). Daarmee kan een leerling het werk van een
   hele les niet meer per ongeluk kwijtraken.
2. **"Ga verder of begin nieuw?" bij het openen** (4.3). Dit is nodig zodra iPads of Chromebooks gedeeld worden.
3. **Het Aanpassen-paneel direct onder de bouwplaat op iPad en telefoon** (3.1). Nu lijkt kiezen en verwijderen op een iPad niet te werken.
4. **Een deur in een binnenmuur gewoon in de plattegrond laten zetten** (4.4), plus de nieuwe fouttekst bij een tik op de vloer (tabel).
5. **De introtekst en stappenbalk als echte leidraad** (1.1, 1.2), met de tekstvoorstellen uit de tabel van hoofdstuk 2. Dat zijn vooral
   tekstwijzigingen, dus weinig werk met veel effect.
