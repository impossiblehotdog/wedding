"""Screenshots every page at desktop (1366px) and phone (390px) widths and reports console errors
or sideways overflow. Needs Playwright and a Chromium/Chrome browser.

Usage, from the repo root:   python3 tools/screenshot.py [output_folder] [chrome_path]
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "screenshots")
CHROME = sys.argv[2] if len(sys.argv) > 2 else None
PAGES = ["index", "venue", "details", "show", "faq", "rsvp"]

async def settle(pg):
    # load lazy images and trigger the scroll-in animations before the screenshot
    await pg.evaluate("document.querySelectorAll('img').forEach(i => i.loading = 'eager')")
    h = await pg.evaluate("document.body.scrollHeight")
    for y in range(0, h, 500):
        await pg.evaluate(f"window.scrollTo(0, {y})"); await pg.wait_for_timeout(100)
    await pg.evaluate("window.scrollTo(0, 0)"); await pg.wait_for_timeout(1000)

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(**({"executable_path": CHROME} if CHROME else {}))
        for name, w, h in [("desk", 1366, 900), ("mob", 390, 844)]:
            ctx = await b.new_context(viewport={"width": w, "height": h})
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            for f in PAGES:
                await pg.goto(f"file://{ROOT}/{f}.html", wait_until="load"); await settle(pg)
                # close the invitation pop-up on the home page so the page shows
                await pg.evaluate("var c = document.querySelector('.popup .close'); if (c) c.click()"); await pg.wait_for_timeout(500)
                await pg.screenshot(path=os.path.join(OUT, f"{f}-{name}.png"), full_page=True)
                over = await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                if over > 0: print(f"{name} {f}: content is {over}px wider than the screen")
            print(name, "errors:", errs or "none"); await ctx.close()
        await b.close()

asyncio.run(main())
