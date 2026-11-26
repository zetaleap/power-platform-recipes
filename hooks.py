"""Publish each recipe only after its YouTube video goes public (front matter publish_at)."""
import datetime as dt, re

_published = []


def _front(src):
    m = re.match(r"---\n(.*?)\n---", src, re.S)
    return dict(re.findall(r"^(\w+): (.*)$", m.group(1), re.M)) if m else {}


def on_files(files, config):
    now = dt.datetime.now(dt.timezone.utc)
    _published.clear()
    for f in list(files):
        if not f.src_uri.startswith("recipes/") or not f.src_uri.endswith(".md"):
            continue
        fm = _front(open(f.abs_src_path, encoding="utf-8").read())
        if dt.datetime.fromisoformat(fm["publish_at"]) > now:
            files.remove(f)
        else:
            _published.append((int(fm["recipe"]), fm["title"].strip('"'), f.src_uri[len("recipes/"):-3]))
    _published.sort()
    return files


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != "index.md":
        return markdown
    rows = "\n".join(f"| {n:02d} | [{t.replace(' | Step-by-Step', '')}](recipes/{s}.md) |" for n, t, s in _published)
    return markdown.replace("<!-- RECIPES -->", "| # | Recipe |\n|---|---|\n" + rows + f"\n\n*{len(_published)} recipes published — new ones every day.*")
