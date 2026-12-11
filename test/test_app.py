"""Testscript: opent de app in een headless browser, laadt een voorbeeldproject,
maakt screenshots en downloadt het snijbestand.

Nodig: pip install playwright && playwright install chromium
Voer uit vanuit de map tinyhouse-bouwplaat:  python test/test_app.py
"""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = (ROOT / "index.html").as_uri()

VOORBEELD = """()=>{const s={naam:'Test Leerling',klas:'1B',L:200,W:100,H:50,T:3,labels:true,
inner:[{id:1,a:[120,0],b:[120,100]},{id:2,a:[120,60],b:[200,60]}],
open:[{id:3,wall:'front',type:'deur',u:20,w:20,h:38,vb:0},{id:4,wall:'back',type:'raam',u:30,w:40,h:15,vb:20},
{id:5,wall:'i:1',type:'deur',u:70,w:18,h:38,vb:0},{id:6,wall:'right',type:'raam',u:20,w:20,h:15,vb:20}],nid:7};
localStorage.setItem('tinyhouse-v1',JSON.stringify(s));}"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader"])
        pg = await b.new_page(viewport={"width": 1300, "height": 1100})
        fouten = []
        pg.on("pageerror", lambda e: fouten.append(str(e)))
        await pg.goto(INDEX)
        await pg.evaluate(VOORBEELD)
        await pg.reload()
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=str(ROOT / "test" / "screenshot.png"), full_page=True)
        async with pg.expect_download() as d:
            await pg.click("#dl")
        await (await d.value).save_as(str(ROOT / "test" / "snijbestand.svg"))
        print("Fouten:", fouten or "geen")
        await b.close()

asyncio.run(main())
