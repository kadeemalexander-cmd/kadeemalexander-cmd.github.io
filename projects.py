NASHRA = (
    "nashra--quad-exploded.webp", "Exploded view of the NASHRA four-cell growing system", 1024, 1820
)
OTO = (
    "oto--exploded.webp", "Exploded OTO carriage with motor, cleaning pad, and rack geometry", 1200, 881
)
MONO = (
    "mono-hero.jpg", "MONO product rendering with a translucent cover, charcoal body, and three legs", 1440, 1800
)

PROJECTS = [
    dict(
        slug="nashra", name="NASHRA", category="Product design", context="Greyfold",
        description="A modular propagation system that lets roots breathe and seedlings release from below.",
        role="Design, prototyping & fabrication", status="Shipped",
        media=NASHRA, caption="The four-cell assembly, from translucent cover to legs.",
        sections=[
            ("Making transplanting easier", [
                "I designed NASHRA around a removable grow cup. The open geometry allows drainage and air pruning, and seedlings push out from the bottom when they’re ready to move.",
                "The same idea works across single-, four-, and sixteen-cell layouts. It gave me a way to change the scale of the system while keeping the interaction with each seedling familiar.",
            ]),
            ("From CAD to small-batch production", [
                "I developed the geometry in Fusion 360, printed iterations, and tested fit and handling. I also prepared the fabrication, packaging, and listing for the customer product.",
            ]),
        ],
        gallery=[
            (("nashra--sixteen-cell-cutout.webp", "Top-down view of the sixteen-cell NASHRA tray", 504, 498),
             "Sixteen-cell tray viewed from above."),
        ],
    ),
    dict(
        slug="sail", name="SAIL", category="Manufacturing software", context="Near Space Labs",
        description="A manufacturing system that connects printers, parts, inventory, and assembly.",
        role="Product design & software development", status="In production", featured=True,
        caption="Simplified workflow from print queue to assembly.",
        sections=[
            ("Start with the print floor", [
                "I started SAIL to follow a part from the print queue through inventory and assembly. Working on the floor gave me a direct view of which decisions took too many tools and where information got lost.",
            ]),
            ("Build around a physical check", [
                "Before a print starts, someone has to confirm the build plate is clear. I built that check into the workflow across the operator interface and local printer connection.",
                "A printer’s status is one part of the picture. SAIL connects the prepared file, part revision, print run, and stock record so operators can follow what happened after the job ends.",
            ]),
        ],
        gallery=[
            (("sail--portfolio-workflow.svg", "Print queue, printer farm, part stock, and field use", 900, 110),
             "Print-floor workflow."),
        ],
    ),
    dict(
        slug="mono", name="MONO", category="Product design", context="Greyfold",
        description="A modular growing enclosure developed through CAD, printed prototypes, and fit studies.",
        role="Product design, prototyping & visualization", status="Prototype", featured=True,
        media=MONO, caption="Product visualization based on the printed MONO prototype.",
        sections=[
            ("Designing the assembly", [
                "MONO is a seed-to-seedling system I’m developing under Greyfold. A cup, body, cover, base, and three legs make up the assembly.",
                "Separating the components lets me revise a fit or replace a single part. I’ve used physical prototypes to study how the cover, cup, and legs seat and release.",
            ]),
            ("Testing the fit", [
                "I move between parametric models and printed parts to test the press-fit magnet pockets and grow-cup seal. The prototype also helped me work out how the translucent cover and the visible print layers should read together.",
            ]),
        ],
        gallery=[
            (("mono-prototype.jpg", "Photograph of the printed MONO prototype", 1200, 1600), "Printed prototype."),
            (("mono-exploded.jpg", "Exploded rendering of MONO cover, cup, body, base, and legs", 1125, 2000), "Exploded assembly."),
        ],
    ),
    dict(
        slug="panelini", name="Panelini", category="macOS utilities", context="Works Lab",
        description="Small Mac menu-bar apps with a shared identity. Lista keeps a checklist close, and Priva hides the display on demand.",
        role="Product identity, interface design & app development", status="In development", featured=True,
        media=("panelini--wordmark.svg", "Panelini wordmark and four-square symbol", 443, 164),
        social_image="lista--checklist-window.webp",
        caption="Panelini’s shared mark and wordmark.",
        external=("https://github.com/Works-Lab/panelini", "Panelini on GitHub"),
        sections=[
            ("Designing the family", [
                "I designed the Panelini identity and the individual marks for Lista and Priva. I checked the icons at menu-bar and app-icon sizes so each utility could be recognized at a glance.",
            ]),
            ("Lista", [
                "Lista opens a checklist below its menu-bar icon. You can pin the window above other apps, see the remaining item count in the icon, and keep the list in a Markdown file.",
            ]),
            ("Priva", [
                "Priva blacks out the display on demand and restores it from the same control. I designed the eye states to show whether the app is ready or privacy is active.",
            ]),
        ],
        gallery=[
            (("lista--checklist-window.webp", "Lista checklist windows in light and dark appearance", 1400, 772),
             "Lista’s checklist in light and dark appearance."),
            (("priva--menu-bar-eye-states.webp", "Priva menu-bar icons with open, closed, and dimmed eye states", 1200, 167),
             "Priva’s menu-bar eye states."),
        ],
    ),
    dict(
        slug="varyn", name="Varyn", category="Mechanical design", context="Greyfold",
        description="A printed wall shelf and moss mount, with structural analysis of the wall interface.",
        role="Mechanical design & structural analysis", status="Prototype", featured=True,
        media=("finish-research--surface-appearance-study.webp", "Terracotta Varyn shelf surface study", 1440, 1080),
        caption="Terracotta surface study for the wall-mounted shelf.",
        sections=[
            ("Designing for the wall", [
                "I developed Varyn as a modular shelf with repeatable engagement and clear access to its screws. I also tested several ways to attach moss to the printed system.",
            ]),
            ("A closer look at the load path", [
                "I compared fixed constraints with a wall-contact setup in a 10 kg simulation. The comparison made it easier to see how contact changes where stress concentrates around the bolt and shoulder. The load is a simulation condition.",
            ]),
        ],
        gallery=[
            (("varyn-fea--wall-contact-10kg.webp", "Displacement and stress contours in the Varyn 10 kg wall-contact simulation", 1600, 850),
             "10 kg wall-contact simulation."),
            (("varyn--mounting-drawing.webp", "Varyn drawing showing screw access and mounting geometry", 1440, 1080),
             "Mounting geometry and engagement."),
        ],
    ),
    dict(
        slug="grain-scale", name="GRAIN Scale", category="Embedded systems", context="Greyfold",
        description="A Wi-Fi filament scale that brings spool weight into the print-shop workflow.",
        role="Enclosure, electronics & firmware", status="Prototype", featured=True,
        media=("grain-scale--enclosure-assembly.webp", "CAD assembly of the GRAIN filament scale enclosure and patterned platform", 1024, 1024),
        caption="CAD model of the platform and enclosure.",
        sections=[
            ("Knowing what’s left on a spool", [
                "I designed a printed enclosure and integrated a load cell, HX711 amplifier, and ESP32 so spool weight can be read over Wi-Fi. The measurement can feed a tool that subtracts the empty spool weight.",
            ]),
            ("Getting a reliable reading", [
                "Wi-Fi interrupts interfered with the timing of the amplifier read. I protected the clocked read in the firmware and checked large changes over consecutive samples before accepting them.",
            ]),
        ],
        gallery=[
            (("forge--spool-weighing.webp", "Forge screen with gross weight, empty spool weight, and remaining filament", 1500, 960),
             "Spool weighing in Forge."),
        ],
    ),
    dict(
        slug="apple", name="Interconnect & Reliability", category="Hardware validation", context="Apple",
        description="Connector load testing, magnet retention, and flexible circuit rework.",
        role="Product design & reliability", status="Completed work", featured=True,
        caption="Conceptual interconnect illustration.",
        sections=[
            ("Connector testing", [
                "I automated tensile and shear tests for connector development. The fixture helped us run repeated loads consistently and shortened the iteration loop during validation.",
            ]),
            ("Reliability in use", [
                "I led a study of magnet retention through repeated real-world use. The findings helped inform a material change aimed at improving retention life.",
            ]),
            ("Repeatable rework", [
                "I wrote a flexible printed circuit rework procedure for engineering builds and presented risks across industrial design, electrical engineering, and reliability.",
            ]),
        ],
    ),
    dict(
        slug="oto", name="OTO", category="Mechatronics", context="Vaughn College",
        description="A whiteboard cleaner built around a printed rack, a motorized carriage, and Arduino control.",
        role="Mechanical design, fabrication & controls", status="Capstone prototype", featured=True,
        media=OTO, caption="Original OTO exploded assembly by Works Lab, CC BY-SA 4.0, converted to WebP.",
        external=("https://github.com/Works-Lab/oto/blob/main/docs/original-oto.md", "Project archive"),
        credit="https://github.com/Works-Lab/oto/blob/main/LICENSE_NOTES.md",
        sections=[
            ("Working through the mechanisms", [
                "For my mechatronics capstone, I compared belt-driven motion, a rotating drum, and a rack-and-pinion drive. The rack was practical to print in sections and gave the carriage a way to follow the length of the board.",
            ]),
            ("Getting the carriage to run", [
                "I developed the geometry through CAD and printed prototypes, and integrated the stepper motor, limit switches, and Arduino homing routine. Wiring, alignment, and pad contact all needed to work together in the finished prototype.",
            ]),
        ],
        gallery=[
            (("oto--assembled.webp", "Photograph of the assembled OTO prototype beside its CAD model", 1200, 505),
             "Prototype and CAD comparison. Works Lab, CC BY-SA 4.0, converted to WebP."),
        ],
    ),
    dict(
        slug="joni", name="JONI", category="Product design", context="Greyfold",
        description="A configurable planter family built around common nursery pot sizes.",
        role="Parametric design & fabrication", status="Prototype", featured=True,
        media=("joni--assembled-medium.webp", "Assembled medium-size JONI planter design", 1536, 853),
        caption="Medium assembled JONI from the Rev B design.",
        sections=[
            ("One model, three sizes", [
                "I built JONI in build123d around 4, 6, and 8-inch nursery pots. The parametric model keeps the part family related as inner clearances and dimensions change.",
            ]),
            ("Working with the print process", [
                "I designed the Rev B parts to print without supports. The assembly drawings give each part a place and show what changes across the size family.",
            ]),
        ],
        gallery=[
            (("joni--assembly-drawing.webp", "JONI Rev B parametric assembly drawing", 1440, 1080),
             "Rev B assembly drawing."),
        ],
    ),
    dict(
        slug="hearth", name="Hearth", category="Interface & embedded design", context="Independent project",
        description="A physical rotary controller and local interface for home climate.",
        role="Interface, firmware & integration", status="Prototype", indexed=True,
        sections=[
            ("Climate controls for a shared home", [
                "I started Hearth with a small screen and rotary encoder. Turning and pressing the dial gives people a direct way to adjust the room without opening a phone app.",
            ]),
            ("A local interface for rooms and devices", [
                "The web companion brings together rooms, devices, schedules, and sensors. A command has to land on the right unit and the interface needs to show what happened after it was sent.",
            ]),
        ],
        gallery=[
            (("hearth--public-banner.svg", "Hearth wordmark and Powered by Numenant", 1280, 420),
             "Hearth identity, from the public Works Lab documentation."),
        ],
    ),
    dict(
        slug="swifty", name="Swifty Fleet & Hatch-Lock", category="Flight hardware", context="Near Space Labs",
        description="Flight-hardware refurbishment and a printed hatch-lock redesign informed by a recurring fracture.",
        role="Troubleshooting, design & refurbishment", status="Fielded hardware", indexed=True,
        media=("hatch-lock--orientation-comparison.svg", "Simplified comparison of layer orientation through the hatch-lock boss", 520, 260),
        caption="Simplified layer-orientation comparison.",
        sections=[
            ("Returning hardware to service", [
                "I inspect and diagnose flight hardware, replace components, and refurbish equipment after missions. I also make fixtures and field repair kits when a task needs a repeatable setup.",
            ]),
            ("Following the fracture", [
                "I compared the sliced geometry with where the hatch-lock boss was breaking. Changing the print orientation let continuous strands run through the root and changed how the part carried the load.",
            ]),
        ],
        gallery=[
            (("swifty-fleet--service-workflow.svg", "Inspect, refurbish or rebuild, then return hardware to flight", 560, 120),
             "Simplified refurbishment workflow."),
        ],
    ),
    dict(
        slug="stratus", name="Stratus", category="Operations software", context="Independent tool",
        description="A single view for following shipments, equipment, maintenance, and schedules.",
        role="Interface design & integration", status="In development", indexed=True,
        media=("stratus--integration-overview.svg", "Simplified overview of Stratus integrations and workflows", 520, 300),
        caption="Simplified view of Stratus integrations.",
        sections=[
            ("Following the handoffs", [
                "A shipment can have a tracking page, an inventory record, a maintenance history, and a conversation behind it. I built Stratus to follow those handoffs from one place.",
            ]),
            ("Working with records that change", [
                "The interface shows when it fetched data and when information is unavailable. Before recording a shipment change, it rechecks the target so the operation lands on the correct record.",
            ]),
        ],
    ),
]
