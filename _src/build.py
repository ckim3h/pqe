"""Build the lab website (Photonic and Quantum Engineering Group, formerly OEN Lab).

Usage:  python3 _src/build.py
Reads _src/templates, _src/pages, _src/notes and _src/data, and writes the
finished .html files to the repository root (which GitHub Pages serves).
"""
import os, re, yaml, hashlib, json, html as _html
from jinja2 import Environment, FileSystemLoader

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
KO = "서울대학교 광자·양자 공학 연구실"

NAV = [
    ("./", "Welcome", "home"),
    ("research.html", "Research", "research"),
    ("people.html", "People", "people"),
    ("journals.html", "Publications", "pubs"),
    ("photos.html", "Photos", "photos"),
    ("notes.html", "Lecture Notes", "notes"),
]

PAGES = {
    # file: (nav key, <title>, meta description)
    "index.html": ("home", f"Photonic and Quantum Engineering Group, SNU {KO}",
                   "Photonic and Quantum Engineering Group at Seoul National University, led by Prof. Changsoon Kim: integrated photonics for trapped-ion quantum computers, chiral optoelectronics by AI inverse design, OLEDs and perovskite LEDs. 김창순 교수 연구실."),
    "research.html": ("research", f"Research | {KO}",
                      "Research at the Photonic and Quantum Engineering Group, SNU: AI-based inverse design, integrated optics for trapped-ion quantum computers (이온트랩 양자컴퓨터), chiral optoelectronics (카이랄 광전자소자), organic and perovskite LEDs and solar cells."),
    "people.html": ("people", f"김창순 Changsoon Kim | {KO}",
                    "Prof. Changsoon Kim (김창순), students and alumni of the Photonic and Quantum Engineering Group, Seoul National University."),
    "journals.html": ("pubs", f"Publications | {KO}",
                      "Journal publications of the Photonic and Quantum Engineering Group, Seoul National University: chiral photodetectors, circularly polarized OLEDs, ion-trap photonics, perovskite and organic optoelectronics."),
    "conferences.html": ("pubs", f"Conference presentations | {KO}",
                         "Recent conference presentations of the Photonic and Quantum Engineering Group, Seoul National University."),
    "photos.html": ("photos", f"Photos & News | {KO}", "Photos and news of the Photonic and Quantum Engineering Group, Seoul National University."),
    "notes.html": ("notes", f"Lecture Notes | {KO}",
                   "Lecture notes by Prof. Changsoon Kim: electromagnetism and introduction to nanoscience (전자기학, 나노과학기술입문)."),
}

SLIDES = [
    ("slide-1.webp", "Inverse design methods: evolutionary search and topology optimization"),
    ("slide-2.webp", "Duality between electric and magnetic dipoles"),
    ("slide-3.webp", "Students running simulations in the lab"),
    ("slide-4.webp", "Optical measurement setup in the lab"),
    ("slide-5.webp", "Electron micrograph of a nanostructure and a device in a measurement holder"),
    ("slide-6.webp", "Measuring a light-emitting device in the lab"),
    ("slide-7.webp", "Simulated field distributions for ideal and realistic chiral device geometries"),
]


def load(name):
    with open(os.path.join(SRC, "data", name), encoding="utf-8") as f:
        return yaml.safe_load(f)


def bold_pi(s):
    return re.sub(r"Changsoon Kim", "<strong>Changsoon Kim</strong>", s)


env = Environment(loader=FileSystemLoader([os.path.join(SRC, "templates"), os.path.join(SRC, "pages"), os.path.join(SRC, "notes")]),
                  autoescape=False, trim_blocks=True, lstrip_blocks=True)
env.filters["bold_pi"] = bold_pi

journals = load("journals.yaml")
# Version tag for site.css so browsers and caches fetch the new file after every change
with open(os.path.join(OUT, "assets", "css", "site.css"), "rb") as f:
    CSS_VER = hashlib.md5(f.read()).hexdigest()[:8]
with open(os.path.join(OUT, "assets", "js", "fig-size.js"), "rb") as f:
    JS_VER = hashlib.md5(f.read()).hexdigest()[:8]
# Per-figure heights for the Publications page (px). Edited with journals.html?size, see README.
_fs = os.path.join(OUT, "assets", "data", "fig-sizes.json")
FIG_SIZES = json.load(open(_fs, encoding="utf-8")) if os.path.exists(_fs) else {}

# Site address: used for canonical links and sitemap.xml
SITE_URL = "https://pqe.snu.ac.kr/"
def canon(fname):
    return SITE_URL + ("" if fname == "index.html" else fname[:-5] if fname.endswith(".html") else fname)

ctx = dict(
    fig_sizes=FIG_SIZES,
    nav=NAV, root="", css_ver=CSS_VER, js_ver=JS_VER, slides=SLIDES, people=load("people.yaml"), conferences=load("conferences.yaml"),
    journals_main=[p for p in journals if p.get("group", "main") == "main"],
    journals_prior=[p for p in journals if p.get("group") == "prior"],
)


def clean_links(html):
    # Internal links without ".html": research.html -> research, index.html -> ./
    # (GitHub Pages serves /research from research.html)
    def r(m):
        name = m.group(2)
        return m.group(1) + ("./" if name == "index" else name)
    return re.sub(r'(href="|url=)([\w-]+)\.html(?=[#"])', r, html)


def write(fname, html):
    if fname.endswith(".html"):
        html = clean_links(html)
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname)


for fname, (key, title, desc) in PAGES.items():
    write(fname, env.get_template(fname).render(ctx, active=key, title=title, description=desc, canonical=canon(fname)))

# Code blocks written as <pre><code class="language-xxx">...</code></pre> get syntax colors
# (Pygments, done at build time) plus a header with the language name and a copy button.
def highlight_code(page):
    from pygments import highlight
    from pygments.lexers import get_lexer_by_name
    from pygments.formatters import HtmlFormatter
    def repl(m):
        lang, src = m.group(1), _html.unescape(m.group(2))
        body = highlight(src, get_lexer_by_name(lang), HtmlFormatter(nowrap=True)).rstrip("\n")
        return ('<div class="codeblock"><div class="code-head"><span>' + lang + '</span>'
                '<button type="button" class="code-copy" aria-label="Copy code" title="Copy">'
                '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
                '<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg></button></div>'
                '<pre><code class="hl">' + body + '</code></pre></div>')
    return re.sub(r'<pre><code class="language-([\w+-]+)">(.*?)</code></pre>', repl, page, flags=re.S)

# Lecture note pages: _src/notes/<name>.html, first line "{# title: ... #}"
notes_dir = os.path.join(SRC, "notes")
if os.path.isdir(notes_dir):
    for fname in sorted(os.listdir(notes_dir)):
        if not fname.endswith(".html") or fname.startswith("_"):
            continue
        with open(os.path.join(notes_dir, fname), encoding="utf-8") as f:
            first = f.readline()
        m = re.search(r"title:\s*(.+?)\s*#\}", first)
        t = m.group(1) if m else fname
        html = env.get_template(fname).render(ctx, active="notes", title=f"{t} | {KO}",
                                              description=f"Lecture note by Prof. Changsoon Kim: {t}",
                                              canonical=canon(fname))
        # Note figures get a size key (file name) so fig-sizes.json can set their width
        def _fig(m):
            name = m.group(1)
            w = FIG_SIZES.get(name)
            style = f' style="width: {w}px"' if w else ''
            return f'<img data-fig="{name}" data-fig-dim="w"{style} src="assets/notes/{name}"'
        html = re.sub(r'<img src="assets/notes/([^"]+)"', _fig, html)
        html = highlight_code(html)
        write(fname, html)

# Old Wix address /publications keeps working
write("publications.html", '<!doctype html><meta charset="utf-8"><title>Publications</title>'
      '<meta http-equiv="refresh" content="0; url=journals.html"><link rel="canonical" href="' + canon("journals.html") + '">'
      '<a href="journals.html">Publications</a>')

# The Contact page was retired; old links go to People
write("contact.html", '<!doctype html><meta charset="utf-8"><title>People</title>'
      '<meta http-equiv="refresh" content="0; url=people.html"><link rel="canonical" href="' + canon("people.html") + '">'
      '<a href="people.html">People</a>')

# sitemap.xml for Google Search Console (redirect stubs are left out).
_pages = [p for p in PAGES] + ([f for f in sorted(os.listdir(notes_dir))
          if f.endswith(".html") and not f.startswith("_")] if os.path.isdir(notes_dir) else [])
_urls = "".join(f"  <url><loc>{canon(p)}</loc></url>\n" for p in _pages)
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + _urls + '</urlset>\n')
