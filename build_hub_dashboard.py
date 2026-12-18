"""Generate index.html, the hub's catalogue page, from the "Catalogue par Domaine" tables of README.md.

Run after any README update: python build_hub_dashboard.py
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
README_PATH = ROOT / "README.md"
OUTPUT_PATH = ROOT / "index.html"
REPO_URL = "https://github.com/elm-as"
DOMAIN_COLORS = ("#3B82F6", "#A855F7", "#F97316", "#F43F5E", "#22C55E", "#06B6D4", "#F59E0B", "#94A3B8", "#10B981")


def _clean_cell(cell: str) -> str:
    """Plain text of a markdown table cell (bold, code and links removed)."""
    cell = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", cell)
    return cell.replace("**", "").replace("`", "").strip()


def parse_catalogue(readme: str) -> list[dict]:
    """Domains with their projects, read from the catalogue section of the README."""
    start = readme.index("## Catalogue par Domaine")
    section = readme[start:readme.index("\n## ", start + 10)]
    domains = []
    for block in re.split(r"^### ", section, flags=re.M)[1:]:
        title, _, body = block.partition("\n")
        rows = [line for line in body.splitlines() if re.match(r"^\| \d+ \|", line)]
        projects = []
        for line in rows:
            cells = [_clean_cell(c) for c in line.strip().strip("|").split("|")]
            anchor = re.search(r"\]\(#([^)]+)\)", line)
            projects.append({"anchor": anchor.group(1) if anchor else "", "number": int(cells[0]), "code": cells[1], "field": cells[2], "data": cells[3],
                             "models": cells[4], "result": cells[5], "conclusion": cells[6]})
        description = next((l.strip() for l in body.splitlines() if l.strip() and not l.startswith("|")), "")
        domains.append({"title": title.strip(), "description": description, "projects": projects})
    return domains


def render_page(domains: list[dict]) -> str:
    """Full HTML page; projects are embedded as JSON and rendered client-side with search and domain filters."""
    for domain, color in zip(domains, DOMAIN_COLORS):
        domain["color"] = color
    total = sum(len(d["projects"]) for d in domains)
    data = json.dumps(domains, ensure_ascii=False).replace("</", "<\\/")
    return TEMPLATE.replace("__TOTAL__", str(total)).replace("__DOMAINS__", str(len(domains))) \
                   .replace("__DATA__", data).replace("__REPO__", html.escape(REPO_URL))


TEMPLATE = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ElmasCore, Data Science Hub</title>
<style>
:root{--bg:#080C14;--surface:#0E1524;--surface2:#141E33;--border:#1E293B;--text:#E2E8F0;--muted:#94A3B8;--accent:#06B6D4}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,"Segoe UI",sans-serif;line-height:1.5}
header{border-bottom:1px solid var(--border);background:var(--surface);position:sticky;top:0;z-index:10}
.wrap{max-width:1200px;margin:auto;padding:0 20px}
.top{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;padding:14px 0}
.brand{display:flex;gap:12px;align-items:center}
.logo{width:36px;height:36px;border-radius:8px;background:linear-gradient(135deg,#06B6D4,#2563EB);display:grid;place-items:center;font-weight:800;color:#0F172A}
h1{font-size:16px;margin:0} .sub{font-size:12px;color:var(--muted);font-family:ui-monospace,monospace}
a{color:#38BDF8;text-decoration:none} a:hover{text-decoration:underline}
.btn{border:1px solid var(--border);background:var(--surface2);color:var(--text);padding:6px 12px;border-radius:6px;font-size:13px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:24px 0}
.stat{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:14px}
.stat b{display:block;font-size:24px;font-variant-numeric:tabular-nums} .stat span{font-size:12px;color:var(--muted)}
.controls{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:20px}
input[type=search]{flex:1 1 260px;background:var(--surface);border:1px solid var(--border);color:var(--text);padding:9px 12px;border-radius:8px;font-size:14px}
.chip{border:1px solid var(--border);background:var(--surface);color:var(--muted);padding:5px 11px;border-radius:999px;font-size:12px;cursor:pointer}
.chip.on{color:#fff;border-color:var(--c)} .chip i{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--c);margin-right:6px}
h2{font-size:17px;margin:28px 0 4px;display:flex;align-items:center;gap:8px} h2 small{color:var(--muted);font-weight:400}
.desc{color:var(--muted);font-size:13px;margin:0 0 12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:12px}
.card{background:var(--surface);border:1px solid var(--border);border-left:3px solid var(--c);border-radius:10px;padding:14px;display:flex;flex-direction:column;gap:8px}
.card .head{display:flex;justify-content:space-between;gap:8px;align-items:baseline}
.code{font-family:ui-monospace,monospace;font-weight:700;font-size:15px} .num{color:var(--muted);font-size:12px}
.field{font-size:12px;color:var(--muted)} .result{font-family:ui-monospace,monospace;font-size:13px;color:#F8FAFC;background:var(--surface2);padding:6px 8px;border-radius:6px}
.concl{font-size:13px;color:#CBD5E1} .meta{font-size:12px;color:var(--muted)}
.links{display:flex;gap:12px;font-size:12px;margin-top:auto}
.empty{color:var(--muted);padding:40px 0;text-align:center}
footer{border-top:1px solid var(--border);margin-top:40px;padding:20px 0;color:var(--muted);font-size:12px;text-align:center}
</style>
</head>
<body>
<header><div class="wrap top">
  <div class="brand"><div class="logo">E</div><div><h1>ElmasCore DataScience Hub</h1>
  <div class="sub">From Data to Systems · __TOTAL__ systèmes · __DOMAINS__ domaines</div></div></div>
  <a class="btn" href="__REPO__/DataScience" target="_blank" rel="noopener">Dépôt GitHub</a>
</div></header>
<main class="wrap">
  <div class="stats" id="stats"></div>
  <div class="controls">
    <input type="search" id="q" placeholder="Rechercher un code, une méthode, un domaine..." aria-label="Rechercher">
  </div>
  <div class="controls" id="chips"></div>
  <div id="list"></div>
</main>
<footer>Page générée depuis README.md par build_hub_dashboard.py · elm-as</footer>
<script>
const DOMAINS = __DATA__;
const REPO = "__REPO__";
const active = new Set(DOMAINS.map(d => d.title));
const esc = s => s.replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

document.getElementById("stats").innerHTML = DOMAINS.map(d =>
  `<div class="stat" style="border-top:3px solid ${d.color}"><b>${d.projects.length}</b><span>${esc(d.title)}</span></div>`).join("");

const chips = document.getElementById("chips");
chips.innerHTML = DOMAINS.map((d, i) =>
  `<button class="chip on" data-i="${i}" style="--c:${d.color}"><i></i>${esc(d.title)}</button>`).join("");
chips.addEventListener("click", e => {
  const b = e.target.closest(".chip"); if (!b) return;
  const t = DOMAINS[b.dataset.i].title;
  active.has(t) ? active.delete(t) : active.add(t);
  b.classList.toggle("on"); render();
});
document.getElementById("q").addEventListener("input", render);

function card(p, color) {
  return `<article class="card" style="--c:${color}">
    <div class="head"><span class="code">${esc(p.code)}</span><span class="num">#${p.number}</span></div>
    <div class="field">${esc(p.field)} · ${esc(p.data)}</div>
    <div class="result">${esc(p.result)}</div>
    <div class="concl">${esc(p.conclusion)}</div>
    <div class="meta">${esc(p.models)}</div>
    <div class="links"><a href="${REPO}/${esc(p.code)}" target="_blank" rel="noopener">Dépôt</a>
    <a href="${REPO}/DataScience#${p.anchor}" target="_blank" rel="noopener">Monographie (README)</a></div>
  </article>`;
}

function render() {
  const q = document.getElementById("q").value.trim().toLowerCase();
  const html = DOMAINS.filter(d => active.has(d.title)).map(d => {
    const ps = d.projects.filter(p => !q || [p.code,p.field,p.data,p.models,p.result,p.conclusion].join(" ").toLowerCase().includes(q) || d.title.toLowerCase().includes(q));
    if (!ps.length) return "";
    return `<h2><span style="color:${d.color}">■</span>${esc(d.title)} <small>${ps.length}</small></h2>
      ${d.description ? `<p class="desc">${esc(d.description)}</p>` : ""}
      <div class="grid">${ps.map(p => card(p, d.color)).join("")}</div>`;
  }).join("");
  document.getElementById("list").innerHTML = html || '<p class="empty">Aucun projet ne correspond.</p>';
}
render();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    catalogue = parse_catalogue(README_PATH.read_text(encoding="utf-8"))
    OUTPUT_PATH.write_text(render_page(catalogue), encoding="utf-8")
    print(f"{OUTPUT_PATH.name}: {sum(len(d['projects']) for d in catalogue)} projects in {len(catalogue)} domains")
