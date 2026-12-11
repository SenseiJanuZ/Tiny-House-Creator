"""Testscript: opent de app in een headless browser, laadt een voorbeeldproject,
maakt screenshots en downloadt het snijbestand. Controleert ook dat er geen fouten in de
console staan, dat het snijbestand alleen rode snijlijnen bevat en dat de bestandsnaam
datum en tijd heeft, en dat het 3D-beeld werkt na het laden van een plattegrond.

Nodig: pip install playwright && playwright install chromium
Voer uit vanuit de map tinyhouse-bouwplaat:  python test/test_app.py
"""
import asyncio, pathlib, re, struct, zlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = (ROOT / "index.html").as_uri()

# Een oud project: naam, klas en labels bestaan niet meer in de app en moeten genegeerd worden.
VOORBEELD = """()=>{const s={naam:'Test Leerling',klas:'1B',L:194,W:98,H:50,T:3,labels:true,
inner:[{id:1,a:[120,0],b:[120,98]},{id:2,a:[120,60],b:[194,60]}],
open:[{id:3,wall:'front',type:'deur',u:20,w:20,h:38,vb:0},{id:4,wall:'back',type:'raam',u:30,w:40,h:15,vb:20},
{id:5,wall:'i:1',type:'deur',u:70,w:18,h:38,vb:0},{id:6,wall:'right',type:'raam',u:20,w:20,h:15,vb:20}],nid:7};
localStorage.setItem('tinyhouse-v1',JSON.stringify(s));}"""

def png(w, h):
    """Een witte PNG met een zwarte rand, als nep-plattegrond."""
    rij = lambda y: b"\0" + b"".join(b"\0\0\0" if y in (0, h - 1) or x in (0, w - 1) else b"\xff\xff\xff" for x in range(w))
    blok = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return (b"\x89PNG\r\n\x1a\n" + blok(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + blok(b"IDAT", zlib.compress(b"".join(rij(y) for y in range(h)))) + blok(b"IEND", b""))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
        pg = await b.new_page(viewport={"width": 1300, "height": 1100})
        fouten = []
        pg.on("pageerror", lambda e: fouten.append(str(e)))
        pg.on("console", lambda m: fouten.append("console: " + m.text) if m.type == "error" else None)
        await pg.goto(INDEX)
        await pg.evaluate(VOORBEELD)
        await pg.reload()
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=str(ROOT / "test" / "screenshot.png"), full_page=True)
        async with pg.expect_download() as d:
            await pg.click("#dl")
        dl = await d.value
        await dl.save_as(str(ROOT / "test" / "snijbestand.svg"))
        svg = (ROOT / "test" / "snijbestand.svg").read_text()
        if not re.fullmatch(r"tinyhouse_\d{4}-\d{2}-\d{2}_\d{4}\.svg", dl.suggested_filename):
            fouten.append("bestandsnaam: " + dl.suggested_filename)
        kleuren = set(re.findall(r'stroke="(#[0-9a-fA-F]{6})"', svg))
        if kleuren != {"#ff0000"} or "<text" in svg:
            fouten.append(f"snijbestand bevat meer dan rode snijlijnen: {kleuren}")
        if "Test Leerling" in svg or await pg.locator("#naam, #klas").count():
            fouten.append("naam of klas staat nog in de app of het bestand")
        # plattegrond laden en herladen: het 3D-beeld moet daarna nog werken
        await pg.set_input_files("#plBestand", {"name": "plattegrond.png", "mimeType": "image/png", "buffer": png(300, 150)})
        await pg.wait_for_timeout(800)
        await pg.reload()
        await pg.wait_for_timeout(2500)
        if not await pg.locator("#three canvas").count() or not await pg.locator("#plSv").count():
            fouten.append("na een plattegrond laden werkt het 3D-beeld niet meer")
        print("Fouten:", fouten or "geen")
        await b.close()

asyncio.run(main())
