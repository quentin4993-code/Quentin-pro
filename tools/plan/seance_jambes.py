# Séance jambes ponctuelle (29/12/2026) en PDF avec dessins
import sys, html, subprocess, os
sys.path.insert(0, os.path.dirname(__file__))
from exercices import EX
e = html.escape
S = [("squat_goblet","4 × 10","1 min 30","12-16 kg"),("presse","3 × 12","1 min 30","60-80 kg"),("rdl","3 × 10","1 min 30","2 × 10-12 kg"),
     ("fentes","3 × 8 / jambe","1 min","2 × 6-8 kg"),("hip_thrust","3 × 12","1 min 15","25-35 kg"),("mollets","3 × 15","45 s","2 × 6 kg en main"),
     ("planche","3 × 45 s","45 s","poids du corps"),("tapis","12 min","—","pente 8 %")]
def card(i,k,se,re,ch):
    x=EX[k]; figs="".join(f'<figure>{svg}<figcaption>{e(c)}</figcaption></figure>' for svg,c in x["poses"])
    li="".join(f"<li>{e(t)}</li>" for t in x["consignes"]); er="".join(f"<li>{e(t)}</li>" for t in x["erreurs"])
    return f'''<div class="card"><div class="h"><span class="n">{i}</span><div><h3>{e(x["nom"])}</h3><p class="m">{e(x["muscles"])}</p></div></div>
<div class="b"><div class="figs">{figs}</div><div class="t"><div class="pills"><span><b>{e(se)}</b>séries</span><span><b>{e(re)}</b>repos</span><span><b>{e(ch)}</b>charge</span></div>
<p class="k">COMMENT FAIRE</p><ol>{li}</ol><p class="k r">À ÉVITER</p><ul>{er}</ul></div></div></div>'''
cards=[card(i+1,*s) for i,s in enumerate(S)]
intro='''<div class="top"><p class="kick">KEEP COOL · MARDI 29 DÉCEMBRE</p><h1>Séance jambes</h1><p class="sub">≈ 55 min · solide mais sans se cramer : demain, 3 × 5 min à l'allure 10 km</p></div>
<div class="box"><b>Échauffement (8 min)</b> : 5 min de vélo facile + 10 squats sans poids + 10 fentes + 15 montées sur la pointe des pieds.<br>
<b>Règle</b> : garde 2 répétitions en réserve. Rythme 2 s pour descendre, 1 s pour remonter, souffle pendant l'effort. Si c'est trop facile, +2 kg.<br>
<b>Fin</b> : 12 min de tapis incliné puis 5 min d'étirements (cuisses, fessiers, mollets). Jeudi : séance A (haut du corps) à la place de la B.</div>'''
pages=[intro+"".join(cards[:2])]+["".join(cards[i:i+3]) for i in range(2,len(cards),3)]
css='''@page{size:A4;margin:0}body{margin:0;font-family:Inter,Arial,sans-serif;color:#1d1b19}.p{width:210mm;height:297mm;padding:13mm 14mm;box-sizing:border-box;page-break-after:always;overflow:hidden;background:#fffdfb}
.kick{color:#FC5200;font-weight:700;font-size:9pt;margin:0}h1{font-size:28pt;margin:1mm 0}.sub{color:#7a736b;margin:0 0 4mm}.box{background:#f6efe8;border-radius:3mm;padding:4mm;font-size:9.5pt;line-height:1.5;margin-bottom:4mm}
.card{border:1px solid #eadfd4;border-radius:3mm;padding:3mm 4mm;margin-bottom:3mm;background:#fff}.h{display:flex;gap:3mm;align-items:center}.n{background:#FC5200;color:#fff;font-weight:700;border-radius:50%;width:8mm;height:8mm;display:flex;align-items:center;justify-content:center}
h3{margin:0;font-size:13pt}.m{margin:0;color:#7a736b;font-size:9pt}.b{display:flex;gap:4mm;margin-top:2mm}.figs{display:flex;gap:2mm;flex:0 0 64mm}figure{margin:0;flex:1;background:#f8f4ef;border-radius:2mm;padding:1mm;text-align:center}figure svg{width:100%;height:auto}figcaption{font-size:7.5pt;color:#7a736b}
.t{flex:1;font-size:9pt}.pills{display:flex;gap:2mm}.pills span{background:#1d1b19;color:#fff;border-radius:2mm;padding:1.5mm 2.5mm;font-size:7pt;flex:1}.pills b{display:block;font-size:10pt}
.k{font-weight:700;font-size:8pt;margin:2mm 0 0.5mm}.r{color:#b3261e}ol,ul{margin:0;padding-left:5mm}ul{color:#b3261e}'''
doc=f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{css}</style></head><body>'+"".join(f'<div class="p">{p}</div>' for p in pages)+'</body></html>'
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
hp=os.path.join(root,'out/plan/seance-jambes.html'); open(hp,'w').write(doc)
out=os.path.join(root,'out/plan/Seance-Jambes-29dec.pdf')
js=f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{hp}');await p.pdf({{path:'{out}',format:'A4',printBackground:true}});await b.close();}})();"
subprocess.run(["node","-e",js],check=True); print(out)
