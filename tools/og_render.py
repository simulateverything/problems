#!/usr/bin/env python3
"""Render tools/og-card.html to static/og.png (1200x630), the image shown when a link is shared.

  pip install playwright && playwright install chromium
  python3 tools/og_render.py
"""
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        await pg.goto((ROOT / "tools" / "og-card.html").as_uri(), wait_until="networkidle")
        await pg.evaluate("document.fonts.ready")
        await pg.screenshot(path=str(ROOT / "static" / "og.png"), type="png")
        await b.close()
    print("wrote static/og.png")


asyncio.run(main())
