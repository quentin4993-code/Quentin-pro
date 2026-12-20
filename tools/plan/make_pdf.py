# Génère le PDF détaillé d'une semaine d'entraînement : plan/semaine-N.json → out/plan/Semaine-N.pdf
# Usage : python3 tools/plan/make_pdf.py plan/semaine-1.json
import json, os, subprocess, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from exercices import EX, ORANGE

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONT = "file://" + os.path.join(ROOT, "public", "fonts")
e = html.escape

BLOC = {"ef": ("#7fb77e", "Endurance (facile)"), "rapide": (ORANGE, "Rapide"), "trot": ("#c9c2ba", "Trot / récup"),
        "allure": ("#e8a33d", "Allure 10 km"), "lignes": ("#4a7fb5", "Accélérations")}

def timeline(blocs):
    tot = sum(b["min"] for b in blocs) or 1
    segs = "".join(f'<div class="tl-s" style="flex:{b["min"]};background:{BLOC[b["type"]][0]}">'
                   f'{e(b.get("label", str(b["min"]) + "′")) if b["min"] / tot > 0.06 else ""}</div>' for b in blocs)
    used = []
    for b in blocs:
        if b["type"] not in used: used.append(b["type"])
    leg = "".join(f'<span><i style="background:{BLOC[t][0]}"></i>{BLOC[t][1]}</span>' for t in used)
    return f'<div class="tl">{segs}</div><div class="leg">{leg}</div>'

def card(item, n):
    x = EX[item["ex"]]
    figs = "".join(f'<figure>{svg}<figcaption>{e(cap)}</figcaption></figure>' for svg, cap in x["poses"])
    cons = "".join(f"<li>{e(c)}</li>" for c in x["consignes"])
    err = "".join(f"<li>{e(c)}</li>" for c in x["erreurs"])
    figs_html = f'<div class="figs">{figs}</div>' if figs else ""
    return f'''<section class="card">
  <div class="card-h"><span class="num">{n}</span><div><h3>{e(x["nom"])}</h3><p class="mus">{e(x["muscles"])}</p></div></div>
  <div class="card-b">{figs_html}
    <div class="txt">
      <div class="dose"><div><b>{e(item.get("series", "—"))}</b><span>séries × répétitions</span></div>
        <div><b>{e(item.get("repos", "—"))}</b><span>repos</span></div>
        <div><b>{e(item.get("charge", "—"))}</b><span>charge</span></div></div>
      <h4>Comment faire</h4><ol>{cons}</ol>
      <h4 class="bad">À éviter</h4><ul class="bad">{err}</ul>
    </div></div></section>'''

def page(inner, cls=""):
    return f'<div class="page {cls}">{inner}<div class="foot">Plan 10 km · 31 janvier 2027</div></div>'

def build(w):
    P = []
    # 1. couverture
    cal = "".join(f'<div class="cd {d["type"]}"><b>{e(d["jour"][:3])}</b><span>{e(d["court"])}</span></div>' for d in w["jours"])
    P.append(page(f'''<div class="cover"><div class="bar"></div><p class="kick">Préparation 10 km · 31 janvier 2027</p>
      <h1>Semaine {w["num"]}</h1><p class="dates">{e(w["dates"])}</p><p class="theme">{e(w["theme"])}</p>
      <div class="cal">{cal}</div>
      <div class="goal"><div><b>{e(w["objectif"])}</b><span>objectif course</span></div>
      <div><b>{e(w["volume"])}</b><span>de course cette semaine</span></div><div><b>{len(w["salle"])}</b><span>séances Keep Cool</span></div></div>
      <p class="intro">{e(w["intro"])}</p></div>''', "pcover"))
    # 2. la semaine
    rows = "".join(f'<tr class="{d["type"]}"><td class="j">{e(d["jour"])}</td><td><b>{e(d["titre"])}</b><br><span>{e(d["detail"])}</span></td></tr>'
                   for d in w["jours"])
    zones = "".join(f'<tr><td><i style="background:{BLOC[z["type"]][0]}"></i>{e(z["nom"])}</td><td><b>{e(z["allure"])}</b></td><td>{e(z["repere"])}</td></tr>' for z in w["allures"])
    P.append(page(f'''<h2>La semaine en un coup d'œil</h2><table class="week">{rows}</table>
      <h2>Tes allures</h2><table class="zones"><tr><th>Zone</th><th>Allure</th><th>Comment la reconnaître</th></tr>{zones}</table>
      <div class="note">{e(w["regle"])}</div>'''))
    if w.get("glossaire"):
        gl = "".join(f'<div class="gl"><b>{e(a)}</b><p>{e(b)}</p></div>' for a, b in w["glossaire"])
        P.append(page(f'<div class="sh"><div class="bar"></div><p class="kick">Pour tout comprendre</p><h2>Les mots du coach, expliqués</h2></div><div class="glg">{gl}</div>'))
    # 3. séances salle
    for s in w["salle"]:
        items = s["exercices"]
        first = f'''<div class="sh"><div class="bar"></div><p class="kick">Keep Cool · {e(s["jour"])}</p><h2>{e(s["titre"])}</h2>
          <p class="sub">{e(s["duree"])} · {e(s["but"])}</p>
          <div class="steps">{"".join(f"<span>{i+1}. {e(EX[it['ex']]['nom'])}</span>" for i, it in enumerate(items))}</div></div>'''
        if s.get("deroule"):
            first += '<div class="coach"><h4>Ta séance, étape par étape</h4><ol>' + "".join(f"<li>{e(x)}</li>" for x in s["deroule"]) + "</ol>"
            if w.get("charge_info"): first += f'<p class="ci">{e(w["charge_info"])}</p>'
            first += "</div>"
        cards = [card(it, i + 1) for i, it in enumerate(items)]
        # 3 fiches par page ; la 1re page (en-tête + déroulé) n'en a qu'une
        n1 = 1 if s.get("deroule") else 2
        chunks = [cards[:n1]] + [cards[i:i + 3] for i in range(n1, len(cards), 3)]
        for k, ch in enumerate(chunks):
            P.append(page((first if k == 0 else "") + "".join(ch)))
    # 4. courses : une page par sortie, comme un coach à côté de toi
    for k, r in enumerate(w["courses"]):
        head = f'<div class="sh"><div class="bar"></div><p class="kick">Course à pied · sortie {k+1}/{len(w["courses"])}</p></div>' 
        steps = "".join(f'<tr><td class="tt">{e(a)}</td><td><b>{e(b)}</b><br>{e(c)}</td></tr>' for a, b, c in r.get("etapes", []))
        box = lambda t, v, cls="": f'<div class="cb {cls}"><h4>{t}</h4><p>{e(v)}</p></div>' if v else ""
        P.append(page(f'''{head}<section class="run"><div class="run-h"><span class="day">{e(r["jour"])}</span><h3>{e(r["titre"])}</h3>
        <span class="dur">{e(r["duree"])}</span></div>{timeline(r["blocs"])}
        {box("Avant de partir", r.get("avant", ""))}
        <h4 class="h4c">Le déroulé, minute par minute</h4><table class="steps-t">{steps}</table>
        <div class="cbs">{box("Sur ta montre", r.get("montre", ""))}{box("Ce que tu dois ressentir", r.get("sensations", ""))}</div>
        {box("Si ça ne va pas", r.get("si", ""), "warn")}
        <p class="tip">💡 {e(r["conseil"])}</p></section>'''))
    # 5. nutrition + carnet
    nut = "".join(f"<li>{e(n)}</li>" for n in w["nutrition"])
    rowsj = ""
    for s in w["salle"]:
        for it in s["exercices"]:
            if it["ex"] in ("echauffement", "tapis"): continue
            rowsj += f'<tr><td>{e(s["lettre"])}</td><td>{e(EX[it["ex"]]["nom"])}</td><td></td><td></td><td></td><td></td></tr>'
    P.append(page(f'''<h2>Nutrition de la semaine</h2><ul class="nut">{nut}</ul>
      <h2>Mon suivi de la semaine</h2>
      <table class="log2"><tr><th>Poids dimanche matin</th><th>Fatigue (1-10)</th><th>Douleurs ?</th></tr><tr><td></td><td></td><td></td></tr></table>
      <div class="note">{e(w["retour"])}</div>'''))
    P.append(page(f'''<h2>Mon carnet (charges en kg)</h2><table class="log"><tr><th>Séance</th><th>Exercice</th><th>Série 1</th><th>Série 2</th><th>Série 3</th><th>Série 4</th></tr>{rowsj}</table>'''))
    return P

CSS = f'''
@font-face{{font-family:Inter;src:url({FONT}/inter-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Inter;src:url({FONT}/inter-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Inter;src:url({FONT}/inter-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Mont;src:url({FONT}/montserrat-latin-800-normal.woff2);font-weight:800}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}} body{{margin:0;font-family:Inter;color:#1d1b19;font-size:10.5pt}}
.page{{width:210mm;height:297mm;padding:14mm 15mm 14mm;position:relative;page-break-after:always;overflow:hidden;background:#fffdfb}}
.foot{{position:absolute;bottom:7mm;left:15mm;right:15mm;font-size:8pt;color:#9a948e;border-top:1px solid #eee5dc;padding-top:2mm}}
h1{{font-family:Mont;font-weight:800;font-size:64pt;margin:4mm 0 0;line-height:1}}
h2{{font-family:Mont;font-weight:800;font-size:19pt;margin:2mm 0 4mm}} h3{{margin:0;font-size:13pt}}
.bar{{width:22mm;height:2.2mm;border-radius:2mm;background:{ORANGE};margin-bottom:3mm}}
.kick{{color:{ORANGE};font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:9pt;margin:0}}
.pcover{{background:#1d1b19;color:#fff}} .pcover .foot{{border-color:#3a3632}}
.cover{{padding-top:30mm}} .dates{{font-size:16pt;font-weight:600;margin:3mm 0}} .theme{{font-size:13pt;color:#e8e2db;margin:0 0 12mm}}
.cal{{display:grid;grid-template-columns:repeat(7,1fr);gap:2mm;margin-bottom:12mm}}
.cd{{border-radius:3mm;padding:3mm 2mm;min-height:30mm;background:#2c2926;display:flex;flex-direction:column;gap:2mm}}
.cd b{{font-size:10pt}} .cd span{{font-size:8pt;color:#ddd;line-height:1.3}}
.cd.salle{{background:#3b3f57}} .cd.course{{background:{ORANGE}}} .cd.repos{{background:#2c2926;opacity:.7}} .cd.rando{{background:#4f7a4a}} .cd.double{{background:linear-gradient(135deg,{ORANGE} 50%,#3b3f57 50%)}}
.goal{{display:flex;gap:6mm;margin-bottom:10mm}} .goal div{{flex:1;border:1px solid #3a3632;border-radius:3mm;padding:4mm}}
.goal b{{display:block;font-size:17pt}} .goal span{{font-size:8.5pt;color:#bbb}}
.intro{{font-size:11pt;line-height:1.55;color:#e8e2db}}
table{{width:100%;border-collapse:collapse;margin-bottom:6mm}} td,th{{padding:2.4mm 3mm;border-bottom:1px solid #eee5dc;text-align:left;vertical-align:top}}
th{{font-size:8.5pt;color:#6f6860;text-transform:uppercase}}
.week td.j{{width:24mm;font-weight:700}} .week tr td span{{color:#5c564f;font-size:9.5pt}}
.week tr.salle td.j{{border-left:3mm solid #3b3f57}} .week tr.course td.j{{border-left:3mm solid {ORANGE}}} .week tr.repos td.j{{border-left:3mm solid #c9c2ba}} .week tr.rando td.j{{border-left:3mm solid #4f7a4a}} .week tr.double td.j{{border-left:3mm solid {ORANGE};box-shadow:inset 3mm 0 0 -1.5mm #3b3f57}}
.zones i,.leg i{{display:inline-block;width:3mm;height:3mm;border-radius:1mm;margin-right:2mm;vertical-align:middle}}
.note{{background:#f6efe7;border-left:2mm solid {ORANGE};padding:3.5mm 4mm;border-radius:2mm;line-height:1.5}}
.sh .sub{{color:#5c564f;margin:-2mm 0 3mm}} .steps{{display:flex;flex-wrap:wrap;gap:1.5mm;margin-bottom:4mm}}
.steps span{{background:#f1ebe4;border-radius:5mm;padding:1mm 3mm;font-size:8.5pt}}
.card{{border:1px solid #eadfd4;border-radius:3mm;padding:3mm 4mm;margin-bottom:3mm;break-inside:avoid;background:#fff}}
.card-h{{display:flex;gap:3mm;align-items:center;margin-bottom:2mm}} .num{{background:{ORANGE};color:#fff;font-weight:700;border-radius:50%;width:8mm;height:8mm;display:flex;align-items:center;justify-content:center}}
.mus{{margin:0;color:#7a736b;font-size:9pt}} .card-b{{display:flex;gap:4mm}}
.figs{{display:flex;gap:2mm;flex:0 0 64mm}} figure{{margin:0;flex:0 0 calc(50% - 1mm);background:#f8f4ef;border-radius:2mm;padding:1mm}}
figure svg{{width:100%;height:auto;display:block}} figcaption{{text-align:center;font-size:8pt;color:#6f6860;font-weight:600}}
.txt{{flex:1}} .dose{{display:flex;gap:2mm;margin-bottom:2mm}} .dose div{{flex:1;background:#1d1b19;color:#fff;border-radius:2mm;padding:1.5mm 2mm}}
.dose b{{display:block;font-size:10.5pt}} .dose span{{font-size:7pt;color:#ccc}}
h4{{margin:2mm 0 1mm;font-size:9pt;text-transform:uppercase;color:#3b3f57}} h4.bad{{color:#b23a1d}}
ol,ul{{margin:0;padding-left:5mm;line-height:1.4;font-size:9.3pt}} ul.bad{{color:#7a3a2a}}
.run{{border:1px solid #eadfd4;border-radius:3mm;padding:4mm;margin-bottom:5mm;background:#fff}}
.run-h{{display:flex;align-items:baseline;gap:3mm;margin-bottom:3mm}} .day{{background:{ORANGE};color:#fff;border-radius:2mm;padding:.8mm 2.5mm;font-weight:700;font-size:9pt}}
.run-h .dur{{margin-left:auto;font-weight:700}}
.tl{{display:flex;height:9mm;border-radius:2mm;overflow:hidden;margin-bottom:1.5mm}} .tl-s{{color:#fff;font-size:8pt;font-weight:700;display:flex;align-items:center;justify-content:center;border-right:1px solid #fff}}
.leg{{display:flex;gap:4mm;font-size:8pt;color:#6f6860;margin-bottom:2mm}} .run p{{margin:1.5mm 0;line-height:1.45}} .tip{{color:#3b3f57;font-weight:600}}
.nut li{{margin-bottom:2mm}} .glg{{display:grid;grid-template-columns:1fr 1fr;gap:3mm}} .gl{{background:#fff;border:1px solid #eadfd4;border-radius:2.5mm;padding:3mm 3.5mm}} .gl b{{color:#3b3f57}} .gl p{{margin:1mm 0 0;font-size:9.2pt;line-height:1.4}} .coach{{background:#f6efe7;border-radius:3mm;padding:3.5mm 4.5mm;margin-bottom:4mm}} .coach ol{{font-size:9.5pt;line-height:1.45}} .coach .ci{{margin:2mm 0 0;font-size:9.3pt;font-weight:600;color:#3b3f57}} .steps-t td{{font-size:9.6pt;line-height:1.45;padding:2.2mm 2.5mm}} .steps-t td.tt{{width:30mm;font-weight:700;color:{ORANGE};white-space:nowrap}} .h4c{{margin-top:3mm}} .cbs{{display:flex;gap:3mm}} .cbs .cb{{flex:1}} .cb{{background:#f6efe7;border-radius:2.5mm;padding:2.5mm 3.5mm;margin:2mm 0}} .cb h4{{margin:0 0 1mm}} .cb p{{margin:0;font-size:9.4pt;line-height:1.45}} .cb.warn{{background:#fbe9e3}} .cb.warn h4{{color:#b23a1d}} .log td{{height:8mm}} .log2 td{{height:12mm}}
'''

def main():
    src = sys.argv[1]
    w = json.load(open(src, encoding="utf-8"))
    out_dir = os.path.join(ROOT, "out", "plan"); os.makedirs(out_dir, exist_ok=True)
    html_path = os.path.join(out_dir, f"Semaine-{w['num']}.html")
    pdf_path = os.path.join(out_dir, f"Semaine-{w['num']}.pdf")
    open(html_path, "w", encoding="utf-8").write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(build(w))}</body></html>')
    js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{html_path}');await p.waitForTimeout(400);await p.pdf({{path:'{pdf_path}',format:'A4',printBackground:true}});await b.close();}})();'''
    subprocess.run(["node", "-e", js], check=True, cwd=ROOT)
    print(pdf_path)

if __name__ == "__main__":
    main()
