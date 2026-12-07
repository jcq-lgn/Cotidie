"""Page de livraison hebdomadaire : 7 vidéos à programmer dans TikTok Studio + bilan de la semaine passée.

Usage : python3 pipe/week_page.py out/semaine.json out/semaine_page.html
semaine.json : {"titre": "Semaine du 9 au 15 décembre", "bilan": ["phrase 1", "phrase 2", "phrase 3"],
                "items": [{"date": "2026-12-09", "jour": "mercredi", "heure": "18:30", "json": "videos/019_x.json",
                           "video": "v1.mp4", "cover": "c1.jpg", "format": "citation"}, ...]}
La page référence v1.mp4…v7.mp4 et c1.jpg…c7.jpg publiés à côté d'elle.
"""
import html, json, sys

M = json.load(open(sys.argv[1]))
e = html.escape
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def jour_fr(it):
    y, m, d = map(int, it["date"].split("-"))
    return f"{it['jour'].capitalize()} {d} {MOIS[m - 1]}"


cards = []
for n, it in enumerate(M["items"], 1):
    d = json.load(open(it["json"]))
    desc = d.get("description") or ""
    txt = f"{desc}\n\n{' '.join(d.get('hashtags', []))}".strip()
    fmt = "Citation" if it.get("format") == "citation" else "Narrée"
    cards.append(f"""
<section class="card">
 <div class="when"><b>{e(jour_fr(it))}</b> · {e(it.get('heure', '18:30'))}<span class="fmt">{fmt}</span></div>
 <h2>{e(d.get('title', ''))}</h2>
 <video src="{e(it['video'])}" controls playsinline preload="none" poster="{e(it['cover'])}"></video>
 <div class="row">
  <button class="dl" type="button" data-src="{e(it['video'])}" data-name="cotidie_{n}_{e(it['date'])}.mp4" hidden>Vidéo</button>
  <button class="dl" type="button" data-src="{e(it['cover'])}" data-name="cotidie_{n}_{e(it['date'])}_couverture.jpg" hidden>Couverture</button>
 </div>
 <pre id="t{n}">{e(txt)}</pre>
 <button class="cp" type="button" data-t="t{n}">Copier le texte</button>
</section>""")

bilan = "".join(f"<li>{e(x)}</li>" for x in M.get("bilan", []))
page = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cotidie semaine</title>
<style>
:root {{ --bg:#eef3f7; --card:#ffffff; --ink:#0b1016; --muted:#56626e; --accent:#0a5bd6; --line:#d5dde4; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#06080c; --card:#0e141c; --ink:#eef4f8; --muted:#94a3b0; --accent:#6edeff; --line:#1d2833; }} }}
:root[data-theme="dark"] {{ --bg:#06080c; --card:#0e141c; --ink:#eef4f8; --muted:#94a3b0; --accent:#6edeff; --line:#1d2833; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.5 system-ui,-apple-system,sans-serif; }}
main {{ max-width:560px; margin:0 auto; padding:20px 16px 48px; }}
h1 {{ font-size:22px; margin:4px 0 2px; }}
.sub {{ color:var(--muted); font-size:14px; margin-bottom:12px; }}
.card {{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:14px; margin:14px 0; }}
.when {{ font-size:14px; color:var(--muted); display:flex; gap:8px; align-items:center; }}
.when b {{ color:var(--ink); }}
.fmt {{ margin-left:auto; font-size:12px; border:1px solid var(--line); border-radius:99px; padding:1px 8px; }}
h2 {{ font-size:17px; margin:6px 0 10px; }}
h3 {{ font-size:13px; letter-spacing:.08em; text-transform:uppercase; color:var(--accent); margin:0 0 8px; }}
video {{ width:100%; max-height:70vh; border-radius:10px; display:block; background:#000; }}
pre {{ white-space:pre-wrap; word-wrap:break-word; font:15px/1.5 system-ui,sans-serif; margin:12px 0 0; }}
.row {{ display:flex; gap:8px; }}
button {{ flex:1; width:100%; text-align:center; padding:11px; border-radius:10px; border:0; background:var(--accent);
  color:var(--bg); font-weight:700; font-size:15px; cursor:pointer; margin-top:10px; }}
ol, ul {{ padding-left:20px; margin:0; }} li {{ margin:4px 0; }}
</style></head>
<body><main>
<h1>{e(M.get('titre', 'Semaine Cotidie'))}</h1>
<div class="sub">@cotidie.mentalite · 7 vidéos à programmer, musique déjà intégrée</div>

<section class="card"><h3>Bilan de la semaine passée</h3><ul>{bilan or '<li>Pas encore assez de données.</li>'}</ul></section>

<section class="card"><h3>Programmer (≈ 10 min, une fois par semaine)</h3><ol>
<li>Sur ordinateur : <b>tiktok.com/tiktokstudio/upload</b> (ou l'app TikTok).</li>
<li>Pour chaque vidéo : importer la vidéo, coller le texte, « Modifier la couverture » → importer la couverture.</li>
<li>Cocher « Contenu généré par IA ». Ne pas ajouter de son : la musique est déjà dans la vidéo.</li>
<li>« Programmer » → le jour et l'heure indiqués sur la carte.</li></ol></section>
{''.join(cards)}
</main>
<script>
(async () => {{
  const downloads = await (window.claude && window.claude.use ? window.claude.use("downloads") : null);
  if (!downloads) return;
  document.querySelectorAll('button.dl').forEach(b => {{
    b.hidden = false; const label = b.textContent;
    b.addEventListener('click', async () => {{
      b.disabled = true; b.textContent = '…';
      try {{ const blob = await (await fetch(b.dataset.src)).blob();
        await downloads.save({{ filename: b.dataset.name, data: blob }}); b.textContent = 'Enregistré ✓'; }}
      catch (err) {{ b.textContent = (err && err.code === 'declined') ? label : 'Indisponible'; }}
      setTimeout(() => {{ b.textContent = label; b.disabled = false; }}, 2500);
    }});
  }});
}})();
document.querySelectorAll('button.cp').forEach(b => b.addEventListener('click', async () => {{
  const el = document.getElementById(b.dataset.t);
  try {{ await navigator.clipboard.writeText(el.innerText); b.textContent = 'Copié ✓'; }}
  catch (err) {{ const r = document.createRange(); r.selectNodeContents(el); const s = getSelection();
    s.removeAllRanges(); s.addRange(r); b.textContent = 'Texte sélectionné : copiez-le'; }}
  setTimeout(() => b.textContent = 'Copier le texte', 2500);
}}));
</script></body></html>
"""
open(sys.argv[2], "w").write(page)
print(sys.argv[2])
