"""Builds every page of the MAINI site.  Run:  python build.py

Header and footer live in templates.py, page content in pages_*.py and src/home.html.
Edit those, run this, and all the .html files in this folder are regenerated.
"""
import re
import struct
from functools import cache
from pathlib import Path

import pages_company
import pages_products
from templates import ASSETS, document

ROOT = Path(__file__).parent


@cache
def image_size(src):
    """(width, height) read from the file header, or None."""
    data = (ROOT / src).read_bytes()
    if data.startswith(b"\x89PNG"):
        return struct.unpack(">II", data[16:24])
    if data.startswith(b"GIF8"):
        return struct.unpack("<HH", data[6:10])
    if data.startswith(b"\xff\xd8"):
        at = 2
        while at + 9 < len(data) and data[at] == 0xFF:
            marker, length = data[at + 1], struct.unpack(">H", data[at + 2:at + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[at + 5:at + 9])
                return width, height
            at += 2 + length
    return None


def add_sizes(html):
    """Give every photo its width and height, so the page doesn't jump as images arrive."""
    def sized(match):
        tag, src = match.group(0), match.group(1)
        size = None if " width=" in tag else image_size(src)
        return tag[:-1] + f' width="{size[0]}" height="{size[1]}">' if size else tag
    return re.sub(r'<img src="(assets/[^"]+)"[^>]*>', sized, html)


def build():
    home = (ROOT / "src" / "home.html").read_text(encoding="utf-8").replace("{U}", ASSETS)
    home = home.replace("{ENQUIRY_FORM}", pages_company.ENQUIRY_FORM)
    pages = [{
        "file": "index.html",
        "title": "MAINI Formwork | Formwork and Scaffolding Manufacturer, India",
        "description": "MAINI designs, manufactures and supplies aluminium formwork, infrastructure "
                       "formwork and scaffolding systems. Over 40 years, from Gurgaon, India.",
        "body": home,
    }]
    pages += pages_products.PAGES + pages_company.PAGES

    for page in pages:
        (ROOT / page["file"]).write_text(add_sizes(document(page)), encoding="utf-8", newline="\n")
    print(f"Built {len(pages)} pages")


if __name__ == "__main__":
    build()
