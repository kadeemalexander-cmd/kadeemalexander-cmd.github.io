NASHRA = (
    "nashra--quad-exploded.webp", "Exploded view of the NASHRA four-cell growing system", 1024, 1820
)
OTO = (
    "oto--assembled.webp", "Photograph of the assembled OTO motorized whiteboard cleaner beside its CAD model", 1200, 505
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
        description="Full-stack manufacturing execution connecting printers, plate-clear safety interlocks, inventory, and assembly at 200+ prints a day.",
        role="Architecture, hardware bridge & software", status="In production", featured=True,
        media=("sail-real-screen.png", "SAIL live printer control interface with WebRTC chamber camera, unload interlock, AMS filaments, nozzle setup, and Print Eye", 1440, 900),
        caption="SAIL live printer control view with WebRTC chamber camera, unload interlock, power telemetry, and Print Eye.",
        sections=[
            ("Start with the print floor", [
                "I built SAIL to follow a flight part from the print queue through inventory and assembly across a 4-printer farm running 200+ prints a day. Working on the floor showed exactly which handoffs broke across separate tools.",
            ]),
            ("Build around a physical check", [
                "Before a print starts, someone or an automated cycle has to confirm the build plate is clear. I built that safety interlock directly into the operator interface and offline-resilient Windows/SQLite edge bridge controlling LAN Bambu and Klipper printers over MQTT/TLS and FTPS.",
                "A printer’s status is one part of the picture. SAIL connects the sliced file, part revision, print run, low-latency WebRTC chamber cameras, and stock record so operators can trace every part after the job ends.",
            ]),
        ],
        gallery=[
            (("sail--portfolio-workflow.svg", "Print queue, printer farm, part stock, and field use", 900, 110),
             "Print-floor workflow."),
        ],
    ),
    dict(
        slug="varyn", name="Varyn", category="Mechanical design & FEA", context="Greyfold",
        description="A printed wall shelf and moss mount validated with a 10 kg wall-contact structural FEA study.",
        role="Mechanical design & structural analysis", status="Prototype", featured=True,
        media=("varyn-fea--wall-contact-10kg.webp", "Displacement and principal stress contours in the Varyn 10 kg wall-contact FEA simulation", 1600, 850),
        caption="10 kg wall-contact displacement and principal stress simulation.",
        sections=[
            ("Designing for the wall", [
                "I developed Varyn as a modular shelf with repeatable engagement and clear access to its screws. I also tested several ways to attach moss to the printed system.",
            ]),
            ("A closer look at the load path", [
                "I compared fixed constraints with a wall-contact setup in a 10 kg simulation. The comparison made it easier to see how contact changes where stress concentrates around the bolt and shoulder. The load is a simulation condition.",
            ]),
        ],
        gallery=[
            (("finish-research--surface-appearance-study.webp", "Terracotta Varyn shelf surface study", 1440, 1080),
             "Terracotta surface finish study."),
            (("varyn--mounting-drawing.webp", "Varyn drawing showing screw access and mounting geometry", 1440, 1080),
             "Mounting geometry and engagement."),
        ],
    ),
    dict(
        slug="oto", name="OTO", category="Mechatronics", context="Vaughn College",
        description="A motorized whiteboard cleaner built around a printed rack-and-pinion drive, NEMA 17 stepper, and Arduino control on a $137 BOM.",
        role="Mechanical design, fabrication & controls", status="Capstone prototype", featured=True,
        media=OTO, caption="Assembled OTO prototype beside its CAD model. Works Lab, CC BY-SA 4.0, converted to WebP.",
        external=("https://github.com/Works-Lab/oto/blob/main/docs/original-oto.md", "Project archive"),
        credit="https://github.com/Works-Lab/oto/blob/main/LICENSE_NOTES.md",
        sections=[
            ("Working through the mechanisms", [
                "For my mechatronics capstone, I compared belt-driven motion, a rotating drum, and a rack-and-pinion drive. The rack was practical to print in sections and gave the carriage a reliable way to traverse the board, delivering 10 sweeps in under 2 minutes below 60 dB(A).",
            ]),
            ("Getting the carriage to run", [
                "I developed the geometry through CAD and printed prototypes, and integrated the NEMA 17 stepper motor, TMC2209 driver, limit switches, and Arduino Uno homing routine. Wiring, alignment, and pad contact all needed to work together on a $137 BOM.",
            ]),
        ],
        gallery=[
            (("oto--exploded.webp", "Exploded OTO carriage with motor, cleaning pad, and rack geometry", 1200, 881),
             "Exploded carriage assembly. Works Lab, CC BY-SA 4.0, converted to WebP."),
        ],
    ),
    dict(
        slug="grain-scale", name="GRAIN & Scale", category="Embedded & fabrication stack", context="Greyfold",
        description="A 700+ test Rust printer/calibration service paired with an ESP32 Wi-Fi filament scale for shop-floor material tracking.",
        role="Enclosure, electronics, firmware & Rust service", status="Prototype", featured=True,
        media=("grain-scale--enclosure-assembly.webp", "CAD assembly of the GRAIN filament scale enclosure and patterned platform", 1024, 1024),
        caption="CAD model of the platform and enclosure.",
        sections=[
            ("Knowing what’s left on a spool", [
                "I designed a printed enclosure and integrated a load cell, HX711 amplifier, and ESP32 so spool weight can be read over Wi-Fi. The measurement feeds directly into GRAIN and Forge, subtracting empty spool weight automatically.",
            ]),
            ("Getting a reliable reading", [
                "Wi-Fi interrupts interfered with the timing of the amplifier read. I protected the clocked read in firmware and filtered large jumps over consecutive samples before accepting a stable reading.",
            ]),
            ("Local-first printer control", [
                "GRAIN connects local Bambu printers, filament calibration workflows, spool inventory, and MCP tooling in a local Rust service backed by SQLite and over 700 automated tests.",
            ]),
        ],
        gallery=[
            (("grain-printers-live.png", "GRAIN live printer dashboard showing Bambu P1S and A1 Mini status, production library, and print queue", 2880, 1800),
             "Live printer farm and production library in GRAIN."),
            (("grain--printer-ui.png", "Forge live printer status interface showing nozzle, bed, humidity, and filament slots", 2880, 1800),
             "Printer telemetry view in Forge."),
            (("grain--architecture.png", "GRAIN local-first system architecture connecting clients, actions, approvals, calibration, and printers", 3680, 1800),
             "GRAIN system architecture."),
        ],
    ),
    dict(
        slug="apple", name="Interconnect & Reliability", category="Hardware validation", context="Apple",
        description="Automated USB-C connector tensile and shear testing (-42% cycle time), magnet retention, and EVT flex-circuit rework.",
        role="Interconnect Product Design Engineer", status="Completed work", featured=True,
        caption="Validation metrics across Vision Pro, iPhone 15 Pro, and iPad Pro programs.",
        sections=[
            ("Connector testing", [
                "I automated tensile and shear test rigs for USB-C connector development, cutting cycle time by 42%. Mechanical design changes surfaced by the test rig were adopted for iPhone 15 Pro.",
            ]),
            ("Reliability in use", [
                "I led a 50-user Apple Watch magnet-retention study that drove migration to a higher-coercivity alloy with 20% longer retention life.",
            ]),
            ("Repeatable rework", [
                "I authored the flexible-printed-circuit (FPC) rework SOP for engineering validation (EVT) builds, shortening turnaround by 30%, and presented weekly risk reviews across industrial design, electrical engineering, and reliability.",
            ]),
        ],
    ),
    dict(
        slug="mono", name="MONO", category="Product design", context="Greyfold",
        description="A modular growing enclosure developed through parametric CAD, printed prototypes, and press-fit magnet tolerance studies.",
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
        slug="swifty", name="Swifty Fleet & Hatch-Lock", category="Flight hardware", context="Near Space Labs",
        description="Flight-hardware refurbishment across 100+ imaging drones and a printed hatch-lock redesign informed by recurring fracture analysis.",
        role="Troubleshooting, design & refurbishment", status="Fielded hardware", indexed=True,
        media=("hatch-lock--orientation-comparison.svg", "Simplified comparison of layer orientation through the hatch-lock boss", 520, 260),
        caption="Simplified layer-orientation comparison.",
        sections=[
            ("Returning hardware to service", [
                "I inspect and diagnose flight hardware, replace components, and keep 100+ stratospheric imaging drones flight-ready across missions. I also make fixtures and field repair kits when a task needs a repeatable setup.",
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
        slug="hearth", name="Hearth", category="Interface & embedded design", context="Independent project",
        description="A physical ESP32-S3 rotary controller and local Node/SQLite interface for home climate.",
        role="Interface, firmware & integration", status="Prototype", indexed=True,
        media=("hearth--climate-ui.png", "Hearth local climate control interface showing living room target temperature", 1000, 906),
        caption="Hearth local room-control interface.",
        sections=[
            ("Climate controls for a shared home", [
                "I built Hearth around an ESP32-S3 screen and rotary encoder running MicroPython. Turning and pressing the dial gives people a direct way to adjust the room without opening a phone app.",
            ]),
            ("A local interface for rooms and devices", [
                "The Node 22 and SQLite LAN companion brings together rooms, devices, schedules, and sensors so commands land locally and show confirmed device state.",
            ]),
        ],
        gallery=[
            (("hearth--welcome.png", "Hearth onboarding screen with terracotta orb and line mark", 600, 600),
             "Hearth onboarding screen."),
            (("hearth--public-banner.svg", "Hearth wordmark and Powered by Numenant", 1280, 420),
             "Hearth identity."),
        ],
    ),
    dict(
        slug="panelini", name="Panelini", category="macOS utilities", context="Works Lab",
        description="Small Mac menu-bar apps with a shared identity. Lista keeps a checklist close, and Priva hides the display on demand.",
        role="Product identity, interface design & app development", status="In development", indexed=True,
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
        slug="stratus", name="Stratus", category="Operations software", context="Independent tool",
        description="A 5-service operations hub on React and Node for tracking shipments, equipment, maintenance, and schedules.",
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
