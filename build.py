from hashlib import sha256
from html import escape
from pathlib import Path

from projects import PROJECTS

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
ORIGIN = "https://kadeem.nyc"
EMAIL = "kadeemalexander00@icloud.com"
LINKEDIN = "https://www.linkedin.com/in/kadeemalexander"
GITHUB = "https://github.com/Works-Lab"
ASSET_VERSION = sha256((DIST / "style.css").read_bytes() + (DIST / "site.js").read_bytes()).hexdigest()[:10]
DESCRIPTION = "Selected work by Kadeem Alexander, a mechatronics engineer and designer based in Queens, New York."
PROJECT_SLUGS = " ".join(project["slug"] for project in PROJECTS)

def head(title, description, path, social_image="nashra--quad-exploded.webp", *, extra=None, noindex=False, nofollow=False):
    extra_tags = ""
    if extra:
        version = sha256((DIST / f"{extra}.css").read_bytes() + (DIST / f"{extra}.js").read_bytes()).hexdigest()[:10]
        extra_tags = f'<link rel="stylesheet" href="/{extra}.css?v={version}">\n  <script src="/{extra}.js?v={version}" defer></script>'
    robots_content = "noindex, nofollow" if (noindex and nofollow) else ("noindex" if noindex else "")
    robots = f'<meta name="robots" content="{robots_content}">' if robots_content else ""
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f3f2ed">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="canonical" href="{ORIGIN}{path}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{ORIGIN}/assets/{social_image}">
  <link rel="icon" href="/assets/portfolio-icon.png" type="image/png" sizes="64x64">
  <link rel="stylesheet" href="/style.css?v={ASSET_VERSION}">
  <script src="/site.js?v={ASSET_VERSION}" defer></script>
  {robots}
  {extra_tags}
</head>
<body id="top" data-projects="{PROJECT_SLUGS}">
  <a class="skip" href="#main">Skip to content</a>'''

def header():
    return '''<header class="site-header">
  <div class="wrap header-row">
    <a class="signature" href="/" aria-label="Kadeem Alexander home">
      <img class="signature-mark" src="/assets/portfolio-logo.png" alt="" width="160" height="160">
      <span>Kadeem Alexander</span>
    </a>
    <nav class="site-nav" aria-label="Main navigation">
      <a href="/#work">Work</a>
      <a href="/#about">About</a>
      <a href="/resume.pdf">Resume</a>
      <a href="#contact">Contact</a>
    </nav>
  </div>
</header>'''

def footer():
    return f'''<footer id="contact" class="site-footer">
  <div class="wrap">
    <div class="footer-main">
      <div><p class="mono footer-label">Contact</p><h2>Have a project in mind?</h2></div>
      <a class="button button-light" href="mailto:{EMAIL}">Email me</a>
    </div>
    <div class="footer-base">
      <span>Kadeem Alexander <span class="footer-divider">/</span> Queens, NY</span>
      <nav aria-label="External profiles">
        <a href="{LINKEDIN}">LinkedIn</a>
        <a href="{GITHUB}">Works Lab on GitHub</a>
      </nav>
    </div>
  </div>
</footer>
</body>
</html>'''

def picture(media, *, eager=False, decorative=False):
    filename, alt, width, height = media
    priority = 'fetchpriority="high"' if eager else 'loading="eager"'
    alt_text = "" if decorative else alt
    return f'<img src="/assets/{filename}" alt="{escape(alt_text)}" width="{width}" height="{height}" {priority} decoding="async">'

def plate(project, *, eager=False, decorative=False):
    slug = project["slug"]
    if slug == "sail":
        return '''<div class="sail-plate">
  <div class="plate-top mono"><span>MES &amp; Edge Bridge</span><span>200+ prints / day</span></div>
  <div class="sail-lockup"><img src="/assets/sail-mark.svg" width="60" height="60" alt=""><span>SAIL</span></div>
  <div class="sail-flow mono"><span>Queue</span><span>Plate check</span><span>Inventory</span><span>Assembly</span></div>
</div>'''
    if slug == "apple":
        return '''<div class="apple-plate">
  <div class="plate-top mono"><span>Apple · Interconnect PD</span><span>Vision Pro · iPhone · iPad</span></div>
  <div class="apple-metrics">
    <div><strong>&minus;42%</strong><span class="mono">USB-C test cycle</span></div>
    <div><strong>+20%</strong><span class="mono">Magnet retention</span></div>
    <div><strong>&minus;30%</strong><span class="mono">EVT rework time</span></div>
  </div>
  <div class="apple-spec mono"><span>Automated tensile &amp; shear</span><span>FPC rework SOP</span></div>
</div>'''
    return picture(project["media"], eager=eager, decorative=decorative)

def project_card(project):
    slug = project["slug"]
    return f'''<article class="work-card">
  <a class="work-link" href="/{slug}/">
    <div class="work-media media-{slug}">{plate(project, decorative=False)}</div>
    <div class="work-info">
      <div>
        <p class="mono work-category">{escape(project["category"])}</p>
        <h3>{escape(project["name"])}</h3>
        <p class="work-description">{escape(project["description"])}</p>
      </div>
      <span class="work-open" aria-hidden="true">+</span>
    </div>
  </a>
</article>'''

def render_home():
    project_grid = "".join(project_card(p) for p in PROJECTS if p.get("featured"))
    other_work = "".join(
        f'<li><a href="/{p["slug"]}/"><span>{escape(p["name"])}</span><span class="mono">{escape(p["category"])}</span></a></li>'
        for p in PROJECTS if p.get("indexed")
    )
    nashra = PROJECTS[0]
    content = f'''<main id="main">
  <div class="wrap">
    <section class="hero" aria-labelledby="hero-heading">
      <div class="hero-copy">
        <p class="mono hero-label">Mechatronics engineer <span>/</span> Queens, NY</p>
        <h1 id="hero-heading">I build hardware<br class="hero-break"> and the systems<br class="hero-break"> around it<span>.</span></h1>
        <p class="hero-intro">I’m Kadeem Alexander. I design products, make parts, and build the software that helps people make things.</p>
        <div class="hero-actions">
          <a class="button work-cta" href="#work">Explore my work</a>
          <a class="text-link" href="/resume.pdf">Download resume (PDF)</a>
        </div>
      </div>
      <a class="hero-product" href="/nashra/" aria-label="Explore NASHRA by Greyfold">
        <div class="hero-image">
          {picture(nashra["media"], eager=True)}
          <img class="hero-wordmark" src="/assets/greyfold-brand--wordmark.svg" alt="Greyfold" width="1503" height="420">
          <span class="hero-view mono">Exploded assembly</span>
        </div>
        <div class="hero-caption">
          <span class="caption-main">NASHRA</span>
          <span class="mono">Modular growing system</span>
          <span class="work-open" aria-hidden="true">+</span>
        </div>
      </a>
    </section>
    <section class="selected" id="work" aria-labelledby="work-heading">
      <div class="section-heading">
        <h2 id="work-heading">Selected work</h2>
        <p class="mono">Hardware, software &amp; manufacturing</p>
      </div>
      <div class="work-grid">{project_grid}</div>
      <div class="project-index">
        <h3>More projects</h3>
        <ul>{other_work}</ul>
      </div>
    </section>
    <section id="about" class="about" aria-labelledby="about-heading">
      <h2 id="about-heading">About me</h2>
      <div class="about-copy">
        <p>I’m a mechatronics engineer and industrial designer based in Queens, New York. I build where hardware, manufacturing floors, and embedded software meet.</p>
        <p>At Near Space Labs I run flight-hardware reliability and built SAIL, a full-stack manufacturing execution system driving 200+ prints a day and supporting 100+ stratospheric imaging drones. Before that I spent 3.5 years at Apple, including Interconnect Product Design where I automated USB-C tensile and shear test rigs (cutting cycle time 42%), ran a 50-user magnet-retention study, and authored EVT flex-circuit rework SOPs.</p>
        <p>Through Greyfold I develop modular physical products end to end in Fusion 360 and build123d, alongside GRAIN, a 700+ test Rust fabrication and printer-calibration stack.</p>
      </div>
    </section>
  </div>
</main>'''
    return head("Kadeem Alexander — Mechatronics & Product Design", DESCRIPTION, "/") + header() + content + footer()

def render_case(project, following):
    slug = project["slug"]
    name = escape(project["name"])
    articles = "".join(
        f'<section><h2>{escape(heading)}</h2>' +
        "".join(f"<p>{escape(paragraph)}</p>" for paragraph in paragraphs) + "</section>"
        for heading, paragraphs in project["sections"]
    )
    gallery = "".join(
        f'<figure>{picture(media)}<figcaption class="mono">{escape(caption)}</figcaption></figure>'
        for media, caption in project.get("gallery", ())
    )
    gallery = f'<div class="case-gallery">{gallery}</div>' if gallery else ""
    external = ""
    if "external" in project:
        url, label = project["external"]
        external = f'<a class="text-link" href="{escape(url)}">{escape(label)}</a>'
    credit = ""
    if "credit" in project:
        credit = f' <a href="{escape(project["credit"])}">Image license</a>.'
    hero = ""
    if "caption" in project:
        hero = f'''<figure class="case-figure">
    <div class="case-media media-{slug}">{plate(project, eager=True)}</div>
    <figcaption class="mono">{escape(project["caption"])}{credit}</figcaption>
  </figure>'''
    social_image = project.get("social_image")
    if not social_image:
        media_file = project.get("media", ("",))[0]
        social_image = media_file if media_file.endswith(".webp") else "nashra--quad-exploded.webp"
    return head(f'{project["name"]} — Kadeem Alexander', project["description"], f"/{slug}/", social_image) + header() + f'''
<main id="main" class="wrap case">
  <a class="back mono" href="/#work">All work</a>
  <div class="case-heading">
    <p class="mono case-category">{escape(project["context"])} <span>/</span> {escape(project["category"])}</p>
    <h1>{name}</h1>
    <p>{escape(project["description"])}</p>
  </div>
  {hero}
  <div class="case-story">
    <aside aria-label="Project details">
      <dl>
        <div><dt class="mono">Role</dt><dd>{escape(project["role"])}</dd></div>
        <div><dt class="mono">Context</dt><dd>{escape(project["context"])}</dd></div>
        <div><dt class="mono">Status</dt><dd>{escape(project["status"])}</dd></div>
      </dl>
      {external}
    </aside>
    <article aria-label="Case study">{articles}</article>
  </div>
  {gallery}
  <nav class="case-next" aria-label="Next project">
    <a href="/{following["slug"]}/"><span class="mono">Next project</span><strong>{escape(following["name"])}</strong><span class="work-open" aria-hidden="true">+</span></a>
  </nav>
</main>''' + footer()

def write(path, content):
    filename = DIST / path
    filename.parent.mkdir(parents=True, exist_ok=True)
    filename.write_text("\n".join(line.rstrip() for line in content.splitlines()) + "\n", encoding="utf-8")

def render_somana():
    somana_header = '''<header class="site-header">
  <div class="wrap header-row">
    <a class="signature" href="/" aria-label="Kadeem Alexander home">
      <img class="signature-mark" src="/assets/portfolio-logo.png" alt="" width="160" height="160">
      <span>Kadeem Alexander</span>
    </a>
    <nav class="site-nav" aria-label="Main navigation">
      <a href="/">Portfolio</a>
      <a href="/resume.pdf">Resume</a>
      <a href="#contact">Contact</a>
    </nav>
  </div>
</header>'''
    somana_footer = f'''<footer id="contact" class="site-footer">
  <div class="wrap">
    <div class="footer-main">
      <div><p class="mono footer-label">Follow up</p><h2>Happy to talk through any of this.</h2></div>
      <a class="button button-light" href="mailto:{EMAIL}">Email me</a>
    </div>
    <div class="footer-base">
      <span>Kadeem Alexander <span class="footer-divider">/</span> Queens, NY</span>
      <nav aria-label="Portfolio and profiles">
        <a href="/">Full portfolio</a>
        <a href="/resume.pdf">Resume (PDF)</a>
        <a href="{LINKEDIN}">LinkedIn</a>
        <a href="{GITHUB}">Works Lab on GitHub</a>
      </nav>
    </div>
  </div>
</footer>
</body>
</html>'''
    content = '''<main id="main" class="wrap somana-main">
  <section class="somana-hero somana-reveal" aria-labelledby="somana-heading">
    <p class="mono somana-eyebrow">For Somana <span class="sep">/</span> <span class="nowrap">Dec 8, 2026</span> <span class="sep">/</span> <span class="nowrap">401 Broadway</span></p>
    <h1 id="somana-heading">Thanks for having me by today<span>.</span></h1>
    <div class="somana-lead">
      <p>Walking 401 Broadway with Fenton, Hunter, and Mihir today and digging into the mechanical and testing problems you are working on made the role click a lot faster than a call ever could.</p>
      <p>Instead of just sending a standard thank you note, I put together a rough sketch of how I would ramp up over the first 90 days, along with a few projects that map closest to the fabrication, lab, and hardware reliability work we talked through. Obviously I have not seen the internal bottlenecks up close yet, so take this as a starting point based on today.</p>
    </div>
    <div class="somana-quicklinks">
      <a class="button" href="#ramp">First 90 days</a>
      <a class="text-link" href="#work">Selected work</a>
      <a class="text-link" href="/resume.pdf">Resume (PDF)</a>
      <a class="text-link" href="/">Full portfolio</a>
    </div>
  </section>

  <section id="ramp" class="somana-section somana-reveal d2" aria-labelledby="ramp-heading">
    <div class="somana-section-head">
      <h2 id="ramp-heading">First 90 days</h2>
      <p class="mono">Working hypothesis</p>
    </div>
    <div class="ramp-list">
      <article class="ramp-row">
        <div class="ramp-meta">
          <span class="mono ramp-index">01</span>
          <h3 class="ramp-window">Days 1 to 30</h3>
          <p class="ramp-theme">Learn the bench and take weight off the team.</p>
        </div>
        <ul class="ramp-points">
          <li>Shadow builds, teardowns, print runs, and robot operations to map how parts move from CAD and fabrication through assembly, test, and deployment.</li>
          <li>Keep a lightweight, concrete log of recurring friction (fit tolerances, fixture snags, assembly slowdowns, operator pain points) so tribal knowledge becomes shared notes.</li>
          <li>Take over routine builds, part prep, test setups, and print-farm upkeep early so senior engineers get more uninterrupted time on core R&amp;D.</li>
        </ul>
      </article>
      <article class="ramp-row">
        <div class="ramp-meta">
          <span class="mono ramp-index">02</span>
          <h3 class="ramp-window">Days 31 to 60</h3>
          <p class="ramp-theme">Tighten the build-to-test feedback loop.</p>
        </div>
        <ul class="ramp-points">
          <li>Build assembly jigs, test fixtures, and quick-reference DFM and tolerance notes (materials, inserts and fasteners, post-processing) so parts come off the printers and benches ready to assemble.</li>
          <li>Turn failed runs and bench snags into clear root-cause notes covering stress concentrations, clearances, and routing issues so design revisions converge faster.</li>
          <li>Standardize bring-up, calibration, and robot run checklists so test results stay repeatable from one iteration to the next.</li>
        </ul>
      </article>
      <article class="ramp-row">
        <div class="ramp-meta">
          <span class="mono ramp-index">03</span>
          <h3 class="ramp-window">Days 61 to 90+</h3>
          <p class="ramp-theme">Own a hardware workflow end to end.</p>
        </div>
        <ul class="ramp-points">
          <li>Take primary ownership of a core slice of lab ops, fabrication QA, or field-ready assembly, tracking throughput, yield, and turnaround time.</li>
          <li>Work with engineering and ops to harden enclosures, mounting, cable routing, and serviceability for deployments outside the controlled lab.</li>
          <li>Leave behind clean SOPs, versioned BOM and fabrication notes, and maintained fixtures so the operation scales cleanly as the team and fleet grow.</li>
        </ul>
      </article>
    </div>
  </section>

  <section id="work" class="somana-section somana-reveal d3" aria-labelledby="somana-work-heading">
    <div class="somana-section-head">
      <h2 id="somana-work-heading">Relevant work</h2>
      <p class="mono">Fabrication, testing &amp; mechanical design</p>
    </div>
    <div class="somana-work-grid">
      <article class="somana-card">
        <a class="somana-card-media media-paper" href="/sail/">
          <img src="/assets/forge--spool-weighing.webp" alt="Forge spool weighing screen connected to the Wi-Fi filament scale" width="1500" height="960" loading="eager" decoding="async">
        </a>
        <div class="somana-card-body">
          <span class="mono">Manufacturing ops &amp; embedded</span>
          <h3>SAIL &amp; GRAIN Scale</h3>
          <p>Built a print-floor execution system connecting queues, plate-clear safety checks, part revisions, and stock records, alongside an ESP32 and HX711 Wi-Fi filament scale to make shop-floor iteration trackable.</p>
          <div class="somana-card-links">
            <a href="/sail/">SAIL case study &rarr;</a>
            <a href="/grain-scale/">GRAIN Scale &rarr;</a>
          </div>
        </div>
      </article>

      <article class="somana-card">
        <a class="somana-card-media media-neutral" href="/oto/">
          <img src="/assets/oto--assembled.webp" alt="Assembled motorized OTO whiteboard cleaner prototype beside its CAD model" width="1200" height="505" loading="eager" decoding="async">
        </a>
        <div class="somana-card-body">
          <span class="mono">Mechatronics &amp; field reliability</span>
          <h3>OTO, Swifty Fleet &amp; Apple</h3>
          <p>Hands-on mechanical builds, root-cause failure fixes (like re-orienting a fracturing flight-hardware hatch lock), automated USB-C tensile and shear test rigs at Apple, and a motorized rack-and-pinion mechatronics prototype.</p>
          <div class="somana-card-links">
            <a href="/oto/">OTO &rarr;</a>
            <a href="/swifty/">Swifty &rarr;</a>
            <a href="/apple/">Apple &rarr;</a>
          </div>
        </div>
      </article>

      <article class="somana-card">
        <a class="somana-card-media media-white" href="/varyn/">
          <img src="/assets/varyn-fea--wall-contact-10kg.webp" alt="Displacement and principal stress contours from the Varyn 10 kg wall-contact FEA study" width="1600" height="850" loading="eager" decoding="async">
        </a>
        <div class="somana-card-body">
          <span class="mono">CAD, FEA &amp; additive DFM</span>
          <h3>Varyn &amp; Greyfold Hardware</h3>
          <p>End-to-end physical product design in Fusion 360 and build123d, comparing fixed vs. wall-contact load paths in 10 kg FEA and tuning multi-material FDM clearances, press-fit magnet pockets, and support-free print geometry.</p>
          <div class="somana-card-links">
            <a href="/varyn/">Varyn &amp; FEA &rarr;</a>
            <a href="/mono/">MONO &rarr;</a>
            <a href="/nashra/">NASHRA &rarr;</a>
          </div>
        </div>
      </article>
    </div>
  </section>

  <section id="followup-note" class="somana-note somana-reveal d4" aria-labelledby="followup-heading">
    <p class="mono">One quick note from today</p>
    <h2 id="followup-heading">On threaded inserts in SLA resin</h2>
    <p>That question during the technical review stuck with me on the ride back, so I double-checked the material side. Because cured SLA resin is a thermoset, it will not reflow around heat-set brass inserts the way FDM thermoplastics do. Bonding inserts with epoxy or matching UV resin is common, though bore clearance gets finicky fast: too tight and pressing cracks the brittle part, too loose and alignment drifts. Where geometry allows, designing in captive hex nuts, through-bolts, or tougher engineering resins with controlled bore clearances avoids adhesive variability altogether. Appreciate the push on that one.</p>
  </section>
</main>'''
    return head(
        "Kadeem Alexander for Somana",
        "First 90 days and relevant hardware, manufacturing, and testing work for the Somana team.",
        "/somana/",
        social_image="oto--assembled.webp",
        noindex=True,
        nofollow=True,
    ) + somana_header + content + somana_footer

def render_llms_txt():
    lines = [
        "# Kadeem Alexander",
        "",
        "> Mechatronics engineer and industrial designer based in Queens, NY. Hardware, manufacturing systems, embedded firmware, and operations software.",
        "",
        f"- Website: {ORIGIN}",
        f"- Resume (PDF): {ORIGIN}/resume.pdf",
        f"- Email: {EMAIL}",
        f"- LinkedIn: {LINKEDIN}",
        f"- GitHub: {GITHUB}",
        "",
        "## Projects",
        "",
    ]
    for p in PROJECTS:
        lines.append(f'- [{p["name"]}]({ORIGIN}/{p["slug"]}/) ({p["context"]} / {p["category"]}): {p["description"]}')
    return "\n".join(lines) + "\n"

def main():
    write("index.html", render_home())
    write("somana/index.html", render_somana())
    for index, project in enumerate(PROJECTS):
        following = PROJECTS[(index + 1) % len(PROJECTS)]
        write(f'{project["slug"]}/index.html', render_case(project, following))
    write("404.html", head("Page not found — Kadeem Alexander", DESCRIPTION, "/404.html") + header() +
          '<main id="main" class="wrap not-found"><h1>Page not found.</h1><a class="button" href="/">Return to the portfolio</a></main>' + footer())
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /somana/\nSitemap: {ORIGIN}/sitemap.xml\n")
    write("llms.txt", render_llms_txt())
    urls = ["/"] + [f'/{project["slug"]}/' for project in PROJECTS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{ORIGIN}{path}</loc></url>\n" for path in urls) + "</urlset>\n")
    print(f"Built the portfolio, /somana, {len(PROJECTS)} case studies, llms.txt, and a 404 page.")

if __name__ == "__main__":
    main()
