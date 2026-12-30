"""Shared header, footer and page building blocks."""
import re
from html import escape

from gallery_captions import CAPTIONS

# Photos are stored in the project, in the same year/month folders WordPress used.
ASSETS = "assets/"
# The two PDFs have not been downloaded yet, so they still come from the old site.
DOCS = "https://mainiformwork.com/wp-content/uploads/"

PHONE_LINK = "tel:+911246944000"
PHONE = "+91 124 694 4000"
EMAIL = "info@mcepl.com"

PRODUCT_GROUPS = [
    ("Formwork", [
        ("infrastructure-formwork", "Infrastructure formwork"),
        ("aluminium-formwork", "Aluminium formwork"),
        ("table-form", "Table form"),
        ("column-formwork", "Column formwork"),
        ("decking-system", "Decking system"),
        ("metriforms", "Metriforms &amp; dropheads"),
    ]),
    ("Scaffolding", [
        ("cuplock-scaffolding", "Cuplock scaffolding"),
        ("quickwedge-scaffolding", "Quickwedge scaffolding"),
        ("ring-lock", "Ring lock system"),
        ("h-frames", "H frames &amp; APS unit"),
    ]),
    ("Supports &amp; accessories", [
        ("props-and-spans", "Adjustable props &amp; spans"),
        ("rebar-couplers", "Rebar couplers"),
        ("accessories", "Accessories"),
    ]),
]

MENU = [
    ("Home", "index"),
    ("About", [("about", "Ajay Maini Group"), ("certificates", "Quality &amp; accreditation")]),
    ("Products", "mega"),
    ("Services", [
        ("design", "Design"),
        ("site-supervision", "Site supervision"),
        ("technical-support", "Technical support"),
        ("boiler-maintenance", "Boiler maintenance"),
        ("refurbishment", "Panel refurbishment"),
    ]),
    ("Gallery", "gallery"),
    ("Insights", [("case-studies", "Case studies"), ("blog", "Blog")]),
    ("Careers", "careers"),
]


# ---------------------------------------------------------------- page shell
def _link(slug, label, current):
    mark = ' aria-current="page"' if slug == current else ""
    return f'<li><a href="{slug}.html"{mark}>{label}</a></li>'


def _nav(current):
    items = []
    for label, target in MENU:
        if target == "mega":
            slugs = [s for _, group in PRODUCT_GROUPS for s, _ in group]
            here = " is-here" if current in slugs + ["products"] else ""
            columns = "".join(
                f'<div><p class="mega__title">{title}</p><ul>'
                + "".join(_link(s, n, current) for s, n in group)
                + "</ul></div>"
                for title, group in PRODUCT_GROUPS)
            items.append(f'<li class="drop drop--mega{here}"><button type="button" aria-expanded="false">'
                         f'{label}</button><div class="drop__menu">{columns}'
                         f'<ul class="mega__all">{_link("products", "View all products", current)}</ul></div></li>')
        elif isinstance(target, list):
            here = " is-here" if current in [s for s, _ in target] else ""
            links = "".join(_link(s, n, current) for s, n in target)
            items.append(f'<li class="drop{here}"><button type="button" aria-expanded="false">'
                         f'{label}</button><ul class="drop__menu">{links}</ul></li>')
        else:
            items.append(_link(target, label, current))
    return "\n          ".join(items)


def _footer():
    def column(title, links):
        rows = "".join(f'<li><a href="{s}.html">{n}</a></li>' for s, n in links)
        return f'<div><h2>{title}</h2><ul>{rows}</ul></div>'

    company = [("about", "About us"), ("certificates", "Quality &amp; accreditation"),
               ("gallery", "Gallery"), ("case-studies", "Case studies"), ("blog", "Blog"),
               ("careers", "Careers")]
    services = dict(MENU)["Services"]
    products = [("products", "All products")] + PRODUCT_GROUPS[0][1] + PRODUCT_GROUPS[1][1][:3]
    return f'''<footer class="footer">
    <div class="wrap footer__grid">
      {column("Company", company)}
      {column("Products", products)}
      {column("Services", services)}
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="{PHONE_LINK}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="contact.html">Enkay Global, Udyog Vihar, Gurgaon</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer__bar">
      <p>© <span id="year">2026</span> Maini Construction Equipments Pvt. Ltd.</p>
      <ul>
        <li><a href="https://www.linkedin.com/company/maini-construction-equipments-p-ltd/">LinkedIn</a></li>
        <li><a href="https://www.facebook.com/Mainialuminiumformworksystem/">Facebook</a></li>
        <li><a href="https://www.instagram.com/ajaymainigroup_/">Instagram</a></li>
      </ul>
    </div>
  </footer>'''


def document(page):
    current = page["file"].removesuffix(".html")
    scripts = "".join(f'\n  <script src="js/{s}"></script>'
                      for s in ["main.js", "site.js"] + page.get("scripts", []))
    return f'''<!doctype html>
<!-- Generated by build.py. Edit the sources, not this file. -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{page["title"]}</title>
  <meta name="description" content="{escape(page["description"])}">
  <link rel="icon" href="{ASSETS}favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..800&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
  <link rel="stylesheet" href="css/pages.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <section class="topbar" aria-label="Contact details">
    <div class="wrap topbar__row">
      <p>Formwork &amp; scaffolding for more than 35 years</p>
      <ul>
        <li><a href="{PHONE_LINK}">{PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
  </section>

  <header class="header">
    <div class="wrap header__bar">
      <a class="logo" href="index.html">
        <img src="{ASSETS}2023/10/ajay-maini-logo-2.svg" alt="MAINI, your partner in progress" width="117" height="60">
      </a>

      <a class="header__call" href="{PHONE_LINK}" aria-label="Call {PHONE}">
        <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.600 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.3.2 2.500.6 3.600.1.3 0 .7-.2 1z"/></svg>
        Call
      </a>

      <button class="burger" type="button" aria-expanded="false" aria-controls="nav">
        <span class="sr">Menu</span><i></i><i></i><i></i>
      </button>

      <nav class="nav" id="nav" aria-label="Main">
        <ul class="nav__list">
          {_nav(current)}
        </ul>
        <a class="btn btn--primary nav__cta" href="contact.html">Get a quote <span aria-hidden="true">→</span></a>
      </nav>
    </div>
  </header>

  <main id="main">
{page["body"]}
  </main>

  {_footer()}
{scripts}
</body>
</html>
'''


# ---------------------------------------------------------------- blocks
def img(path, alt="", cls="", eager=False):
    attrs = f' class="{cls}"' if cls else ""
    loading = "" if eager else ' loading="lazy"'
    return f'<img src="{ASSETS}{path}" alt="{escape(alt)}"{attrs}{loading}>'


def hero(title, lead, crumb, photo=None, alt="", quote=None, fit="cover", focus=None):
    """Navy page banner. `quote` preselects a product on the enquiry form."""
    button = ""
    if quote is not None:
        button = (f'<div class="actions"><a class="btn btn--primary" href="contact.html?about={quote}">'
                  f'Get a quote</a><a class="btn btn--light" href="{PHONE_LINK}">Call {PHONE}</a></div>')
    # `focus` keeps the subject in frame when a tall photo is cropped.
    aim = f' style="--focus: {focus}"' if focus else ""
    picture = (f'<figure class="phero__media phero__media--{fit}"{aim}>{img(photo, alt, eager=True)}</figure>'
               if photo else "")
    solo = "" if photo else " phero__grid--solo"
    trail = '<a href="products.html">Products</a>' if crumb == "Products" and title != "Products" else crumb
    return f'''<section class="phero">
  <div class="wrap phero__grid{solo}">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>{trail}</span></nav>
      <h1>{title}</h1>
      <p class="phero__lead">{lead}</p>
      {button}
    </div>
    {picture}
  </div>
</section>'''


def section(inner, title="", eyebrow="", intro="", tint=False):
    head = ""
    if not title:
        # Card grids use h3, so give screen readers the h2 that sits above them.
        for marker, label in (('class="features"', "Key features"), ('class="parts"', "Components"),
                              ('class="steps', "Steps")):
            if marker in inner:
                head = f'<h2 class="sr">{label}</h2>'
                break
    if title:
        kicker = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
        text = f'<p class="lead">{intro}</p>' if intro else ""
        head = f'<div class="head">{kicker}<h2>{title}</h2>{text}</div>'
    cls = "section section--tint" if tint else "section"
    return f'<section class="{cls}"><div class="wrap">{head}{inner}</div></section>'


def facts(items):
    cells = "".join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for value, label in items)
    return f'<div class="wrap"><dl class="facts">{cells}</dl></div>'


def features(items):
    cards = "".join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in items)
    return f'<ul class="features">{cards}</ul>'


def ticks(items, columns=False):
    cls = "ticks ticks--cols" if columns else "ticks"
    return f'<ul class="{cls}">' + "".join(f'<li>{i}</li>' for i in items) + "</ul>"


def split(title, paragraphs, photo, alt, bullets=None, eyebrow="", tint=False, flip=False, fit="cover"):
    text = "".join(f"<p>{p}</p>" for p in paragraphs)
    extra = ticks(bullets) if bullets else ""
    kicker = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    figure = f'<figure class="media media--{fit}">{img(photo, alt)}</figure>'
    copy = f'<div>{kicker}<h2>{title}</h2>{text}{extra}</div>'
    order = copy + figure if flip else figure + copy
    cls = "section section--tint" if tint else "section"
    return f'<section class="{cls}"><div class="wrap split">{order}</div></section>'


def parts(items):
    """Component cards: (name, photo or None, description, [sizes])."""
    cards = []
    for name, photo, text, sizes in items:
        chips = ""
        if sizes:
            chips = '<ul class="chips" aria-label="Sizes">' + "".join(f"<li>{s}</li>" for s in sizes) + "</ul>"
        picture = f'<div class="part__photo">{img(photo, name)}</div>' if photo else ""
        cards.append(f'<li>{picture}'
                     f'<div class="part__body"><h3>{name}</h3><p>{text}</p>{chips}</div></li>')
    return f'<ul class="parts">{"".join(cards)}</ul>'


def table(caption, headers, rows, note=""):
    head = "".join(f"<th scope='col'>{h}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    small = f'<p class="note">{note}</p>' if note else ""
    return (f'<div class="table-wrap" tabindex="0" role="region" aria-label="{caption}"><table>'
            f'<caption>{caption}</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>{small}')


def _stem(path):
    return re.sub(r"-\d+x\d+(?=\.\w+$)", "", path)


# A photo shown on a product page gets the same description it has in the gallery.
_DESCRIBED = {_stem(path): text for path, text in CAPTIONS.items()}


def shots(items, captions=True, fit="cover"):
    """Photo grid with lightbox: (thumbnail, full image, caption)."""
    cells = []
    for thumb, full, text in items:
        label = f"<figcaption>{text}</figcaption>" if captions and text else ""
        text = _DESCRIBED.get(_stem(full), text)
        cells.append(f'<li><figure><a href="{ASSETS}{full}" data-lb data-caption="{escape(text)}">'
                     f'{img(thumb, text)}</a>{label}</figure></li>')
    return f'<ul class="shots shots--{fit}">{"".join(cells)}</ul>'


def logos(items):
    return '<ul class="logos">' + "".join(f"<li>{img(p, n)}</li>" for p, n in items) + "</ul>"


def related(slugs):
    """Cards linking to other products."""
    names = {s: n for _, group in PRODUCT_GROUPS for s, n in group}
    links = "".join(f'<li><a href="{s}.html">{names[s]}<span aria-hidden="true">→</span></a></li>' for s in slugs)
    return section(f'<ul class="related">{links}</ul>', "Related systems", tint=True)


def cta(title="Tell us what you’re building", text="Send us your drawings or call our corporate office.", about=""):
    query = f"?about={about}" if about else ""
    return f'''<section class="cta">
  <div class="wrap cta__row">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="actions">
      <a class="btn btn--dark" href="contact.html{query}">Send an enquiry</a>
      <a class="btn btn--outline" href="{PHONE_LINK}">Call {PHONE}</a>
    </div>
  </div>
</section>'''


def page(slug, title, description, *blocks, scripts=None):
    return {"file": f"{slug}.html", "title": f"{title} | MAINI Formwork", "description": description,
            "body": "\n".join(blocks), "scripts": scripts or []}
