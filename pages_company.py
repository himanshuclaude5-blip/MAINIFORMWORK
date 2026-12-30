"""Company, service, gallery, insight and contact pages."""
import re
from html import escape
from pathlib import Path

from gallery_captions import CAPTIONS
from templates import (ASSETS, DOCS, EMAIL, PHONE, PHONE_LINK, PRODUCT_GROUPS, cta, facts, features, hero, page,
                       section, shots, split, ticks)

PAGES = []
_ROOT = Path(__file__).parent / ASSETS

# ---------------------------------------------------------------- about
PAGES.append(page(
    "about", "About Ajay Maini Group",
    "For over 35 years, MAINI Scaffold Systems and MAINI Construction Equipments have supplied formwork and scaffolding.",
    hero("Ajay Maini Group",
         "For more than 35 years, MAINI Scaffold Systems and Maini Construction Equipments Pvt. Ltd. have been "
         "names to know in scaffolding and formwork.", "About", "2023/10/1.jpg",
         "MAINI factories, office and design team"),
    facts([("35+", "Years in scaffolding and formwork"), ("2008", "Aluminium formwork launched"),
           ("100+", "Active aluminium formwork sites"), ("R&amp;D", "In-house research and development team")]),
    section('<ol class="steps">'
            '<li><h3>Infrastructure roots</h3><p>Multiple projects in specialised, tailor-made steel formwork for '
            'infrastructure.</p></li>'
            '<li><h3>2008: aluminium formwork</h3><p>The MAINI Aluminium Formwork System (MAFS) is launched and '
            'goes on to serve leading builders, developers and contractors.</p></li>'
            '<li><h3>2013: one-stop shop</h3><p>Aluminium decking, wall formwork, table formwork and adjustable '
            'column systems join the range.</p></li></ol>', "How we grew", "Our story"),
    split("A full-service formwork provider",
          ["We also specialise in steel access scaffolding, steel formwork and centring, steel wall forms and "
           "hardware, scaffolding for industrial and boiler maintenance, and special shuttering for silos and "
           "chimneys."],
          "2023/07/website-collage-1.jpg", "Collage of MAINI projects", tint=True, fit="contain",
          bullets=["Well-equipped production infrastructure", "Manufacturing to international standards",
                   "Strict quality requirements", "Research and development for ongoing innovation",
                   "Customer-focused, end-to-end solutions", "On-time delivery and proven dependability"]),
    section(features([
        ("Qualified supervision", "Supervisors check that formwork is assembled as designed and loaded safely "
                                  "during erection and concreting."),
        ("Inspection first", "Every installation is checked against approved drawings."),
        ("Trained people", "Workers are instructed in safe practice, supervised, and involved in health and "
                           "safety decisions."),
    ]), "Safety on site", "How we work"),
    section('<div class="actions"><a class="btn btn--dark" href="certificates.html">Quality &amp; accreditation</a>'
            '<a class="btn btn--ghost" href="gallery.html">See the gallery</a></div>', "Explore more", tint=True),
    cta(),
))

# ---------------------------------------------------------------- certificates
_PDF = "2023/07/Maini-Scaffold-Systems_-01-100-2337328_Main_EN.pdf"
PAGES.append(page(
    "certificates", "Quality Assurance and Accreditation",
    "Certifications and industry awards of the Ajay Maini Group.",
    hero("Quality &amp; accreditation",
         "Certified management systems and welding processes, and industry recognition for our aluminium formwork.",
         "About"),
    section('<ul class="pills pills--dark"><li>ISO 9001:2015</li><li>ISO 14001:2004</li><li>OHSAS 18001:2007</li></ul>'
            f'<p><a class="textlink" href="{DOCS}{_PDF}">Download certificate (PDF)</a></p>',
            "Management system certifications", "Standards"),
    section(shots([
        ("2023/07/certificate1.jpg", "2023/07/certificate1.jpg",
         "TÜV Rheinland: factory production control, EN 1090-1. Issued 12 July 2023"),
        ("2023/07/certificate2.jpg", "2023/07/certificate2.jpg",
         "TÜV Rheinland: welding certificate, EN 1090-2. Valid 12 July 2023 to 11 July 2024"),
        ("2023/07/certificate3.jpg", "2023/07/certificate3.jpg",
         "TÜV Rheinland: welding quality, EN ISO 3834-2. Valid 12 July 2023 to 11 July 2026"),
    ], fit="contain"), "Manufacturing and welding certificates", "TÜV Rheinland", tint=True),
    section(shots([
        ("2022/12/awrds-245x300.jpg", "2022/12/awrds.jpg",
         "“Sarvottam Aluminium Formwork Manufacturer”, Indian Construction Industry Awards 2014, Builders’ "
         "Association of India, Dubai"),
        ("2023/07/awrds-245x300.jpg", "2023/07/awrds.jpg",
         "Architect’s WOW Award 2023: Best Indian Aluminium Formwork Manufacturer"),
    ], fit="contain"), "Awards", "Recognition"),
    cta(),
))

# ---------------------------------------------------------------- services
PAGES.append(page(
    "design", "Design Service",
    "Formwork and scaffolding planning with MAINI's in-house 3D software.",
    hero("Design", "Fast, professional planning of formwork and scaffolding with MAINI software, our in-house "
         "3D platform.", "Services", "2023/09/4.jpg", "Completed boiler access scaffold", quote="Design service"),
    section(features([
        ("From basements to industry", "Walls, slabs, platforms and scaffolding, for simple and complicated "
                                       "buildings."),
        ("Precise item lists", "You pay only for the material you actually need, scheduled to stay in full use."),
        ("Problems found early", "Complicated areas are recognised and solved at planning stage."),
        ("Leaner logistics", "The site receives what it needs, and each part goes straight to its position."),
        ("Always current", "Our sales and design engineers use the same software, kept up to date with products "
                           "and guidelines."),
    ])),
    cta("Send us your drawings", "Our design engineers will plan the system for your structure.", "Design service"),
))

PAGES.append(page(
    "site-supervision", "Supervision While Execution",
    "Experienced technical supervision for formwork on your site.",
    hero("Site supervision", "A dedicated team of experienced technical supervisors supports your site, so you get "
         "a complete formwork partner and not just a supplier.", "Services", "2023/10/scaffolding2.jpg",
         "Crew working on a scaffolded building", quote="Site supervision", focus="center 70%"),
    section('<ol class="steps steps--five">'
            '<li><h3>Inspect</h3><p>Check site conditions.</p></li>'
            '<li><h3>Check materials</h3><p>Confirm what has arrived is right and complete.</p></li>'
            '<li><h3>Orient</h3><p>Brief and orient your workers.</p></li>'
            '<li><h3>Supervise</h3><p>Execution under MAINI’s supervision.</p></li>'
            '<li><h3>Hit the cycle</h3><p>Make sure the desired cycle time is achieved.</p></li></ol>',
            "What our supervisors do"),
    cta(about="Site supervision"),
))

PAGES.append(page(
    "technical-support", "Technical Support",
    "Work-cycle scheduling and on-site training for MAINI aluminium formwork.",
    hero("Technical support", "Aluminium formwork brings a production-line approach to construction. We help you "
         "set up the rhythm that makes it pay.", "Services", "2023/04/maini-img-12.jpg",
         "Aluminium formwork panels", quote="Technical support"),
    split("Scheduling the work cycle",
          ["We design a daily cycle coordinated with rebar fixing, mechanical services and material supply, so "
           "every trade works to the same schedule.",
           "The right speed depends on your budget and programme. Various cycles are possible, and a 6-day cycle "
           "is the most preferred."],
          "2023/04/abt.jpg", "MAINI formwork"),
    split("Training on site",
          ["Experienced MAFS supervisors train your supervisors and labour to handle the equipment properly, help "
           "you get started and establish the cycle.",
           "Better coordination keeps the equipment moving at the best speed, with strong results in efficiency "
           "and output."],
          "2023/04/maini-img-36.jpg", "MAINI formwork on display", tint=True, flip=True),
    cta(about="Technical support"),
))

# ---------------------------------------------------------------- gallery
_W = "WhatsApp-Image-2023-08-29-at-"
_ALUMINIUM = """0025:10.10.03-AM-1 0026:10.10.02-AM 0027:10.10.02-AM-2 0028:10.10.02-AM-1 0000:10.10.39-AM
0001:10.10.39-AM-2 0002:10.10.39-AM-1 0003:10.10.38-AM 0004:10.10.38-AM-1 0005:10.10.37-AM 0006:10.10.37-AM-2
0007:10.10.37-AM-1 0008:10.10.36-AM 0009:10.10.36-AM-1 0010:10.10.35-AM 0011:10.10.35-AM-1 0012:10.10.34-AM
0013:10.10.34-AM-1 0014:10.10.07-AM 0015:10.10.06-AM 0016:10.10.06-AM-2 0017:10.10.06-AM-1 0018:10.10.05-AM
0019:10.10.05-AM-1 0020:10.10.04-AM 0021:10.10.04-AM-2 0022:10.10.04-AM-1 0023:10.10.03-AM 0024:10.10.03-AM-2
0037:10.09.52-AM-1 0038:10.09.51-AM 0039:10.09.51-AM-2 0040:10.09.51-AM-1 0041:10.09.50-AM 0042:10.09.50-AM-1
0043:10.09.49-AM 0044:10.09.49-AM-2 0045:10.09.49-AM-1 0046:10.09.48-AM 0047:10.09.48-AM-1 0048:10.09.47-AM
0049:10.09.47-AM-1 0050:10.09.46-AM 0051:10.09.45-AM 0029:10.10.01-AM 0030:10.10.40-AM 0031:10.10.40-AM-1
0032:10.10.01-AM-1 0033:10.10.00-AM 0034:10.09.53-AM 0035:10.09.52-AM 0036:10.09.52-AM-2"""

_W22 = "2023/09/WhatsApp-Image-2022-11-15-at-16.29."
_INFRA = ["19-1", "19", "20-1", "20-2", "20-3", "20-4", "20-5", "20-6", "20-7", "20", "23-1", "23-2", "23-3",
          "23-4", "23-5", "23-6", "23-7", "23-8", "23-9", "23-10", "23-11", "23-12", "23-13", "23-14", "23-15",
          "23-16", "23"]
_BOILER = ["2023/07/WhatsApp-Image-2023-07-17-at-4.04.54-PM-1-300x300.jpeg",
           "2023/07/WhatsApp-Image-2023-07-17-at-4.04.54-PM-300x300.jpeg",
           "2023/09/4-300x300.png"]
_SCAFFOLD = [f"2023/09/{n}-1.jpg" for n in (6, 5, 4, 2, 3, 1)]

_S = "WhatsApp-Image-2021-04-17-at-11.26."
_GENERAL = [f"2023/04/{n}" for n in (
    "1-6-550x550.jpg 8-550x550.jpg maini-img-4-550x550.jpg maini-img-5-550x550.jpg maini-img-6-550x550.jpg "
    "6-1-550x550.jpg 3-3-550x550.jpg 4-2-550x550.jpg 2-4-550x550.jpg maini-img-11-550x550.jpg "
    "maini-img-12-550x550.jpg maini-img-16-550x550.jpg maini-img-36-550x550.jpg 1-3-550x550.jpg abt-550x550.jpg "
    "13-550x550.jpg 7-1-3-550x550.jpg 1-5-550x550.jpg 2-3-550x550.jpg 3-2-550x550.jpg 4-1-550x550.jpg "
    "q-550x550.jpg s-550x550.jpg IMG-20190206-WA0013-550x550.jpg IMG-20181118-WA0015-550x550.jpg "
    "IMG-20190119-WA0046-550x550.jpg IMG-20181023-WA0041-550x550.jpg IMG-20160629-WA0015-550x550.jpg "
    "Greenage-550x550.gif "
    "y-550x550.jpg s-1-1-550x550.jpg").split()]
_GENERAL += [f"2023/07/gallery{n}.jpg" for n in ("5", "2", "3", "4.1")]
_GENERAL += [f"2023/04/{_S}{n}.jpeg" for n in (
    "22-AM-2-491x550", "22-AM-1-2-491x550", "22-AM-1-1-491x550", "23-AM-2-550x550", "24-AM-1-491x550",
    "25-AM-1-2-550x450", "25-AM-550x450", "25-AM-1-1-550x450")]


def _full(path):
    """WordPress thumbnail name -> original upload."""
    full = re.sub(r"-\d+x\d+(?=\.\w+$)", "", path)
    # Heavy PNG originals were saved as JPG.
    return full if (_ROOT / full).exists() else re.sub(r"\.png$", ".jpg", full)


def _tile(path):
    """The small copy of a gallery photo, where one was made."""
    small = "thumbs/" + re.sub(r"\.\w+$", ".jpg", path)
    return small if (_ROOT / small).exists() else path


_GROUPS = [
    ("aluminium", "Aluminium formwork",
     [f"2023/09/{i}_{_W}{t}-resized.jpg" for i, t in (x.split(":") for x in _ALUMINIUM.split())]),
    ("infrastructure", "Infrastructure", [f"{_W22}{n}-300x300.jpeg" for n in _INFRA]),
    ("scaffolding", "Scaffolding", _SCAFFOLD),
    ("boiler", "Boiler", _BOILER),
    ("more", "Factory and more", _GENERAL),
]


def _gallery():
    buttons = '<button type="button" data-filter="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" data-filter="{key}" aria-pressed="false">{label}</button>'
        for key, label, _ in _GROUPS)
    cells = []
    for key, label, items in _GROUPS:
        for n, photo in enumerate(items, 1):
            text = escape(CAPTIONS.get(photo, f"{label} photo {n}"))
            cells.append(f'<li data-group="{key}"><a href="{ASSETS}{_full(photo)}" data-thumb="{ASSETS}{_tile(photo)}" data-lb '
                         f'data-caption="{text}"><img src="{ASSETS}{_tile(photo)}" alt="{text}" loading="lazy"></a></li>')
    cells = "".join(cells)
    return (f'<div class="filters" role="group" aria-label="Filter photos">{buttons}</div>'
            f'<p class="sr" role="status" data-filter-status></p><ul class="masonry">{cells}</ul>')


PAGES.append(page(
    "gallery", "Gallery", "Photos of MAINI formwork and scaffolding in the factory and on site.",
    hero("Gallery", "Our systems in the factory, in the yard and on site.", "Gallery"),
    section(_gallery()),
    cta(),
))

# ---------------------------------------------------------------- case studies
PAGES.append(page(
    "case-studies", "Case Studies", "Selected MAINI infrastructure formwork projects.",
    hero("Case studies", "Selected infrastructure work.", "Insights"),
    split("Mumbai–Ahmedabad High Speed Rail",
          ["For India’s first bullet train project we supplied pier and pier cap formwork for a 14.2 m single pour, "
           "with cuplock scaffolding giving multi-level access for tying rebar."],
          "2023/10/infrastructure-formwork.jpg", "Climbing formwork on a bridge pier", eyebrow="Rail", fit="top"),
    split("Delhi Metro precast I-girders",
          ["Formwork for precast I-girders, fabricated at our factory with supporting frames for de-shuttering."],
          "2023/09/0006_Layer-9.jpg", "I-girder formwork in the factory", eyebrow="Metro", tint=True, flip=True),
    section(f'<div class="actions"><a class="btn btn--dark" href="{DOCS}2023/09/Project-Details-MCEPL.pdf">'
            'Download project details (PDF)</a><a class="btn btn--ghost" href="infrastructure-formwork.html">'
            'Infrastructure formwork</a></div>', "More projects"),
    cta(),
))

# ---------------------------------------------------------------- blog
_SITE = "https://mainiformwork.com/"
_POSTS = [
    ("Nov 2023", "Benefits of the Maini Aluminium Formwork System", "2023/11/product2.jpg", "10548",
     "What MAFS offers builders, from speed to finish."),
    ("Nov 2023", "Six things that make us a leading name", "2023/11/3.jpg",
     "6-things-which-make-us-a-leading-name-in-scaffolding-formworks-solutions",
     "The strengths behind our formwork and scaffolding work."),
    ("Nov 2023", "Importance of construction safety management", "2023/11/Untitled-2.jpg", "10563",
     "Why health and safety planning comes before site work."),
    ("Nov 2023", "Our complete range of products", "2023/11/Untitled-1.jpg",
     "our-complete-range-of-products-enabling-construction-of-the-most-innovative-buildings-2",
     "An overview of the systems we offer."),
    ("Dec 2022", "Aluminium versus conventional formwork",
     "2022/12/why-is-aluminium-formwork-better-than-conventional-formworks-1024x247-1.jpg",
     "why-is-aluminium-formwork-better-than-conventional-formworks", "Where aluminium systems pull ahead."),
    ("Dec 2022", "Formwork and scaffolding: the difference",
     "2022/12/What-is-the-difference-between-Formwork-and-Scaffolding-1-1024x247-1.jpg",
     "what-is-the-difference-between-formwork-and-scaffolding-5-points-you-must-note-to-understand-the-basics",
     "Five points to understand the basics."),
    ("Dec 2022", "Why a complete scaffolding system matters",
     "2022/12/Importance-of-comprehensive-Scaffolding-System-in-construction-1024x247-1.jpg",
     "importance-of-comprehensive-scaffolding-system-in-construction-industry",
     "The role scaffolding plays from the early build."),
    ("Dec 2022", "Trends in the scaffolding market",
     "2022/12/Key-Trends-and-Opportunities-in-the-Scaffolding-Market-1024x247-1.jpg",
     "key-trends-and-opportunities-in-the-scaffolding-market", "Where the market is heading."),
    ("Dec 2022", "How technology is changing construction",
     "2022/12/How-Technology-is-Revolutionizing-the-Construction-Industry-1024x247-1.jpg",
     "how-technology-is-revolutionizing-the-construction-industry", "Keeping pace with demand for new buildings."),
    ("Dec 2022", "Cloud software in construction",
     "2022/12/Cloud-based-Software-Transforming-the-Construction-Industry-1024x247-1.jpg",
     "cloud-based-software-transforming-the-construction-industry", "How cloud tools are changing building work."),
    ("Dec 2022", "Why R&amp;D matters for smarter buildings",
     "2022/12/Why-is-research-and-development-essential-for-constructing-smart-1-1024x247-1.jpg",
     "why-is-research-and-development-essential-for-constructing-smarter-buildings",
     "Research as the route to better construction."),
]
PAGES.append(page(
    "blog", "Blog", "Articles on formwork, scaffolding and construction from MAINI.",
    hero("Blog", "Articles on formwork, scaffolding and construction.", "Insights"),
    section('<ul class="posts">' + "".join(
        f'<li><a href="{_SITE}{slug}/"><img src="{ASSETS}{photo}" alt="" loading="lazy">'
        f'<div><time>{date}</time><h2>{title}</h2><p>{summary}</p><span>Read article →</span></div></a></li>'
        for date, title, photo, slug, summary in _POSTS) + "</ul>"),
    cta(),
))

# ---------------------------------------------------------------- careers
PAGES.append(page(
    "careers", "Careers", "Send your CV to join the Ajay Maini Group.",
    hero("Careers", "To join the Ajay Maini Group, send us your CV. If an open position matches it, we will be in "
         "touch.", "Careers"),
    section(f'''<div class="formwrap">
  <form class="form" action="send.php" method="post" enctype="multipart/form-data" data-mail="{EMAIL}">
    <input type="hidden" name="form" value="career">
    <div class="form__trap" aria-hidden="true"><label>Leave this empty<input name="url_confirm" tabindex="-1" autocomplete="off"></label></div>
    <p class="form__note form__wide">Fields marked <b class="req">*</b> are required.</p>
    <label><span>Full name <b class="req" aria-hidden="true">*</b></span><input name="Name" required autocomplete="name"></label>
    <label><span>Phone <b class="req" aria-hidden="true">*</b></span><input name="Phone" type="tel" required autocomplete="tel"></label>
    <label><span>Email <b class="req" aria-hidden="true">*</b></span><input name="Email" type="email" required autocomplete="email"></label>
    <label>Position of interest<input name="Position" placeholder="For example, civil engineer"></label>
    <label>Years of experience<input name="Experience" inputmode="numeric"></label>
    <label><span>CV, PDF or Word, up to 5 MB <b class="req" aria-hidden="true">*</b></span><input name="CV" type="file" required accept=".pdf,.doc,.docx"></label>
    <label class="form__wide">Key skills<textarea name="Skills" rows="4"></textarea></label>
    <button class="btn btn--primary" type="submit">Send application</button>
    <p class="form__status form__wide" role="status"></p>
  </form>
  <aside class="aside"><h2>Prefer email?</h2><p>You can also send your CV directly to
  <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></aside>
</div>''', "Apply"),
))

# ---------------------------------------------------------------- contact
_ABOUT = [name.replace("&amp;", "and") for _, group in PRODUCT_GROUPS for _, name in group] + [
    "Boiler maintenance", "Panel refurbishment", "Design service", "Site supervision", "Technical support"]
_MAP_HQ = ("https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3505.9464605158323!2d77.0816823!3d28.5112585"
           "!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x390d19719f6d1b35%3A0xff6157c656ccb25f!2sENKAY"
           "%20GLOBAL!5e0!3m2!1sen!2sin!4v1674480011814!5m2!1sen!2sin")
PAGES.append(page(
    "contact", "Contact Us", "Contact MAINI in Gurgaon: phone, email, address and enquiry form.",
    hero("Contact us", "Tell us what you’re building and we’ll help you choose the right system.", "Contact"),
    section(f'''<div class="formwrap">
  <form class="form" action="send.php" method="post" data-mail="{EMAIL}">
    <input type="hidden" name="form" value="enquiry">
    <div class="form__trap" aria-hidden="true"><label>Leave this empty<input name="url_confirm" tabindex="-1" autocomplete="off"></label></div>
    <p class="form__note form__wide">Fields marked <b class="req">*</b> are required.</p>
    <label><span>Full name <b class="req" aria-hidden="true">*</b></span><input name="Name" required autocomplete="name"></label>
    <label>Company<input name="Company" autocomplete="organization"></label>
    <label><span>Phone <b class="req" aria-hidden="true">*</b></span><input name="Phone" type="tel" required autocomplete="tel"></label>
    <label><span>Email <b class="req" aria-hidden="true">*</b></span><input name="Email" type="email" required autocomplete="email"></label>
    <label class="form__wide">I’m interested in<select name="Interest"><option value="">General enquiry</option>
      {"".join(f"<option>{n}</option>" for n in _ABOUT)}</select></label>
    <label class="form__wide"><span>Project details <b class="req" aria-hidden="true">*</b></span><textarea name="Message" rows="5" required></textarea></label>
    <button class="btn btn--primary" type="submit">Send enquiry</button>
    <p class="form__status form__wide" role="status"></p>
  </form>
  <aside class="aside">
    <h2>Corporate office</h2>
    <p>Maini Construction Equipments Pvt. Ltd.<br>Enkay Global, 6th Floor, Plot No. 150,<br>Phase-I, Sector-20, Udyog
    Vihar,<br>Gurgaon, Haryana 122016</p>
    <p><a href="{PHONE_LINK}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><a class="textlink" href="https://www.google.com/maps/search/?api=1&amp;query=Mohan+Cooperative+Industrial+Estate+Mathura+Road+New+Delhi">Mathura Road, New Delhi location on the map</a></p>
  </aside>
</div>''', "Send an enquiry"),
    f'<iframe class="map" src="{_MAP_HQ}" title="Map of the corporate office" loading="lazy" '
    'referrerpolicy="no-referrer-when-downgrade"></iframe>',
))
