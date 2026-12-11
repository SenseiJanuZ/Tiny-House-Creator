# Review didactiek en UX/UI – Tiny House bouwplaat (klas 1 VO, ±12 jaar)

Datum: 11 december 2026 · Onderzocht: `index.html` (commit `5ca9c66`, binnenmaat 194 × 98 × 50)
Alleen gerapporteerd, er is geen code veranderd. Eerdere audits: [AUDIT.md](AUDIT.md) en [AUDIT-UX.md](AUDIT-UX.md).

## Hoe getest
Met Playwright als leerling doorlopen, op 1300 px (muis) en 390 px (touch): naam invullen, twee binnenmuren tekenen,
een deur en twee ramen zetten, de voordeur aanpassen, 3D half dichtklappen, bewust fouten maken, ongedaan maken,
downloaden en de pagina herladen. Ook de docentmodus is bekeken.
De screenshots staan in [`docs/review/`](docs/review/) (`01_start` t/m `09_docent`). De metingen hieronder komen uit die run.

## Wat al sterk is
- **De kern klopt didactisch.** Je ziet een uitslag (bouwplaat), een plattegrond (de vloer van boven) en een 3D-model naast elkaar. De
  schuifregelaar "Muren omhoog klappen" laat het verband tussen uitslag en huisje echt zien
  ([05_3d_half_1300](docs/review/05_3d_half_1300.png)).
- **Maakbaarheid zit in het ontwerp.** Meldingen als "twee gaten te dicht op elkaar" en "muren kruisen" leren een leerling denken
  als een maker en niet alleen als tekenaar.
- **Er is een duidelijke route.** De stappenbalk vinkt af (gemeten: `✓✓✓··` na het ontwerpen, `✓✓✓✓✓` na het downloaden). Na een deur
  zegt de hint wat er gebeurde ("Deur gezet op Voorwand"). Een dubbelklik op Alles wissen wist niets meer.
- **Voor de docent:** naam, klas en maten staan in de bestandsnaam (`tinyhouse_1B_Sam_194x98x50_karton3.svg`), op elk onderdeel en
  in het vloerlabel.

---

## Didactiek

### 1. Leerdoelen en ruimtelijk inzicht

**1.1 Leerdoelen staan nergens; de app oefent er meer dan je zou denken** – ernst: **laag**
- De app oefent: (a) uitslag ↔ ruimtelijke vorm, (b) plattegrond (bovenaanzicht) ↔ aanzicht van een muur, (c) jezelf in het huisje
  verplaatsen ("links = als je in het huisje staat"), (d) maten in mm en verhoudingen, (e) ontwerpen met eisen (maakbaarheid).
- Kleinste oplossing: zet deze leerdoelen in de README voor collega's. In de app zelf is dat niet nodig.

**1.2 Geen gevoel voor schaal: wat is 194 mm?** – ernst: **middel**
- Waar: de bouwplaat (hokjes van 10 mm) en het vloerlabel "vloer 194 × 98".
- Probleem: een 12-jarige ziet getallen in mm, maar weet niet dat één hokje 1 cm is, en ook niet hoe groot het huisje in het echt is.
- Kleinste oplossing: één regel onder de bouwplaat: "**Elk hokje is 1 cm. Je huisje wordt 19,4 cm lang en 9,8 cm breed.**"

**1.3 "Afstand van links" werkt op de voorwand andersom dan je op het scherm ziet** – ernst: **middel**
- Gemeten: bij een deur in de voorwand schuift de deur op het scherm **naar links** als je "Afstand van links" met 30 verhoogt. Dat klopt
  (van binnenuit gezien is links andersom), maar het botst met wat de leerling ziet. Bij de achter-, linker- en rechterwand is het weer anders.
- Dit is een mooi leermoment (perspectief nemen), maar nu is het vooral verwarrend.
- Kleinste oplossing: zet op elke muur in de bouwplaat een klein pijltje "← links" aan de kant die van binnenuit links is.
  Leerlingen zien dan zelf dat "links" per muur anders ligt.

**1.4 In 3D zie je niet welke muur de voorwand is** – ernst: **laag**
- Waar: 3D-weergave. In de bouwplaat staan wandnamen, in 3D niet. Een gekozen deur of raam wordt in 3D ook niet aangewezen.
- Kleinste oplossing: kleur de gekozen opening in 3D ook geel (zoals in de bouwplaat), en/of zet een plat label "VOOR" op de vloer
  bij de voorwand.

### 2. Opbouw en differentiatie

**2.1 De eerste hint past niet bij een leeg huisje** – ernst: **middel**
- Gemeten: bij de start staat er "Klik op een deur, raam of binnenmuur om hem aan te passen…", terwijl er nog niets is
  ([01_start_1300](docs/review/01_start_1300.png)).
- Kleinste oplossing: zolang er nog geen muren of openingen zijn, toon dan:
  "**Begin hier: kies Binnenmuur tekenen en sleep over de vloer om kamers te maken.**"

**2.2 Geen voorbeeld om van te leren (startsteun)** – ernst: **middel**
- Probleem: zwakkere leerlingen weten niet hoe een "goed" huisje eruitziet. Een uitgewerkt voorbeeld helpt bij deze leeftijd het meest.
- Kleinste oplossing: een knop "**Bekijk een voorbeeld**" die een kant-en-klaar huisje laadt (2 kamers, voordeur, 2 ramen). Die is
  ongedaan te maken. Tekst erbij: "Dit is een voorbeeld. Klik op Ongedaan maken om terug te gaan naar je eigen huisje."

**2.3 Niets te doen voor snelle leerlingen** – ernst: **middel**
- Probleem: na 10 minuten is het basishuisje klaar. Er is geen volgende uitdaging.
- Kleinste oplossing: een uitklapblok "**Klaar? Probeer een uitdaging**" met vaste tekst:
  1. Geef elke kamer een raam.
  2. Zorg dat je vanuit elke kamer naar buiten kunt lopen.
  3. Maak een gang van minstens 2 hokjes breed.
  4. Zet een raam in een binnenmuur.
  5. Klap de muren half dicht: kun je zien waar je voordeur komt?

### 3. Cognitieve belasting

**3.1 Veel tegelijk in beeld bij de start** – ernst: **laag**
- Gemeten bij de start: **127 woorden en 12 knoppen/velden** in beeld op 1300 px, en 92 woorden en 11 knoppen op 390 px. De introtekst is 4 regels.
- Het blijft te overzien, maar de 3D-weergave, het Aanpassen-paneel en de downloadknop vragen al aandacht voordat de leerling iets getekend heeft.
- Kleinste oplossing: kort de intro in tot 2 zinnen: "**Ontwerp je eigen tiny house. De lasersnijder snijdt het daarna uit karton.**"
  Laat de rest over aan de stappenbalk.

**3.2 De start begint met een rode melding** – ernst: **laag**
- Gemeten: bij het openen staat er meteen een rode melding "Vul je naam in…". Voor een leerling voelt dat als een fout.
- Kleinste oplossing: toon dit pas na de eerste wijziging, of in een neutrale kleur:
  "**Stap 1: vul je naam in, dan weet je docent van wie het huisje is.**"

**3.3 Begrippen** – ernst: **laag**
- Lastig voor 12 jaar: *binnenmaat*, *karton 3 mm* (waarom doet dat ertoe?), *apparaat*, *reservekopie*. Ook *Achterwand/Voorwand*
  zonder aanduiding van waar "voor" is (zie 1.4).
- Voorstellen: "Maten van je docent: binnenmaat 194 × 98 × 50 mm, karton 3 mm" → "**Je huisje wordt 19,4 × 9,8 cm en 5 cm hoog.**"
  "Reservekopie maken" → "**Kopie bewaren**". "Je werk wordt vanzelf bewaard op dit apparaat." → "**Je werk wordt vanzelf bewaard op deze laptop of iPad.**"

### 4. Feedback

**4.1 Meldingen staan buiten beeld als je de fout maakt** – ernst: **hoog**
- Gemeten op 1300 én 390 px: na het maken van een fout (ramen te dicht, kruisende muur) staat het meldingenblok **niet in beeld**.
  Op de bouwplaat zelf is niets gemarkeerd ([06_fout_1300](docs/review/06_fout_1300.png)).
- Didactisch is dit het belangrijkste punt: de leerling ziet niet dát er iets mis is, en zeker niet wáár. Zo leert hij niet van de fout.
- Kleinste oplossing: (a) omlijn de muren en ramen uit een melding rood op de bouwplaat; (b) zet in de hintbalk boven de bouwplaat:
  "**⚠ Er klopt iets niet: de rode rand laat zien waar.**"

**4.2 Meldingen zeggen wat er mis is, maar niet waarom** – ernst: **laag**
- "Twee gaten zitten te dicht op elkaar" → "**Twee gaten zitten te dicht op elkaar. Dan breekt het karton ertussen. Schuif ze verder uit elkaar.**"
- "B1 en B3 kruisen elkaar…" → "**B1 en B3 kruisen elkaar. Karton kan niet door karton heen. Laat één muur stoppen waar hij de andere raakt.**"

**4.3 Geen controle op wat een huis nodig heeft** – ernst: **middel**
- Probleem: een huisje zonder voordeur of zonder ramen geeft "Alles ziet er goed uit".
- Kleinste oplossing: twee eenvoudige controles (geen ingewikkelde kamerherkenning nodig):
  - geen deur in een buitenmuur → "**Je huisje heeft nog geen voordeur. Hoe kom je binnen?**"
  - geen raam → "**Er komt nog geen daglicht binnen. Zet een raam.**"

**4.4 Getallen worden stil aangepast** – ernst: **middel** (stond al in AUDIT-UX.md 3.5, nog open)
- Een raamhoogte van 200 wordt zonder uitleg 37. Zeg het: "**Dit raam kan hier maximaal 37 mm hoog zijn.**"

### 5. Les en docent

**5.1 Wat bedoelde de leerling? Kamers hebben geen naam** – ernst: **middel**
- Probleem: in het snijbestand ([08_snijbestand_docent](docs/review/08_snijbestand_docent.png)) zie je muren en gaten, maar niet
  welke ruimte de keuken of de slaapkamer is. Bij het nakijken moet je raden.
- Kleinste oplossing: laat leerlingen per kamer een naam op de vloer zetten (klik op de vloer met een gereedschap "Kamernaam").
  Die naam wordt in blauw op de vloer gegraveerd, wat ook leuk is op het echte huisje.
  Een kleiner alternatief: één tekstveld "**Wat is jouw idee?**" (max. 100 tekens) dat in de `<desc>` van het SVG en op de vloer komt.

**5.2 Past in een lessenserie, mits de docent de stappen benoemt** – ernst: **laag**
- Een mogelijke opbouw: les 1 uitslag van papier vouwen (koppelen aan de schuifregelaar), les 2 ontwerpen in de app, les 3 snijden en bouwen,
  les 4 terugkijken: klopt het 3D-beeld met het echte huisje? De app ondersteunt dit, want het werk wordt per device bewaard.
- Kleinste oplossing: een korte docentenhandleiding in de README (lesopzet + de link met maten).

**5.3 Waarschuwingen gaan niet mee in het bestand** – ernst: **laag** (stond al in AUDIT-UX.md 5.3)
- Je ziet bij het nakijken niet of de leerling met openstaande meldingen heeft gedownload. Voeg ze toe aan de `<desc>`, of vraag
  "**Er klopt nog iets niet. Toch downloaden?**"

---

## UX/UI

### 6. Onboarding

**6.1 Stappenbalk: goed als leidraad, maar zonder "nu"-stap** – ernst: **laag**
- Werkt: stappen vinken af en springen naar het juiste deel. Mist: welke stap is nú aan de beurt?
- Kleinste oplossing: maak de eerste stap die nog niet klaar is vet of onderstreept.

**6.2 Bij elk bezoek: "Ga verder met het huisje van …?"** – ernst: **hoog**
- Gemeten: de vraag komt bij **elk** herladen terug. Leerlingen werken nu op hun eigen device, dus dat is niet meer nodig. Bovendien
  is "Nee, begin nieuw" één klik, en er is maar **één stap** ongedaan maken (gemeten: na één keer terugzetten is de knop uit). Als een leerling
  daarna nog iets doet, is het hele huisje weg.
- Kleinste oplossing: haal de vraag weg (of toon hem alleen met `?gedeeld=1` in de link). Zet "Nieuw huisje beginnen" als kleine knop
  naast Alles wissen, met de bevestiging "**Echt een nieuw huisje? Je huidige huisje is dan weg.**"

### 7. Teksten

| Waar | Nu | Voorstel |
|---|---|---|
| Hint bij start | Klik op een deur, raam of binnenmuur om hem aan te passen. … | **Begin hier: kies Binnenmuur tekenen en sleep over de vloer.** |
| Intro | Ontwerp je eigen tiny house. Hieronder zie je het huisje opengeklapt: … (4 regels) | **Ontwerp je eigen tiny house. De lasersnijder snijdt het daarna uit karton.** |
| Melding bij start | Vul je naam in, dan weet de docent van wie de onderdelen zijn. (rood) | **Stap 1: vul je naam in.** (neutraal) |
| Maten | Maten van je docent: binnenmaat 194 × 98 × 50 mm, karton 3 mm. | **Je huisje wordt 19,4 × 9,8 cm en 5 cm hoog.** |
| Paneelveld | Afstand van links (mm) | **Afstand van links (mm) – kijk naar het pijltje op de muur** |
| Hint na deur | Deur gezet op Voorwand. Nog een? Kies opnieuw Deur zetten. | **Deur gezet! Sleep hem om hem te verschuiven.** |
| Melding gaten | Achterwand: twee gaten zitten te dicht op elkaar. Schuif ze verder uit elkaar. | **Achterwand: twee gaten te dicht bij elkaar. Dan breekt het karton. Schuif ze uit elkaar.** |
| Melding kruisen | B1 en B3 kruisen elkaar. Dat kun je niet in elkaar zetten: … | **B1 en B3 kruisen elkaar. Karton kan niet door karton. Laat één muur eerder stoppen.** |
| Alles goed | Alles ziet er goed uit. Je kunt het snijbestand downloaden. | **Alles klopt! Download je bestand voor de lasersnijder.** |
| Knop | Reservekopie maken / openen | **Kopie bewaren / Kopie openen** |
| Download klaar | Klaar! Je bestand staat bij je Downloads: tinyhouse_1B_Sam_194x98x50_karton3.svg. … | **Klaar! Je bestand staat in je map Downloads. Lever het in bij je docent.** (de lange naam schrikt af; de docent ziet hem toch) |

### 8. Bediening

**8.1 Je kunt niet zien wat je kunt slepen, en formaat aanpassen kan alleen met getallen** – ernst: **middel**
- Op touch is er geen hover of cursor, dus de leerling weet niet dat een deur te verslepen is. Breder of hoger maken kan alleen via
  getalvelden. Op een iPad komt dan het toetsenbord in beeld, en de waarde telt pas na "Gereed".
- Kleinste oplossing: in het Aanpassen-paneel knoppen **− / +** naast breedte en hoogte (stappen van 5 mm, 44 px groot), en
  de hint na het kiezen: "**Sleep om te verschuiven, gebruik − en + om groter of kleiner te maken.**"

**8.2 Maar één stap ongedaan maken** – ernst: **middel**
- Gemeten: na één keer terugzetten is "Ongedaan maken" uitgeschakeld. Een leerling die twee dingen fout doet, krijgt alleen het laatste terug.
- Kleinste oplossing: bewaar de laatste 10 stappen in plaats van 1 (een array in plaats van één variabele).

**8.3 Gereedschap Binnenmuur blijft aan** – ernst: **laag**
- Gemeten: na twee muren staat "Binnenmuur tekenen" nog aan, terwijl Deur/Raam na één keer teruggaan naar Kiezen. Dat is prima (je tekent
  vaak meerdere muren), maar zeg het in de hint: "**Muur getekend! Nog een? Sleep opnieuw. Klaar? Kies Kiezen en schuiven.**"

**8.4 Touch, 390 px, contrast** – ernst: **laag**
- Op 390 px werkt de hele flow met touch (gemeten: zelfde resultaat als met de muis), ook het Aanpassen-paneel onder de bouwplaat.
- De teksten op de bouwplaat zijn op 390 px klein (~5 px), dus daar is een telefoon geen goed apparaat voor. Op een iPad of Chromebook gaat het wel.
- De rode downloadknop heeft nog steeds een contrast van 4,2 : 1 (net onder AA). Met `#d42a20` is het opgelost.
- Scrollen met het muiswiel boven het 3D-beeld zoomt in plaats van de pagina te scrollen (gemeten). Dat is te verwachten, maar
  leerlingen raken soms "vast". Zet in de tekst eronder: "**Scrollen boven het huisje = zoomen. Wil je verder naar beneden? Scroll naast het huisje.**"

---

## Top 5 om eerst te doen
1. **Fouten op de bouwplaat aanwijzen** (4.1). Rode rand op de muur of het raam, plus een melding in de hintbalk. Dit is didactisch het belangrijkste:
   de leerling moet zelf kunnen vinden wat er mis is.
2. **"Ga verder met …?" weghalen en meer stappen terug** (6.2, 8.2). Op een eigen device is dit de grootste kans om werk kwijt te raken.
3. **Een startende hint en een voorbeeldhuisje** (2.1, 2.2). Dat geeft startsteun voor zwakkere leerlingen.
4. **Controle op voordeur en ramen, plus uitdagingen voor snelle leerlingen** (4.3, 2.3). Dat zijn kleine teksten met veel didactisch effect.
5. **Kamernamen of "Wat is jouw idee?"** (5.1). Daarmee zie je bij het nakijken wat de leerling bedoelde.
