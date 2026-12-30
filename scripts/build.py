"""Render the static project index. Run from anywhere with Python 3."""
from html import escape
import json
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "docs"
projects = json.loads((SITE / "projects.json").read_text(encoding="utf8"))
icons = {
    "workflow":"M4 3h6v6H4zM14 15h6v6h-6zM7 9v5q0 4 4 4h3M10 6h6q2 0 2 2v3m-3-3 3 3 3-3",
    "layers":"M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5",
    "chart":"M3 19V9m6 10V4m6 15v-7m6 7V6",
    "recycle":"M8 7l2.5-4a1.8 1.8 0 0 1 3 0L17 9m-4-1 4 1 1-4M5 11l-3 5a2 2 0 0 0 2 3h5M1 12l4-1 1 4m13-3 3 5q1 2-2 2h-6m3-3-3 3 3 3",
    "bag":"M4 7h16l1 14H3zM8 10V6a4 4 0 0 1 8 0v4",
    "bolt":"M14 2 4 14h7l-1 8 10-12h-7z",
    "play":"M10 4a7 7 0 1 0 .01 0M8.5 8l4.5 3-4.5 3zM15 16l6 6",
    "wave":"M2 10v4m4-8v12m4-15v18m4-14v10m4-12v14m4-10v6",
    "doc":"M5 2h9l5 5v15H5zM14 2v6h5M9 12h6m-6 5h5",
    "shield":"M12 2c-2 2-5 3-9 4 0 10 5 14 9 16 4-2 9-6 9-16-4-1-7-2-9-4zM8 12l3 3 5-6",
    "fork":"M9 2h6v5H9zM2 16h6v5H2zm14 0h6v5h-6zM12 7v5m-7 4v-4h14v4",
    "pen":"M3 21l1-5L17 3q1-1 2 0l2 2q1 1 0 2L8 20zM14 6l4 4M13 21h8",
}
allowed = {"github.com","mlstudy.purpleindustries.us","purpleindustries.us","new-recycling.com","lavendergradient.com"}
categories = ["All projects","AI tools","Automation","Websites","Learning"]
cards = []
rows = []
seen = set()
for item in projects:
    url = urlsplit(item["url"])
    if url.scheme != "https" or url.netloc not in allowed or url.query or url.fragment:
        raise ValueError("Review project destination")
    if url.netloc == "github.com" and not url.path.startswith("/PurpleIndustriesAI/"):
        raise ValueError("Review code ownership")
    slug = "project-" + re.sub(r"[^a-z0-9]+","-",item["title"].lower())
    if {slug,item["url"],item["id"]} & seen or item["category"] not in categories[1:]:
        raise ValueError("Check duplicate or uncategorized project")
    seen.update([slug,item["url"],item["id"]])
    tags = "".join(f"<span>{escape(t)}</span>" for t in item["tags"])
    path = icons[item["icon"]]
    rows.append(f'| {item["id"]} | [{item["title"]}]({item["url"]}) | {item["category"]} | {item["kind"]} | {", ".join(item["tags"])} |')
    record = {k:escape(v) for k,v in item.items() if isinstance(v,str)}
    cards.append(f"""
        <a class="card" id="{slug}" data-id="{record['id']}" data-category="{record['category']}" href="{record['url']}">
          <div class="cardtop">
            <svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><path d="{path}"/></svg>
            <span class="kind">{record['kind']}</span>
            <svg class="ext" aria-hidden="true"><use href="#external"/></svg>
          </div>
          <h3>{record['title']}</h3>
          <p>{record['description']}</p>
          <div class="tags">{tags}</div>
        </a>""")
filters = "".join(f'<button type="button" aria-pressed="{str(i==0).lower()}">{name}</button>' for i,name in enumerate(categories))
html = (ROOT/"scripts/home.html").read_text(encoding="utf8")
html = html.replace("@@count@@",str(len(cards))).replace("@@cards@@","".join(cards)).replace("@@filters@@",filters)
for asset in ["assets/site.css","assets/site.js"]:
    version = sha256((SITE/asset).read_bytes()).hexdigest()[:10]
    html = html.replace(f'"{asset}"',f'"{asset}?v={version}"')
(SITE/"index.html").write_text(html,encoding="utf8")
(ROOT/"INDEX.md").write_text("# Project index\n\n| ID | Project | Category | Format | Tags |\n| --- | --- | --- | --- | --- |\n"+"\n".join(rows)+"\n",encoding="utf8")
