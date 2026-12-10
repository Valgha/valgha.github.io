"""Builds the static portfolio. Run from the repo root:

    $env:PORTFOLIO_EMAIL = "<your contact email>"; python _build/build.py

The contact email is read from the PORTFOLIO_EMAIL environment variable so it isn't stored in this script.
Jekyll (GitHub Pages) ignores folders starting with "_", so this folder is never published.
Edit content here, rebuild, commit the generated HTML.
"""
import json
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
import diagrams as D  # noqa: E402
from content import CASES, OTHER  # noqa: E402

SITE = "https://valgha.github.io"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = date.today().isoformat()
import hashlib  # noqa: E402
with open(os.path.join(ROOT, "assets", "site.css"), "rb") as _f:
    CSS_V = hashlib.md5(_f.read()).hexdigest()[:8]
NAME = "Vishal Khatawate"
EMAIL = os.environ.get("PORTFOLIO_EMAIL", "").strip()
if not EMAIL:
    print("WARNING: PORTFOLIO_EMAIL is not set; building with a placeholder contact address.")
    EMAIL = "email-not-set@example.invalid"
LINKEDIN = "https://www.linkedin.com/in/vishal-khatawate/"
GITHUB = "https://github.com/Valgha"
RESUME = "/Vishal_Khatawate_Resume.pdf"

ICON = {
    "dl": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3v12m0 0-5-5m5 5 5-5M4 21h16"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 7 10 7 10-7"/></svg>',
    "in": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/></svg>',
    "gh": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/></svg>',
}

THEME_JS = """<script>(function(){try{var t=localStorage.getItem('vk-theme');if(t!=='light'&&t!=='dark'){t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>"""
TOGGLE_JS = """<script>document.getElementById('themeBtn').addEventListener('click',function(){var r=document.documentElement,n=r.getAttribute('data-theme')==='dark'?'light':'dark';r.setAttribute('data-theme',n);try{localStorage.setItem('vk-theme',n);}catch(e){}});</script>"""

PERSON_ID = f"{SITE}/#person"


def person():
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": NAME,
        "givenName": "Vishal",
        "familyName": "Khatawate",
        "url": f"{SITE}/",
        "image": f"{SITE}/og-image.png",
        "jobTitle": "AI/ML Engineer · Forward Deployed Engineer",
        "description": "AI/ML Engineer with 3+ years shipping production LLM agents, RAG, vector search and voice AI end to end.",
        "email": f"mailto:{EMAIL}",
        "address": {"@type": "PostalAddress", "addressLocality": "Bengaluru", "addressRegion": "Karnataka", "addressCountry": "IN"},
        "worksFor": {"@type": "Organization", "name": "Bespoke Technology"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Visvesvaraya Technological University"},
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "name": "Microsoft Azure AI Fundamentals: Document Intelligence & Knowledge Mining", "recognizedBy": {"@type": "Organization", "name": "Microsoft"}},
            {"@type": "EducationalOccupationalCredential", "name": "Google Cloud Ready Facilitator (15 skill badges)", "recognizedBy": {"@type": "Organization", "name": "Google Cloud"}},
        ],
        "knowsAbout": ["Large Language Models", "AI Agents", "Retrieval-Augmented Generation", "LangGraph", "LangChain", "Vector Search",
                       "Voice AI", "LLM Evaluation", "Natural Language Processing", "Computer Vision", "PyTorch", "FastAPI", "Python", "TypeScript", "AWS"],
        "knowsLanguage": ["English", "Hindi", "Kannada"],
        "sameAs": [LINKEDIN, GITHUB],
    }


def page(path, title, description, body, *, jsonld, current=None, og_type="website"):
    url = f"{SITE}{path}"
    ld = json.dumps({"@context": "https://schema.org", "@graph": jsonld}, ensure_ascii=False, indent=1)
    nav_items = [("/#work", "Work", "work"), ("/#experience", "Experience", "experience"), ("/#about", "About", "about")]
    nav = "".join(
        f'<a href="{h}" class="hide-sm"{" aria-current=page" if current == k else ""}>{t}</a>' for h, t, k in nav_items
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="author" content="{NAME}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}: AI/ML Engineer and Forward Deployed Engineer">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<meta name="theme-color" content="#fbfbf9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f1013" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="me" href="{LINKEDIN}">
<link rel="me" href="{GITHUB}">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
{THEME_JS}
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="/">{NAME} <span>· AI/ML Engineer</span></a>
    <nav class="nav" aria-label="Main">
      {nav}
      <a class="resume" href="{RESUME}" target="_blank" rel="noopener">Resume</a>
      <button class="theme-btn" id="themeBtn" type="button" aria-label="Switch light or dark theme">
        <svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        <svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>
      </button>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <span>© {date.today().year} {NAME} · Bengaluru, India</span>
    <span><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}" rel="noopener">LinkedIn</a> · <a href="{GITHUB}" rel="noopener">GitHub</a></span>
  </div>
</footer>
{TOGGLE_JS}
</body>
</html>
"""


def write(rel, html):
    full = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def link(label, href):
    ext = href.startswith("http")
    return f'<a href="{href}"{" target=_blank rel=noopener" if ext else ""}>{label}{" ↗" if ext else ""}</a>'


def card(c, featured=False):
    badge = f'<span class="badge {c["badge"][0]}">{c["badge"][1]}</span>' if c["badge"] else ""
    links = [link("Read case study →", f'/work/{c["slug"]}/')] + [link(l, h) for l, h in c["links"]]
    wake = '<span class="muted">demo wakes in ~30–60 s</span>' if c["slug"] in ("llm-gateway", "ragbench") else ""
    tags = "".join(f"<li>{t}</li>" for t in c["tags"])
    return f"""<article class="card{" featured" if featured else ""}">
  <div class="card-top"><span class="kind">{c["kind"]}</span>{badge}</div>
  <h3><a href="/work/{c["slug"]}/">{c["name"]}</a></h3>
  <p>{c["one"]}</p>
  <div class="metric"><b>{c["metric"][0]}</b><span>{c["metric"][1]}</span></div>
  <ul class="tags">{tags}</ul>
  <div class="card-links">{"".join(links)}{wake}</div>
</article>"""


def build_home():
    cards = "\n".join(card(c, featured=(i == 0)) for i, c in enumerate(CASES))
    other = "\n".join(
        f'<li><b>{n}</b><span>{d}</span><span class="links">{"".join(link(l, h) for l, h in ls)}</span></li>' for n, d, ls in OTHER
    )
    with open(os.path.join(os.path.dirname(__file__), "home.html"), encoding="utf-8") as f:
        tpl = f.read()
    body = (tpl.replace("{{CARDS}}", cards).replace("{{OTHER}}", other).replace("{{EMAIL}}", EMAIL)
            .replace("{{RESUME}}", RESUME).replace("{{LINKEDIN}}", LINKEDIN).replace("{{GITHUB}}", GITHUB).replace("{{NAME}}", NAME))
    for k, v in ICON.items():
        body = body.replace("{{ICON_" + k + "}}", v)
    ld = [
        {"@type": "ProfilePage", "@id": f"{SITE}/#profile", "url": f"{SITE}/", "name": f"{NAME}: AI/ML Engineer", "inLanguage": "en",
         "dateModified": TODAY, "mainEntity": {"@id": PERSON_ID}},
        person(),
        {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": NAME, "publisher": {"@id": PERSON_ID}},
    ]
    write("index.html", page(
        "/", f"{NAME}: AI/ML Engineer · Forward Deployed Engineer (LLM agents, RAG, voice AI)",
        f"{NAME} is an AI/ML Engineer and Forward Deployed Engineer in Bengaluru with 3+ years shipping production LLM agents, RAG, vector search and voice AI. Case studies with architecture and benchmarks.",
        body, jsonld=ld, og_type="profile"))


def build_case(i, c):
    prev_c = CASES[i - 1] if i > 0 else None
    next_c = CASES[i + 1] if i + 1 < len(CASES) else None
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["meta"])
    btns = "".join(
        f'<a class="btn{" btn-primary" if j == 0 else ""}" href="{h}" target="_blank" rel="noopener">{ICON["gh"] if l == "Code" else ""}{l} ↗</a>'
        for j, (l, h) in enumerate(c["links"])
    )
    nav_prev = f'<a href="/work/{prev_c["slug"]}/">← {prev_c["short"]}</a>' if prev_c else '<a href="/#work">← All work</a>'
    nav_next = f'<a href="/work/{next_c["slug"]}/">{next_c["short"]} →</a>' if next_c else '<a href="/#work">All work →</a>'
    diagram = getattr(D, c["diagram"])()
    body_html = c["body"]
    for key, fn in (("{{BARS}}", "voiceforge_bars"),):
        if key in body_html:
            body_html = body_html.replace(key, getattr(D, fn)())
    body = f"""
<div class="container">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/#work">Work</a> / {c["short"]}</nav>
  <header class="cs-head">
    <p class="eyebrow">{c["kind"]}</p>
    <h1>{c["name"]}</h1>
    <p class="lede">{c["one"]}</p>
    {f'<div class="btn-row" style="margin-top:20px">{btns}</div>' if btns else ""}
    <dl class="meta">{meta}</dl>
    <p class="source" style="margin-top:12px">{c["note"]}</p>
  </header>
  <figure class="diagram">{diagram}<figcaption>{c["caption"]}</figcaption></figure>
  <article class="prose">
{body_html}
  </article>
  <nav class="next" aria-label="More case studies">{nav_prev}{nav_next}</nav>
</div>
"""
    url = f"{SITE}/work/{c['slug']}/"
    work = {"@type": "SoftwareSourceCode" if c["links"] else "CreativeWork", "@id": url + "#work", "name": c["name"], "description": c["one"],
            "url": url, "author": {"@id": PERSON_ID}, "keywords": ", ".join(c["tags"])}
    code = [h for l, h in c["links"] if l == "Code"]
    if code:
        work["codeRepository"] = code[0]
        work["programmingLanguage"] = "Python"
    p = person()
    ld = [
        {"@type": "WebPage", "@id": url, "url": url, "name": f"{c['name']}: case study", "isPartOf": {"@id": f"{SITE}/#website"},
         "about": {"@id": url + "#work"}, "author": {"@id": PERSON_ID}, "dateModified": TODAY},
        work,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Work", "item": f"{SITE}/#work"},
            {"@type": "ListItem", "position": 3, "name": c["short"], "item": url}]},
        {k: v for k, v in p.items() if k in ("@type", "@id", "name", "url", "sameAs", "jobTitle")},
    ]
    desc = c["one"] if len(c["one"]) <= 160 else c["one"][:157].rsplit(" ", 1)[0] + "…"
    write(f"work/{c['slug']}/index.html", page(
        f"/work/{c['slug']}/", f"{c['name']}: case study · {NAME}", desc, body, jsonld=ld, current="work", og_type="article"))


def build_404():
    with open(os.path.join(os.path.dirname(__file__), "404.html"), encoding="utf-8") as f:
        write("404.html", f.read().replace("{{THEME_JS}}", THEME_JS).replace("{{CSS_V}}", CSS_V))


def build_sitemap():
    urls = [("/", "1.0")] + [(f"/work/{c['slug']}/", "0.8") for c in CASES]
    items = "\n".join(
        f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{p}</priority>\n  </url>" for u, p in urls
    )
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    build_home()
    for i, c in enumerate(CASES):
        build_case(i, c)
    build_404()
    build_sitemap()
    print("built: index.html,", ", ".join(f"work/{c['slug']}/" for c in CASES), ", 404.html, sitemap.xml, robots.txt")
