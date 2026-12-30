"""Builds every page of the MAINI site.  Run:  python build.py

Header and footer live in templates.py, page content in pages_*.py and src/home.html.
Edit those, run this, and all the .html files in this folder are regenerated.
"""
from pathlib import Path

import pages_company
import pages_products
from templates import ASSETS, document

ROOT = Path(__file__).parent


def build():
    home = (ROOT / "src" / "home.html").read_text(encoding="utf-8").replace("{U}", ASSETS)
    pages = [{
        "file": "index.html",
        "title": "MAINI Formwork | Formwork and Scaffolding Manufacturer, India",
        "description": "MAINI designs, manufactures and supplies aluminium formwork, infrastructure "
                       "formwork and scaffolding systems. Over 35 years, from Gurgaon, India.",
        "body": home,
        "scripts": ["rig.js"],
    }]
    pages += pages_products.PAGES + pages_company.PAGES

    for page in pages:
        (ROOT / page["file"]).write_text(document(page), encoding="utf-8", newline="\n")
    print(f"Built {len(pages)} pages")


if __name__ == "__main__":
    build()
