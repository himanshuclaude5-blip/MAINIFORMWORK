"""Product and solution pages. All facts come from the current mainiformwork.com."""
import re

from templates import (ASSETS, DOCS, PRODUCT_GROUPS, cta, facts, features, hero, logos, page, parts, related, section, shots,
                       split, table, ticks)

PAGES = []


# ---------------------------------------------------------------- aluminium formwork
PAGES.append(page(
    "aluminium-formwork", "Aluminium Formwork System",
    "MAINI Aluminium Formwork System (MAFS): walls, slabs, columns, beams and stairs cast in one operation.",
    hero("Maini Aluminium Formwork System",
         "A project-specific system for cast-in-place concrete structures: walls, floor slabs, columns, beams, "
         "stairs, window hoods and balconies cast in a single operation, to the architect’s design.",
         "Products", "2023/04/maini-img-4.jpg", "Aluminium formwork mock-up assembled in the factory",
         quote="Aluminium formwork"),
    facts([("4–5 days", "Typical cycle for one floor"), ("23–25 kg/m²", "Average weight, so no crane is needed"),
           ("30 kg", "Largest panel, handled by one worker"), ("100+", "Active sites under our supervision")]),
    section(features([
        ("Fast", "An average floor cycle of 4–5 days, or one single-storey house a day."),
        ("Accurate", "Consistent shapes floor after floor, so doors, windows and services fit as planned."),
        ("Smooth finish", "The off-form concrete surface needs no costly plastering."),
        ("Strong", "Produces a monolithic, very strong structure and withstands high concrete pressure."),
        ("Easy to erect", "Assembled by unskilled labour without hoisting cranes."),
        ("Reusable", "Panels can be used several hundred times, and are fully recyclable afterwards."),
    ]), "Why builders choose MAFS", "Benefits"),
    split("One system to run the whole shell",
          ["Introduced in late 2008, MAFS organises and controls the work of construction, including steel "
           "reinforcement, concrete placement and mechanical and electrical conduits.",
           "Door and window openings are built into the formwork, and electrical and plumbing fittings can be "
           "prefabricated with confidence that they will fit."],
          "2023/04/maini-img-5.jpg", "Aluminium wall and deck panels standing in the factory", tint=True),
    section(ticks([
        "High-rise residential and affordable housing", "Low-rise, multi-block clusters such as PMAY projects",
        "Landed housing and villa developments", "Townships", "Single, double and multi-storey housing",
        "High-rise offices", "High-rise hotels", "Mixed-use buildings",
    ], columns=True), "Where it works", "Applications"),
    section(shots([(f"2023/09/{n}-300x300.jpg", f"2023/09/{n}.jpg", "Aluminium formwork on site") for n in (
        "0014_WhatsApp-Image-2023-08-29-at-10.10.07-AM-resized",
        "0017_WhatsApp-Image-2023-08-29-at-10.10.06-AM-1-resized",
        "0018_WhatsApp-Image-2023-08-29-at-10.10.05-AM-resized",
        "0019_WhatsApp-Image-2023-08-29-at-10.10.05-AM-1-resized")], captions=False),
        "On site", "Gallery", tint=True),
    section('<p class="lead">Old aluminium panels can be redesigned, cleaned and re-lacquered for your next '
            'project.</p><div class="actions"><a class="btn btn--dark" href="refurbishment.html">'
            'See the refurbishment process</a></div>', "Already own formwork?"),
    related(["table-form", "decking-system", "column-formwork"]),
    cta(about="Aluminium formwork"),
))

# ---------------------------------------------------------------- infrastructure formwork
_MOCKUPS = [
    ("0000_Layer-15", "Trapezoid pier formwork mock-up for client inspection at our factory"),
    ("0001_Layer-14", "Pier formwork with integrated support framework"),
    ("0004_Layer-11", "Factory mock-up ready for client inspection"),
    ("0005_Layer-10", "Pie girder formwork erected on site for casting"),
    ("0006_Layer-9", "Formwork for precast I-girder, Delhi Metro"),
    ("0007_Layer-8", "Final fabrication of precast I-girder formwork"),
    ("0009_Layer-4", "Supporting frames to de-shutter I-girder formwork"),
    ("0010_Layer-3", "Anti-crash barrier and round pier formwork"),
]
CLIENTS_INFRA = [(f"2023/10/{f}.png", n) for f, n in [
    ("0005_LT", "L&T Construction"), ("0013_afcon", "Afcons"), ("0008_hcc", "HCC"), ("0006_J-Kumar", "J Kumar"),
    ("0007_HG-Infra", "HG Infra"), ("0010_Gr-infra", "GR Infra"), ("0011_Dilip-Buildcon", "Dilip Buildcon"),
    ("0001_TPL", "TPL"), ("0000_URC", "URC"), ("0012_ASBL", "ASBL"), ("0002_skyline", "Skyline"),
    ("0003_RCCL", "RCCL"), ("0004_PGI", "PGI")]]

PAGES.append(page(
    "infrastructure-formwork", "Infrastructure Formwork",
    "Heavy and special formwork for bridges, tunnels, dams and metro work. 300 tons a month capacity.",
    hero("Infrastructure formwork",
         "Heavy and special formwork for infrastructure, construction and industrial maintenance, designed and "
         "fabricated to each project.", "Products", "2023/09/0006_Layer-9.jpg",
         "Large steel girder formwork in the factory", quote="Infrastructure formwork"),
    facts([("300 t", "Manufacturing capacity per month"), ("14.2 m", "Single-pour pier and pier cap height supplied"),
           ("MAHSR", "Supplier to India’s first bullet train project")]),
    section(features([
        ("Heavy formwork", "Pier, pier cap, I-girder, T-girder, pie girder, deck slab, jetty, friction slab, "
                           "anti-crash barrier and marine breakwater moulds, for bridges, tunnels, dams and "
                           "high-rise work."),
        ("Special formwork", "Custom solutions for complex shapes and unusual requirements, designed and "
                             "fabricated closely with your team."),
        ("Installation support", "Our technical team helps set up the system and trains your people on site."),
    ]), "What we make", "Product range"),
    split("Built for India’s first bullet train",
          ["For the Mumbai–Ahmedabad High Speed Rail project we supplied pier and pier cap formwork for a 14.2 m "
           "single pour, with cuplock scaffolding giving multi-level access for tying rebar.",
           "Engineers inspect and test at every stage of manufacture, and clients can inspect factory mock-ups "
           "before dispatch.",
           f'<a class="textlink" href="{DOCS}2023/09/Project-Details-MCEPL.pdf">Download project details (PDF)</a>'],
          "2023/10/infrastructure-formwork.jpg", "Climbing formwork on a tall bridge pier", tint=True, flip=True,
          fit="top"),
    section(shots([(f"2023/09/{f}.jpg", f"2023/09/{f}.jpg", c) for f, c in _MOCKUPS]),
            "From the factory and the field", "Projects"),
    section(logos(CLIENTS_INFRA), "Contractors we have worked with", "Clients", tint=True),
    cta(about="Infrastructure formwork"),
))

# ---------------------------------------------------------------- cuplock
P = "2023/01/"
PAGES.append(page(
    "cuplock-scaffolding", "Cuplock Scaffolding",
    "MAINI Cuplock scaffolding: fast, versatile system with single-action node locking, and its components.",
    hero("Cuplock scaffolding",
         "A fast, versatile system whose single-action node locks up to four ledgers at once, for construction, "
         "demolition and maintenance on straight or curved structures.",
         "Products", "2023/10/scaffolding2.jpg", "Workers on scaffolding at a building site", quote="Cuplock scaffolding", focus="center 70%"),
    section(features([
        ("One-action joint", "The top cup clamps four ledgers together and makes a rigid connection."),
        ("Saves time", "Quick to erect and dismantle, which saves labour."),
        ("No loose parts", "Captive top cups mean less maintenance and fewer losses."),
        ("Proven safety", "Built to take rough site handling, with a long track record."),
    ])),
    section(parts([
        ("Standards (verticals)", P + "product_img17-300x39-1.png",
         "40 mm NB ‘M’ or ‘H’ tube to IS 1161 / IS 1239, with cups at 500 mm or 1000 mm centres. Pressed steel "
         "bottom cups are welded; malleable cast top cups are captive.", ["3.0 m", "2.5 m", "2.0 m", "1.5 m", "1.0 m", "0.5 m"]),
        ("Ledgers (horizontals)", P + "product_img18-300x37-1.png",
         "Horizontal members whose forged blades lock into the cups.", ["2.5 m", "1.8 m", "1.5 m", "1.25 m", "1.0 m", "0.9 m"]),
        ("Omega hop-up bracket", P + "product_img28-300x167-1.png",
         "Omega section for placing battens, with forged blades. For one, two or three boards.", []),
        ("Omega transom", P + "product_img20-300x108-1-e1674463582640.png",
         "Press-bent section or back-to-back angles with flanges, to carry steel battens.", ["0.9 m", "1.25 m", "1.8 m", "2.5 m"]),
        ("Steel batten", P + "product_img26-300x80-1.png",
         "Light, non-slip working surface for use with Omega transoms.", ["2.5 × 0.23 m", "1.8 × 0.23 m", "1.25 × 0.23 m"]),
        ("Fixed base plate", P + "product_img23.png",
         "150 × 150 × 5 or 6 mm flat with a welded pipe or pin to take verticals and spread the load evenly.", []),
        ("Stirrup / fork head", P + "product_img21-158x300-1.png",
         "32 or 36 mm rolled thread, adjustable 225, 350 or 450 mm, to take a steel or timber runner. Also with "
         "hollow tube.", []),
        ("Adjustable base plate", None,
         "150 × 150 × 5 or 6 mm plate with 32 or 36 mm rolled thread, adjustable 225, 350 or 450 mm, for a stable "
         "and level base.", []),
        ("Spigot", None,
         "250 or 300 mm round tube that joins cuplock standards vertically.", []),
        ("Edge support frame", P + "product_img29-300x188-1.png",
         "Supports decking or formwork at edges, with jack positions at 1.2, 1.25 and 1.3 m from the standard.", []),
        ("Beam bracket", P + "product_img30-300x179-1.png",
         "Supports beam formwork from slab support standards, taking jacks or fork heads.", []),
        ("Cantilever bracket", None,
         "Extends a platform beyond the line of the standards.", []),
        ("Access staircase", "2023/09/4-1.jpg",
         "Each flight rises 1.5 m and hooks firmly to the cuplock frame. Add frames and bracing for height.", []),
    ]), "Components", "System parts", tint=True),
    related(["quickwedge-scaffolding", "ring-lock", "h-frames"]),
    cta(about="Cuplock scaffolding"),
))

# ---------------------------------------------------------------- quickwedge
PAGES.append(page(
    "quickwedge-scaffolding", "Quickwedge Scaffolding",
    "MAINI Quickwedge scaffolding: standards, ledgers, transoms, braces and brackets with wedge fixing.",
    hero("Quickwedge scaffolding",
         "A wedge-fixed access system built on standard scaffold tube, with “V” pressings every 500 mm to locate "
         "ledgers and transoms.", "Products", P + "product_img03-300x119-1.png", "Quickwedge standards",
         quote="Quickwedge scaffolding", fit="contain"),
    facts([("48.3 mm", "Tube diameter, 4.0 or 3.25 mm wall"), ("500 mm", "Nominal spacing of connection points"),
           ("BS 4360", "Grade 50 and 40C steel options")]),
    section(parts([
        ("Standards", P + "product_img03-300x119-1.png",
         "The vertical supports, with integral wedge spigots or open ends.",
         ["3 m (9′9″)", "2 m (6′6″)", "1.5 m (4′10½″)", "1 m (3′3″)"]),
        ("Ledgers", P + "2-4-1-300x45-1.png",
         "Tube with a pressed wedge at each end. Ties standards together at platform level and serves as a "
         "guardrail.", ["2.4 m", "1.8 m", "1.2 m"]),
        ("Transoms", P + "3-3-1-300x45-1.png",
         "Back-to-back angles with flanges that support platforms with battens.", ["1.8 m", "1.2 m", "0.8 m"]),
        ("Return transom", P + "4-2-1-300x61-1.png",
         "Pressed steel section that sits over a ledger to form a right-angle return, seating a steel stage or "
         "timber battens.", ["0.9 m", "1.25 m", "1.8 m", "2.5 m"]),
        ("Diagonal brace", P + "5-2-300x35-1.png",
         "Captive pivoting wedges at each end, for facade bracing.", ["3.5 m", "2.7 m"]),
        ("Cantilever transom", P + "6-2-300x189-1.png",
         "Adds a 0.686 m outside platform, with an integral guardrail standard.", ["3 board"]),
        ("One-board stage bracket", P + "7-1-300x121-1.png",
         "Adds a 255 mm inside platform. No tie bars needed.", []),
        ("Two and three-board brackets", P + "8-2-300x121-1.png",
         "Add 450 mm or 675 mm inside platforms next to the building. Tie bars required.", []),
        ("Steel batten", P + "9-1-300x80-1.png", "Light, non-slip working surface for use with transoms.", []),
        ("Tie bar", P + "9-300x36-1.png", "38 × 38 mm angle with a dowel at each end, joining stage brackets.", []),
        ("Toe board bracket", P + "10-300x122-1.png",
         "Clamps to standards at the platform end to hold a steel or timber toe board.", []),
    ]), "Components", "System parts"),
    related(["cuplock-scaffolding", "ring-lock", "h-frames"]),
    cta(about="Quickwedge scaffolding"),
))

# ---------------------------------------------------------------- ring lock
PAGES.append(page(
    "ring-lock", "Ring Lock System",
    "MAINI Ringlock modular scaffolding for heavy-duty access and support, hot-dip galvanised.",
    hero("Ring lock system",
         "Modular, multidirectional scaffolding with discs welded every 50 cm. Ledgers, transoms and braces "
         "lock on with cast heads and wedges, for a very rigid joint.", "Products", "2026/12/aluminium-formwork-floor.jpg",
         "Aluminium formwork set up on a building floor", quote="Ring lock system"),
    section(features([
        ("Heavy duty", "Suited to industrial work, birdcage scaffolds and special structures needing more capacity."),
        ("Fewer parts", "A logical wedge-lock assembly with no loose components to lose or maintain."),
        ("Galvanised", "All components have a hot-dip galvanised finish and use damage-resistant, high-grade tube."),
        ("Versatile", "Optional right angles and pre-set heights save time and cost."),
    ])),
    section(ticks(["Building and construction", "Shipbuilding", "Offshore construction", "Industrial maintenance",
                   "Bridge support", "Tunnels", "Power plants", "Towers"], columns=True),
            "Where it is used", "Applications", tint=True),
    section(table("Available sizes", ["No.", "Item", "Size (m)"], [
        [1, "Diagonal bracing", "2.747"], [2, "Diagonal brace", "2.692"], [3, "Diagonal brace", "2.344"],
        [4, "Diagonal brace", "3.049"], [5, "Standard", "3.00"], [6, "Standard", "2.50"], [7, "Standard", "2.00"]])),
    related(["cuplock-scaffolding", "quickwedge-scaffolding", "h-frames"]),
    cta(about="Ring lock system"),
))

# ---------------------------------------------------------------- table form
PAGES.append(page(
    "table-form", "Table Form",
    "MAINI table formwork: pre-assembled slab bays for fast, repetitive floor construction.",
    hero("Table form",
         "A large pre-assembled formwork and falsework unit, often a complete bay of suspended slab, that moves "
         "from floor to floor. Ideal for flat slab and beam-and-slab layouts.",
         "Products", "2023/04/8.jpg", "Assembled deck and wall formwork", quote="Table form"),
    facts([("30 cm", "Slab thickness covered by set spacings"), ("5.5 m", "Maximum shoring height"),
           ("H20", "Telescoping beams adapt to any layout")]),
    section(features([
        ("Fast on large floors", "Fully assembled units are moved into place quickly, with fewer infill areas and "
                                 "deck joints."),
        ("Simple planning", "No structural design is needed for slabs up to 30 cm, and you can see at a glance "
                            "that the form is set up correctly."),
        ("Good finish", "With proper quality control, high-quality surfaces and precise adjustment."),
        ("Safer work", "Units are assembled at ground level, with non-slip decking, stable trussed platforms and "
                       "guard rails."),
    ])),
    section(ticks([
        "Plywood sheet and MAINI H20 beams (3.90 m)", "Pre-set reference points for setting out and checking",
        "H20 lowering head with quick release to limit damage when striking", "H20 supporting head",
        "MAINI props with numbered peg holes and easy-release thread", "Elbowed fastening clamps",
        "Removable folding tripod for holding props upright", "Swing-out legs for edges and corners",
    ], columns=True), "A small set of coordinated parts", "Components", tint=True),
    section('<ol class="steps steps--four"><li><h3>Lower</h3><p>Position the shifting trolley under the middle of '
            'the table and lower it.</p></li><li><h3>Wheel out</h3><p>Move the table to the pick-up point and set it '
            'down.</p></li><li><h3>Free the trolley</h3><p>Wheel it out so the next table can be prepared.</p></li>'
            '<li><h3>Lift</h3><p>Pick up with the table lifter (chains at least 5 m) to the next storey.</p></li></ol>',
            "Moving a table", "Maini table lifter and trolley"),
    related(["aluminium-formwork", "decking-system", "props-and-spans"]),
    cta(about="Table form"),
))

# ---------------------------------------------------------------- decking
PAGES.append(page(
    "decking-system", "Decking System",
    "MAINI aluminium decking system with dropheads: strike after one day, components up to 15 kg.",
    hero("Decking system",
         "Lightweight aluminium slab decking with a drophead that lets you strike early and move panels and beams "
         "straight on to the next pour.", "Products", P + "PRODUCT-OVERVIEW-2-300x300.png",
         "Decking system with dropheads on props", quote="Decking system", fit="contain"),
    facts([("1 day", "Early striking, subject to slab and concrete strength"), ("15 kg", "No component weighs more"),
           ("0.29", "Props per m² of slab"), ("150 kg/m²", "Safe working load of decking platform")]),
    section(features([
        ("Early striking", "A hammer blow releases the drophead, dropping panels and main beams 60 mm. Less "
                           "material is needed on site."),
        ("Fewer props", "One prop per 3.45 m² for slabs up to 40 cm thick, leaving more room to work."),
        ("Easy to clean", "Self-draining, undercut panel edges and powder-coated parts keep cleaning low."),
        ("Straight edges", "System parts form infill areas quickly and keep the support line straight."),
        ("Cantilevers", "The 375 mm main beam gives a cantilever of about 1.30 m."),
        ("Safe edges", "Decking platforms with foldable handrail frames are placed using the MSH shuttering aid."),
    ])),
    section(shots([(P + f"PRODUCT-OVERVIEW-{n}-300x300.png", P + f"PRODUCT-OVERVIEW-{n}-300x300.png", text)
                   for n, text in ((1, "Decking panels on red props at an exhibition stand"),
                                   (2, "Underside of the aluminium deck with MAINI beams and drophead props"))]
                  + [("2023/09/image.jpg", "2023/09/image.jpg", "Decking beam and drophead components")],
                  captions=False), "The system", tint=True),
    related(["table-form", "metriforms", "props-and-spans"]),
    cta(about="Decking system"),
))

# ---------------------------------------------------------------- column formwork
PAGES.append(page(
    "column-formwork", "Column Formwork",
    "MAINI foldable, movable column formwork with access platform, ladders and safety cage.",
    hero("Column formwork",
         "Foldable, movable column forms with an access platform, integrated ladders and safety cage. Four "
         "identical panels with articulated links assemble like a windmill.",
         "Products", "2023/04/column-formwork-site.jpg", "Column formwork clamped in place on a floor being built",
         quote="Column formwork"),
    facts([("270 / 360 cm", "Standard panel heights"), ("60 / 120 cm", "Extension panels"),
           ("30 cm", "Height adjustment steps")]),
    section(features([
        ("Sharp or bevelled", "Use with or without triangular strips for square or exactly bevelled edges."),
        ("Extend from below", "Extensions go under the standard panels, so platform and ladder stay attached."),
        ("Less crane time", "Modular panels assemble quickly with little skilled labour."),
        ("Good finish", "The engineered metal frame allows precise adjustment and high-quality surfaces."),
    ])),
    split("Safety built in",
          ["Integral concreting platforms with guard rails and ladders remove the need for separate access."],
          "2023/09/0001_Layer-14.jpg", "Tall steel formwork with its support framework in the factory",
          bullets=["Forms that can be worked from one side, for edge and corner columns",
                   "Robust assemblies with a simple method that crews learn quickly",
                   "Minimal need for power tools"], tint=True),
    section(shots([("2022/12/product_img65-300x405.jpg", "2022/12/product_img65.jpg",
                    "Column formwork features and benefits sheet")], fit="contain"), "Data sheet", "Download"),
    related(["aluminium-formwork", "table-form", "decking-system"]),
    cta(about="Column formwork"),
))

# ---------------------------------------------------------------- metriforms
PAGES.append(page(
    "metriforms", "Metriforms and Dropheads",
    "MAINI Metriform / Quickform floor and wall formwork with early striking dropheads.",
    hero("Metriforms &amp; dropheads",
         "A floor and wall formwork system with few components. Panels and beams strike early while the slab stays "
         "propped on dropheads.", "Products", "2023/04/6-1.jpg", "Formwork panels and beams",
         quote="Metriforms and dropheads"),
    section(features([
        ("Early striking", "Recover panels and beams while the slab remains supported, and raise output."),
        ("Quick assembly", "Few components mean short assembly and dismantling times."),
        ("Any height", "Use with props at ordinary heights, or with Quicklock scaffolding for greater heights."),
    ])),
    section(table("Components", ["Component", "Sizes"], [
        ["Metriform beams", "1.2 m, 1.8 m, 2.5 m"],
        ["Drophead", "For 38 mm and 70 mm deep beams"],
        ["Universal panels, 38 or 70 mm deep, 2 mm (14 g) sheet", "1155 × 600, 1150 × 300, 900 × 600, 900 × 300 mm"],
        ["Adjuster panels, 38 or 70 mm deep, 2 mm (14 g) sheet", "1150 × 400, 900 × 400, 600 × 400 mm"]]), tint=True),
    related(["decking-system", "props-and-spans", "table-form"]),
    cta(about="Metriforms and dropheads"),
))

# ---------------------------------------------------------------- H frames
PAGES.append(page(
    "h-frames", "H Frames and APS Unit",
    "MAINI welded H frames and APS units for access scaffolding and support staging.",
    hero("H frames &amp; APS unit",
         "Welded frames for access scaffolding and support staging, braced with spring-clipped scissor braces.",
         "Products", "2023/01/product_img31-1.png", "Blue H frame scaffold with cross braces",
         quote="H frames and APS unit", fit="contain"),
    section(parts([
        ("H frame", "2023/01/product_img31-1.png",
         "48.3 mm OD verticals; 60.3 mm OD for heavier stagings. Brace alternate bays up to 20 m high, and all bays "
         "above that. Rigid welded construction with no loose fittings.",
         ["2000 × 1250 mm", "1500 × 1250 mm", "1000 × 1250 mm"]),
        ("APS unit", "2023/01/product_img32-300x247-1.png",
         "Two verticals and one horizontal in 48.3 mm OD. Lugs at 500 mm centres carry the horizontal, which has "
         "three-way clamps at both ends for bracing tube.",
         ["2000 × 1220", "1500 × 1220", "1000 × 1220", "2000 × 1830", "1500 × 1830", "1000 × 1830"]),
    ])),
    section('<p class="lead">Cross braces suit H frames at 2.5, 2.0, 1.5 and 1.0 m spacing. Other sizes are made '
            'on request.</p>', "Cross braces", tint=True),
    related(["cuplock-scaffolding", "quickwedge-scaffolding", "ring-lock"]),
    cta(about="H frames and APS unit"),
))

# ---------------------------------------------------------------- props and spans
PAGES.append(page(
    "props-and-spans", "Adjustable Props and Spans",
    "MAINI adjustable steel props and spans with adjustment ranges and load tables.",
    hero("Adjustable props &amp; spans",
         "An economical way to support slabs, beams, walls and columns, without cutting, wedging and nailing timber.",
         "Products", "2022/12/product_img41.jpg", "Three adjustable steel props", quote="Adjustable props and spans",
         fit="contain"),
    section(ticks(["Reusable from job to job", "Quick to erect and strike", "Simple adjustment for different grids",
                   "No loose parts to lose", "Stands up to rough handling", "Cuts timber cost and waste"],
                  columns=True) +
            table("Conventional props (outer 60.3 mm OD, inner 48.3 mm OD, class B welded tube)",
                  ["Prop", "Closed (m)", "Extended (m)", "Safe load closed (kg)", "Safe load extended (kg)"],
                  [["0 M", "1.10", "1.72", "3200", "3000"], ["1 M", "1.50", "2.75", "3200", "2300"],
                   ["2 M", "2.00", "3.25", "3000", "2200"], ["3 M", "2.00", "3.75", "2900", "2000"],
                   ["4 M", "3.00", "4.65", "2300", "1150"]]), "Props"),
    section('<figure class="band">' + f'<img src="{ASSETS}2022/12/product_img42.jpg" alt="Adjustable steel span" loading="lazy"></figure>'
            + table("Span combinations", ["Size", "Minimum (m)", "Maximum (m)"], [
                ["ESO + ESI", "1.75", "2.70"], ["ESO + SI", "2.35", "3.40"], ["SO + ESI", "2.40", "3.45"],
                ["SO + SI", "2.46", "4.15"], ["SO + LI", "3.05", "4.75"], ["LO + SI", "3.15", "4.90"],
                ["LO + LI", "3.15", "5.50"]])
            + table("Slab thickness table",
                    ["Slab thickness (mm)", "300 mm spacing", "600 mm spacing", "900 mm spacing", "1100 mm spacing"],
                    [[100, 8000, 5630, 4600, 4000], [115, 7800, 5500, 4450, 4850], [125, 7550, 5300, 4300, 3750],
                     [150, 7100, 5000, 4050, 3550], [180, 6700, 4750, 3850, 3350], [200, 6400, 4500, 3650, 3200],
                     [250, 5900, 4100, 3350, 2800], [300, 5450, 3700, 3150, 2450]],
                    "Ask our engineers to confirm values and units for your design before use."),
            "Adjustable spans", tint=True),
    related(["decking-system", "metriforms", "table-form"]),
    cta(about="Adjustable props and spans"),
))

# ---------------------------------------------------------------- rebar couplers
PAGES.append(page(
    "rebar-couplers", "Rebar Couplers",
    "MAINI standard and transition rebar couplers with self-aligning taper threads.",
    hero("Rebar couplers",
         "Self-aligning taper-threaded couplers that let spliced bars behave as one continuous bar in tension, "
         "compression and stress reversal.", "Products", "2023/01/thumb38-e1674462720642.png",
         "Threaded rebar couplers", quote="Rebar couplers", fit="contain"),
    section(parts([
        ("Standard coupler", "2023/01/thumb37-e1674462545718.png",
         "Splices bars of the same diameter where one bar is free to move and rotate.", []),
        ("Transition coupler", "2023/01/thumb38-e1674462720642.png",
         "Splices bars of different diameters where one bar can be rotated.", []),
    ])),
    section(features([
        ("Full strength", "Full load transfer, with higher tensile strength than lap splicing."),
        ("Compact", "A slim, short coupler that is quick and easy to install."),
        ("Resilient", "Designed to withstand blast and seismic events."),
    ]), tint=True),
    cta(about="Rebar couplers"),
))

# ---------------------------------------------------------------- accessories
PAGES.append(page(
    "accessories", "Accessories",
    "Steel trestles, stillages, castor wheels, base plates and other civil construction accessories.",
    hero("Accessories",
         "Useful items for civil construction work, made to the same standard as our main systems.",
         "Products", "2022/12/product_img66-2.jpg", "Steel trestles", quote="Accessories", fit="contain"),
    section(parts([
        ("Steel trestles", "2022/12/product_img66-2.jpg", "Steel trestles for low-level support and access.", []),
        ("Stillage and castor wheel", "2022/12/product_img67.jpg", "For storing and moving components on site.", []),
        ("Base plates", "2022/12/product_img68.jpg", "Plates for spreading load under supports.", []),
    ])),
    cta("Looking for something else?", "Ask us about the full range of accessories.", about="Accessories"),
))

# ---------------------------------------------------------------- boiler maintenance
PAGES.append(page(
    "boiler-maintenance", "Boiler Maintenance Scaffolding",
    "Access scaffold systems for 25 MW to 800 MW boilers, with erection, dismantling and supervision.",
    hero("Boiler maintenance",
         "Access scaffolding planned, designed, manufactured and supplied for boiler work, with erection, "
         "dismantling and supervision.", "Services", "2026/12/aluminium-formwork-floor.jpg", "Aluminium formwork set up on a building floor",
         quote="Boiler maintenance"),
    facts([("25–800 MW", "Boiler capacities covered"), ("4", "Industries: power, cement, oil and gas, buildings")]),
    section(features([
        ("Design and supply", "An in-house team plans, designs and manufactures the access system for your boiler."),
        ("Erection and dismantling", "We take on complete jobs, including materials."),
        ("Supervision", "We can also supervise your crews as they erect and dismantle."),
    ])),
    section(shots([(f, f, c) for f, c in [
        ("2023/09/1.jpg", "Factory trial assembly of a boiler scaffold"),
        ("2026/12/aluminium-formwork-floor.jpg", "Aluminium formwork set up on a building floor"),
        ("2023/09/4.jpg", "Completed boiler access scaffold")]]), "Our work", tint=True),
    section(logos([("2023/09/2-2.png", "BHEL"), ("2023/09/3-2.png", "NTPC"), ("2023/09/4-2.png", "NCC Limited"),
                   ("2023/09/1-2.png", "NLC India"), ("2023/10/nspcl-270x90.png", "NSPCL")]),
            "Energy sector clients", "Clients"),
    cta(about="Boiler maintenance"),
))

# ---------------------------------------------------------------- refurbishment
_STEPS = [
    ("0001_Layer-14-1", "Material in the yard", "Old panels are identified against a list and separated."),
    ("0000_Layer-15-1", "Sorting", "Usable panels are sorted and stacked."),
    ("0002_Layer-13-1", "Scraping", "Set concrete and residue are scraped off."),
    ("0003_Layer-12-1", "Chemical deep cleaning", "Panels are cleaned in a chemical bath."),
    ("0004_Layer-11-1", "Water jet cleaning", "High-pressure water removes what is left."),
    ("0008_Layer-7", "Ready for lacquer", "Cleaned panels are set aside for finishing."),
    ("0005_Layer-10-1", "Cutting", "Panels are cut to the new fabrication drawings."),
    ("0006_Layer-9-1", "Cut panels", "Cut pieces are prepared for welding."),
    ("0007_Layer-8-1", "Welding", "Modified panels are welded."),
    ("0009_Layer-6", "Buffing", "Surfaces are buffed."),
    ("0010_Layer-5", "Roller lacquering", "A new lacquer coat is rolled on."),
    ("0012_Layer-3", "Stacking and handover", "Finished panels are stacked and handed over."),
    ("0011_Layer-4", "Loading", "Panels are dispatched to the erection site."),
    ("0014_Layer-1", "Erection on site", "Refurbished panels, plus a few new ones, go up to the mock-up drawing."),
]
PAGES.append(page(
    "refurbishment", "Aluminium Formwork Refurbishment",
    "How MAINI redesigns, cleans, modifies and re-lacquers used aluminium formwork for a new project.",
    hero("Panel refurbishment",
         "We redesign your old aluminium formwork for a new building, reusing as much of it as possible.",
         "Services", "2023/10/redesign-and-modification.jpg", "Worker buffing an aluminium panel",
         quote="Panel refurbishment", focus="center 42%"),
    section(ticks([
        "Shell plan from your architectural and structural drawings", "Inventory check of old material",
        "Mock-up drawing that makes the most of old panels", "Bill of quantities covering old and new panels",
        "Fabrication drawings for redesigned and new panels"]), "It starts with design", "Re-design"),
    section('<ol class="timeline">' + "".join(
        f'<li><a href="{ASSETS}2023/09/{f}.jpg" data-lb data-caption="{t}">'
        f'<img src="{ASSETS}2023/09/{f}.jpg" alt="{t}" loading="lazy"></a><div><h3>{t}</h3><p>{d}</p></div></li>'
        for f, t, d in _STEPS) + "</ol>", "From yard to site, step by step", "Process", tint=True),
    cta("Have used panels in your yard?", "Send us your inventory and new drawings.", about="Panel refurbishment"),
))


# ---------------------------------------------------------------- products overview
_SUMMARIES = {
    "infrastructure-formwork": "Special formwork for bridges, tunnels, dams and metro work.",
    "aluminium-formwork": "Walls, slabs, columns, beams and stairs cast in one operation.",
    "table-form": "Pre-assembled slab bays for fast, repetitive floors.",
    "column-formwork": "Foldable, movable column forms with access platform and safety cage.",
    "decking-system": "Aluminium slab decking with dropheads that strike after one day.",
    "metriforms": "Floor and wall formwork with early-striking dropheads.",
    "cuplock-scaffolding": "Fast, versatile scaffolding with single-action node locking.",
    "quickwedge-scaffolding": "Standards, ledgers and braces joined by wedge fixing.",
    "ring-lock": "Hot-dip galvanised modular system for heavy-duty access and support.",
    "h-frames": "Welded frames and APS units for access and support staging.",
    "props-and-spans": "Adjustable steel props and spans, with load tables.",
    "rebar-couplers": "Standard and transition couplers with self-aligning taper threads.",
    "accessories": "Steel trestles, stillages, castor wheels, base plates and more.",
}


def _catalog(group):
    """Cards for one product group, each using that product page's banner photo."""
    by_file = {pg["file"]: pg["body"] for pg in PAGES}
    cards = []
    for slug, name in group:
        banner = re.search(
            r'phero__media--(\w+)"(?: style="--focus: ([^"]*)")?><img src="([^"]+)"', by_file[f"{slug}.html"])
        fit, focus, photo = banner.groups() if banner else ("cover", None, None)
        aim = f' style="--focus: {focus}"' if focus else ""
        picture = f'<img src="{photo}" alt="" loading="lazy">' if photo else ""
        cards.append(f'<li><a class="catalog__{fit}" href="{slug}.html"{aim}>{picture}'
                     f'<div><h3>{name}</h3><p>{_SUMMARIES[slug]}</p></div></a></li>')
    return f'<ul class="catalog">{"".join(cards)}</ul>'


PAGES.append(page(
    "products", "Formwork and Scaffolding Products",
    "All MAINI formwork, scaffolding, supports and accessories in one place.",
    hero("Products", "Formwork, scaffolding and the parts that support them, designed and made by MAINI.", "Products"),
    *[section(_catalog(group), title, tint=n == 1) for n, (title, group) in enumerate(PRODUCT_GROUPS)],
    cta(about=""),
))
