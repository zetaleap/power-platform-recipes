"""Static site builder for docs.zetaleap.com — Zetaleap Power Platform Recipes.

Reads recipes/*.md (front matter + Markdown), publishes only recipes whose
publish_at has passed, and writes a modern static site to ./site (run from anywhere).
Usage: python build.py [--all]   (--all = ignore publish_at, local preview)
"""
import datetime as dt
import html
import json
import os
import re
import shutil
import sys

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RECIPES = os.path.join(ROOT, "recipes")
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(ROOT, "site")
BASE = "https://docs.zetaleap.com"
PLAYLIST = "https://www.youtube.com/playlist?list=PLetSwfZE80S8"
SHOW_ALL = "--all" in sys.argv

LOGO = open(os.path.join(ASSETS, "logo.svg"), encoding="utf-8").read()
LOGO = re.sub(r"<svg ", '<svg class="logo" aria-hidden="true" ', LOGO, count=1)

ICON = {
    "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.14v13.72a1 1 0 0 0 1.5.86l11-6.86a1 1 0 0 0 0-1.72l-11-6.86A1 1 0 0 0 8 5.14z"/></svg>',
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.5 3a7.5 7.5 0 0 1 5.96 12.06l4.24 4.23-1.42 1.42-4.23-4.24A7.5 7.5 0 1 1 10.5 3zm0 2a5.5 5.5 0 1 0 0 11 5.5 5.5 0 0 0 0-11z"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.17 5.29 19.88 12l-6.71 6.71-1.42-1.42L16.04 13H4v-2h12.04l-4.29-4.29z"/></svg>',
    "back": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.83 18.71 4.12 12l6.71-6.71 1.42 1.42L7.96 11H20v2H7.96l4.29 4.29z"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 1 0 20 10 10 0 0 1 0-20zm0 2a8 8 0 1 0 0 16 8 8 0 0 0 0-16zm1 3v4.59l3.2 3.2-1.4 1.42L11 12.41V7z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.4V17h16V7.4l-8 5.6zM5.4 7 12 11.6 18.6 7z"/></svg>',
    "yt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8zM10 15V9l5.2 3z"/></svg>',
}


def esc(s):
    return html.escape(s, quote=True)


def front(src):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", src, re.S)
    fm = {}
    for k, v in re.findall(r"^(\w+): (.*)$", m.group(1), re.M):
        v = v.strip()
        fm[k] = json.loads(v) if v.startswith('"') else v
    return fm, src[m.end():]


def load():
    now = dt.datetime.now(dt.timezone.utc)
    items, upcoming = [], []
    for f in sorted(os.listdir(RECIPES)):
        if not f.endswith(".md"):
            continue
        fm, body = front(open(os.path.join(RECIPES, f), encoding="utf-8").read())
        fm["slug"] = f[:-3]
        fm["num"] = int(fm["recipe"])
        fm["title"] = fm["title"].replace(" | Step-by-Step", "")
        fm["when"] = dt.datetime.fromisoformat(fm["publish_at"])
        fm["body"] = body
        (items if SHOW_ALL or fm["when"] <= now else upcoming).append(fm)
    return items, upcoming


def render_body(body):
    body = body.split("## What you'll learn", 1)[1]
    body = "## What you'll learn" + body
    body = body.split("## Need help or a custom solution?")[0]
    h = markdown.markdown(body, extensions=["tables", "fenced_code", "toc", "sane_lists"],
                          extension_configs={"toc": {"permalink": False}})
    # numbered steps -> timeline
    h = re.sub(r'<h3 id="([^"]+)">(\d+)\. (.*?)</h3>',
               r'<h3 class="step" id="\1"><span class="step-n">\2</span><span>\3</span></h3>', h)
    h = h.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    h = re.sub(r'<pre><code class="language-(\w+)">', r'<pre data-lang="\1"><code class="language-\1">', h)
    h = re.sub(r"<pre><code>", '<pre data-lang="text"><code>', h)
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', h)
    return h, toc


def head(title, desc, path, image=None):
    url = BASE + path
    img = image or f"{BASE}/assets/og.jpg"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#070B18">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Sora:wght@600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<div class="bg-glow" aria-hidden="true"></div>
<header class="nav">
  <div class="wrap nav-in">
    <a class="brand" href="/">{LOGO}<span>Zetaleap <b>Recipes</b></span></a>
    <nav class="nav-links">
      <a href="/#recipes">Recipes</a>
      <a href="{PLAYLIST}" target="_blank" rel="noopener">{ICON['yt']}<span>YouTube</span></a>
      <a class="btn btn-sm" href="https://zetaleap.com" target="_blank" rel="noopener">Try Zetaleap</a>
    </nav>
  </div>
</header>
"""


def foot():
    year = dt.date.today().year
    return f"""
<section class="wrap cta">
  <div class="cta-card">
    <div>
      <h2>Need help or a custom solution?</h2>
      <p>The Zetaleap Support Team builds Power Platform automations with you — from a single flow to a full solution.</p>
    </div>
    <div class="cta-actions">
      <a class="btn" href="mailto:support_team@zetaleap.com">{ICON['mail']}<span>support_team@zetaleap.com</span></a>
      <a class="btn btn-ghost" href="https://zetaleap.com" target="_blank" rel="noopener">zetaleap.com</a>
    </div>
  </div>
</section>
<footer class="foot">
  <div class="wrap foot-in">
    <a class="brand" href="/">{LOGO}<span>Zetaleap <b>Recipes</b></span></a>
    <p>© {year} Zetaleap Technology · Power Apps, Power Automate and Microsoft Teams are trademarks of Microsoft.</p>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def card(r):
    return f"""<a class="card" href="/recipes/{r['slug']}/" data-cat="{esc(r['category'])}" data-q="{esc((r['title'] + ' ' + r['description'] + ' ' + r['category']).lower())}">
  <div class="thumb"><img src="/assets/thumbs/{r['num']:02d}.jpg" alt="" loading="lazy" width="640" height="360"><span class="play">{ICON['play']}</span><span class="dur">{r['duration']}</span></div>
  <div class="card-body">
    <div class="meta"><span class="num">#{r['num']:02d}</span><span class="cat">{esc(r['category'])}</span></div>
    <h3>{esc(r['title'].split(' — ')[0])}</h3>
    <p>{esc(r['description'])}</p>
  </div>
</a>"""


def index(items, upcoming):
    cats = sorted({r["category"] for r in items})
    chips = '<button class="chip on" data-cat="all">All</button>' + "".join(
        f'<button class="chip" data-cat="{esc(c)}">{esc(c)}</button>' for c in cats)
    nxt = ""
    if upcoming:
        u = min(upcoming, key=lambda r: r["when"])
        nxt = f'<div class="next"><span class="pulse"></span>Next recipe drops {u["when"].strftime("%d %b, %H:%M")} (UTC+3)</div>'
    cards = "\n".join(card(r) for r in sorted(items, key=lambda r: -r["num"]))
    desc = "Step-by-step Power Apps & Power Automate recipes with ready-made Zetaleap actions — video, flow setup, copy-paste Power Fx formulas. No code."
    return head("Zetaleap Recipes — Power Platform automation, no code", desc, "/") + f"""
<main>
<section class="wrap hero">
  <div class="eyebrow">Power Apps · Power Automate · Zetaleap</div>
  <h1>Power Platform recipes.<br><span class="grad">Zero code.</span></h1>
  <p class="lead">Short videos and exact, copy-paste steps for real business automations — invoices, PDFs, approvals, AI, security and more. Built with ready-made Zetaleap actions.</p>
  <div class="hero-actions">
    <a class="btn" href="#recipes">Browse recipes {ICON['arrow']}</a>
    <a class="btn btn-ghost" href="{PLAYLIST}" target="_blank" rel="noopener">{ICON['yt']}<span>Watch on YouTube</span></a>
  </div>
  <div class="stats">
    <div><b>{len(items)}</b><span>recipes live</span></div>
    <div><b>~90s</b><span>per video</span></div>
    <div><b>0</b><span>lines of code</span></div>
  </div>
  {nxt}
</section>
<section class="wrap" id="recipes">
  <div class="toolbar">
    <label class="search">{ICON['search']}<input id="q" type="search" placeholder="Search recipes — e.g. PDF, IBAN, Teams, JSON" autocomplete="off"></label>
    <div class="chips" role="group" aria-label="Filter by category">{chips}</div>
  </div>
  <div class="grid" id="grid">
{cards}
  </div>
  <p class="empty" id="empty" hidden>No recipes match your search.</p>
</section>
</main>""" + foot()


def page(r, prev, nxt):
    body, toc = render_body(r["body"])
    toc_html = "".join(f'<a href="#{i}">{t}</a>' for i, t in toc)
    pub = r["when"].strftime("%d %b %Y")
    pn = '<nav class="pn">'
    pn += (f'<a class="pn-prev" href="/recipes/{prev["slug"]}/">{ICON["back"]}<span><small>Previous</small>{esc(prev["title"])}</span></a>'
           if prev else "<span></span>")
    pn += (f'<a class="pn-next" href="/recipes/{nxt["slug"]}/"><span><small>Next</small>{esc(nxt["title"])}</span>{ICON["arrow"]}</a>'
           if nxt else "<span></span>")
    pn += "</nav>"
    yt = r["youtube_id"]
    ld = json.dumps({"@context": "https://schema.org", "@type": "HowTo", "name": r["title"], "description": r["description"],
                     "video": {"@type": "VideoObject", "name": r["title"], "description": r["description"],
                               "thumbnailUrl": f"{BASE}/assets/thumbs/{r['num']:02d}.jpg",
                               "uploadDate": r["publish_at"], "embedUrl": f"https://www.youtube-nocookie.com/embed/{yt}"}},
                    ensure_ascii=False)
    return head(f"{r['title']} — Zetaleap Recipes", r["description"], f"/recipes/{r['slug']}/",
                f"{BASE}/assets/thumbs/{r['num']:02d}.jpg") + f"""
<main class="wrap recipe">
  <a class="crumb" href="/#recipes">{ICON['back']}<span>All recipes</span></a>
  <header class="r-head">
    <div class="meta"><span class="num">#{r['num']:02d}</span><span class="cat">{esc(r['category'])}</span><span class="dim">{ICON['clock']}{r['duration']} video</span><span class="dim">Published {pub}</span></div>
    <h1>{esc(r['title'])}</h1>
    <p class="lead">{esc(r['description'])}</p>
  </header>
  <div class="player"><iframe src="https://www.youtube-nocookie.com/embed/{yt}?rel=0" title="{esc(r['title'])}" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen loading="lazy"></iframe></div>
  <div class="r-grid">
    <article class="prose">
{body}
    </article>
    <aside class="side">
      <div class="side-card">
        <div class="side-title">On this page</div>
        <nav class="toc">{toc_html}</nav>
      </div>
      <div class="side-card side-cta">
        <div class="side-title">Get the connector</div>
        <p>All recipes use the Zetaleap connector for Power Automate.</p>
        <a class="btn btn-sm" href="https://zetaleap.com" target="_blank" rel="noopener">Try Zetaleap {ICON['arrow']}</a>
      </div>
    </aside>
  </div>
  {pn}
</main>
<script type="application/ld+json">{ld}</script>""" + foot()


def main():
    items, upcoming = load()
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(ASSETS, os.path.join(OUT, "assets"))
    ordered = sorted(items, key=lambda r: r["num"])
    for i, r in enumerate(ordered):
        d = os.path.join(OUT, "recipes", r["slug"])
        os.makedirs(d)
        prev = ordered[i - 1] if i > 0 else None
        nxt = ordered[i + 1] if i + 1 < len(ordered) else None
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(r, prev, nxt))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index(items, upcoming))
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(
        head("Not found — Zetaleap Recipes", "Page not found", "/404.html") +
        f'<main class="wrap hero"><h1>Not <span class="grad">published</span> yet.</h1><p class="lead">This recipe is not live yet or the link is wrong.</p>'
        f'<div class="hero-actions"><a class="btn" href="/">All recipes {ICON["arrow"]}</a></div></main>' + foot())
    urls = [f"{BASE}/"] + [f"{BASE}/recipes/{r['slug']}/" for r in ordered]
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(OUT, "CNAME"), "w").write("docs.zetaleap.com\n")
    print(f"built {len(items)} recipes, {len(upcoming)} upcoming -> {OUT}")


if __name__ == "__main__":
    main()
