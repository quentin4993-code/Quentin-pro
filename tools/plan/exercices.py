# Bibliothèque d'exercices du plan d'entraînement (salle Keep Cool + course).
# Chaque exercice : nom, muscles, consignes, erreurs à éviter, et 1 ou 2 positions (début / fin)
# dessinées en silhouette simple (vue de côté) pour le PDF.

ORANGE = "#FC5200"
INK = "#1d1b19"
SOFT = "#9a948e"

# --- dessin ---------------------------------------------------------------
def _seg(a, b, w, col):
    return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'

def _gear(g):
    k = g[0]
    if k == "db":  # haltère horizontale centrée en (x,y)
        x, y = g[1], g[2]
        return (f'<rect x="{x-9}" y="{y-2.5}" width="18" height="5" rx="2" fill="{SOFT}"/>'
                f'<rect x="{x-13}" y="{y-7}" width="6" height="14" rx="2" fill="{INK}"/>'
                f'<rect x="{x+7}" y="{y-7}" width="6" height="14" rx="2" fill="{INK}"/>')
    if k == "dbv":  # haltère verticale (goblet)
        x, y = g[1], g[2]
        return (f'<rect x="{x-2.5}" y="{y-9}" width="5" height="18" rx="2" fill="{SOFT}"/>'
                f'<rect x="{x-7}" y="{y-14}" width="14" height="6" rx="2" fill="{INK}"/>'
                f'<rect x="{x-7}" y="{y+8}" width="14" height="6" rx="2" fill="{INK}"/>')
    if k == "rect":
        x, y, w, h = g[1:5]
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#d9d3cc"/>'
    if k == "line":
        x1, y1, x2, y2 = g[1:5]
        w = g[5] if len(g) > 5 else 4
        col = g[6] if len(g) > 6 else SOFT
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    if k == "arrow":
        x1, y1, x2, y2 = g[1:5]
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ORANGE}" stroke-width="3" '
                f'stroke-dasharray="5 4" marker-end="url(#ah)"/>')
    return ""

def figure(p, gear=(), w=200, h=200):
    """p : dict de points. Membres 'arrière' en gris, 'avant' en noir."""
    parts = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
             f'<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="5" refY="4" orient="auto">'
             f'<path d="M0,0 L8,4 L0,8 z" fill="{ORANGE}"/></marker></defs>',
             f'<line x1="6" y1="191" x2="{w-6}" y2="191" stroke="#cfc8c0" stroke-width="2"/>']
    for g in gear:
        if g[0] in ("rect", "line"):
            parts.append(_gear(g))
    sh = p.get("sh", p["neck"])
    # membres arrière
    if "k2" in p: parts += [_seg(p["hip"], p["k2"], 9, SOFT), _seg(p["k2"], p["f2"], 9, SOFT)]
    if "e2" in p: parts += [_seg(sh, p["e2"], 7, SOFT), _seg(p["e2"], p["h2"], 7, SOFT)]
    # tronc + tête
    parts.append(_seg(p["neck"], p["hip"], 12, INK))
    parts.append(f'<circle cx="{p["head"][0]}" cy="{p["head"][1]}" r="11" fill="{INK}"/>')
    # membres avant
    parts += [_seg(p["hip"], p["k"], 10, INK), _seg(p["k"], p["f"], 10, INK)]
    if "e" in p: parts += [_seg(sh, p["e"], 8, INK), _seg(p["e"], p["h"], 8, INK)]
    for g in gear:
        if g[0] not in ("rect", "line"):
            parts.append(_gear(g))
    parts.append("</svg>")
    return "".join(parts)

# --- positions de base ----------------------------------------------------
def standing(dx=0, dy=0, hands=(104, 112)):
    P = dict(head=(100, 38), neck=(100, 56), hip=(100, 112), k=(102, 150), f=(104, 188),
             k2=(98, 150), f2=(96, 188), e=(104, 86), h=hands, e2=(96, 86), h2=(hands[0] - 8, hands[1]))
    return {k: (v[0] + dx, v[1] + dy) for k, v in P.items()}

EX = {}

def ex(key, nom, muscles, consignes, erreurs, poses, conseil=""):
    EX[key] = dict(nom=nom, muscles=muscles, consignes=consignes, erreurs=erreurs, poses=poses, conseil=conseil)

# Squat goblet
s0 = standing(hands=(104, 70)); s0.update(e=(112, 84), e2=(108, 84), h2=(104, 70))
s1 = dict(head=(110, 76), neck=(104, 92), hip=(80, 142), k=(122, 140), f=(108, 188), k2=(118, 142), f2=(102, 188),
          e=(124, 114), h=(116, 104), e2=(120, 116), h2=(116, 104))
ex("squat_goblet", "Squat goblet", "Cuisses, fessiers, gainage",
   ["Haltère tenue verticalement contre la poitrine, pieds largeur d'épaules.",
    "Descends en poussant les fesses en arrière, comme pour t'asseoir.",
    "Cuisses au moins parallèles au sol, dos droit, poitrine haute.",
    "Remonte en poussant fort dans les talons, souffle en montant."],
   ["Genoux qui rentrent vers l'intérieur", "Talons qui décollent", "Dos qui s'arrondit"],
   [(figure(s0, [("dbv", 104, 70)]), "Début"), (figure(s1, [("dbv", 116, 104), ("arrow", 150, 60, 150, 120)]), "Fin")])

# Soulevé de terre roumain
r0 = standing(hands=(104, 116))
r1 = dict(head=(156, 90), neck=(140, 96), hip=(86, 112), k=(96, 150), f=(102, 188), k2=(92, 150), f2=(96, 188),
          e=(140, 122), h=(140, 146), e2=(134, 122), h2=(134, 146))
ex("rdl", "Soulevé de terre roumain (haltères)", "Ischios, fessiers, bas du dos",
   ["Debout, haltères devant les cuisses, genoux légèrement fléchis.",
    "Pousse les fesses en arrière en gardant le dos plat, les haltères glissent le long des jambes.",
    "Descends jusqu'à sentir l'étirement derrière les cuisses (mi-tibia).",
    "Remonte en serrant les fessiers, sans cambrer en haut."],
   ["Dos rond", "Genoux trop pliés (ça devient un squat)", "Haltères loin des jambes"],
   [(figure(r0, [("db", 104, 118)]), "Début"), (figure(r1, [("db", 140, 150), ("arrow", 170, 60, 170, 130)]), "Fin")])

# Développé couché haltères
bench = ("rect", 44, 128, 112, 10)
d0 = dict(head=(56, 116), neck=(70, 122), sh=(74, 122), hip=(128, 124), k=(158, 142), f=(164, 188), k2=(154, 142), f2=(158, 188),
          e=(74, 96), h=(74, 70), e2=(70, 96), h2=(70, 70))
d1 = dict(d0); d1.update(e=(60, 132), h=(72, 108), e2=(56, 132), h2=(68, 108))
ex("dc_halteres", "Développé couché haltères", "Pectoraux, épaules, triceps",
   ["Allongé sur le banc, pieds à plat au sol, omoplates serrées.",
    "Haltères au-dessus de la poitrine, bras tendus.",
    "Descends lentement (2 s) jusqu'au niveau de la poitrine, coudes à 45°.",
    "Pousse vers le haut en soufflant."],
   ["Coudes écartés à 90°", "Fesses qui décollent du banc", "Descente trop rapide"],
   [(figure(d0, [bench, ("db", 74, 66)]), "Début"), (figure(d1, [bench, ("db", 72, 104), ("arrow", 110, 60, 110, 100)]), "Fin")])

# Tirage vertical
seat = ("rect", 78, 142, 46, 10)
t0 = dict(head=(100, 72), neck=(100, 88), sh=(102, 92), hip=(100, 140), k=(134, 142), f=(136, 188), k2=(130, 142), f2=(130, 188),
          e=(108, 52), h=(112, 24), e2=(96, 52), h2=(90, 24))
t1 = dict(t0); t1.update(e=(92, 112), h=(112, 82), e2=(86, 112), h2=(104, 82))
ex("tirage_vertical", "Tirage vertical (poulie haute)", "Dos (grand dorsal), biceps",
   ["Assis, cuisses bloquées sous les boudins, mains un peu plus larges que les épaules.",
    "Poitrine sortie, tire la barre vers le haut de la poitrine.",
    "Serre les omoplates en bas, 1 s de pause.",
    "Remonte lentement en contrôlant."],
   ["Se pencher très en arrière", "Tirer derrière la nuque", "Lâcher la barre en remontant"],
   [(figure(t0, [seat, ("line", 112, 0, 112, 22, 2), ("line", 80, 22, 140, 22, 6, INK)]), "Début"),
    (figure(t1, [seat, ("line", 112, 0, 112, 80, 2), ("line", 80, 82, 140, 82, 6, INK), ("arrow", 160, 30, 160, 80)]), "Fin")])

# Fentes marchées
f0 = standing(hands=(104, 116))
f1 = dict(head=(104, 56), neck=(104, 74), hip=(104, 130), k=(134, 150), f=(142, 188), k2=(84, 180), f2=(62, 186),
          e=(106, 102), h=(106, 130), e2=(100, 102), h2=(100, 130))
ex("fentes", "Fentes marchées (haltères)", "Cuisses, fessiers, équilibre",
   ["Debout, haltères le long du corps.",
    "Grand pas en avant, descends jusqu'à ce que le genou arrière frôle le sol.",
    "Genou avant au-dessus de la cheville, buste droit.",
    "Pousse sur la jambe avant et enchaîne avec l'autre jambe en avançant."],
   ["Genou avant qui dépasse beaucoup les orteils", "Buste penché en avant", "Pas trop court"],
   [(figure(f0, [("db", 104, 118)]), "Début"), (figure(f1, [("db", 106, 134), ("arrow", 40, 120, 70, 120)]), "Fin")])

# Planche
pl = dict(head=(166, 132), neck=(152, 138), sh=(150, 140), hip=(96, 160), k=(68, 172), f=(40, 186), k2=(68, 172), f2=(40, 186),
          e=(150, 186), h=(172, 186))
ex("planche", "Gainage planche", "Abdominaux, tout le tronc",
   ["Avant-bras au sol, coudes sous les épaules.",
    "Corps aligné de la tête aux talons, fessiers et abdos serrés.",
    "Respire calmement, regarde le sol.",
    "Tiens le temps indiqué sans bouger."],
   ["Fesses trop hautes", "Bas du dos qui se creuse", "Bloquer sa respiration"],
   [(figure(pl), "Position à tenir")])

# Planche latérale (vue de face)
pll = dict(head=(54, 124), neck=(62, 138), sh=(62, 140), hip=(116, 164), k=(144, 175), f=(172, 186), k2=(144, 175), f2=(172, 186),
           e=(62, 186), h=(80, 186), e2=(84, 150), h2=(108, 160))
ex("planche_laterale", "Gainage latéral", "Obliques, hanches",
   ["Sur le côté, avant-bras au sol sous l'épaule, pieds l'un sur l'autre.",
    "Monte le bassin pour aligner épaules, hanches et pieds.",
    "Tiens sans laisser tomber la hanche, puis change de côté."],
   ["Hanche qui tombe", "Épaule qui s'écrase", "Corps tourné vers le sol"],
   [(figure(pll), "Position à tenir")])

# Presse à cuisses
back = ("line", 58, 118, 96, 178, 8, "#d9d3cc")
p0 = dict(head=(62, 104), neck=(70, 120), hip=(96, 168), k=(118, 126), f=(148, 106), k2=(114, 128), f2=(144, 108))
p1 = dict(p0); p1.update(k=(132, 146), f=(170, 124), k2=(128, 148), f2=(166, 126))
ex("presse", "Presse à cuisses", "Cuisses, fessiers",
   ["Dos et fesses bien collés au dossier, pieds largeur de hanches au milieu de la plateforme.",
    "Déverrouille et descends jusqu'à ce que les genoux forment un angle droit.",
    "Pousse dans les talons sans verrouiller complètement les genoux en haut."],
   ["Fesses qui décollent en bas", "Genoux qui rentrent", "Genoux verrouillés en haut"],
   [(figure(p0, [back, ("line", 136, 92, 162, 122, 6, INK)]), "Début"),
    (figure(p1, [back, ("line", 158, 108, 184, 140, 6, INK), ("arrow", 120, 70, 160, 100)]), "Fin")])

# Step-up
box = ("rect", 112, 150, 54, 38)
u0 = dict(head=(100, 46), neck=(100, 62), hip=(100, 116), k=(126, 120), f=(130, 150), k2=(96, 152), f2=(92, 188),
          e=(104, 90), h=(104, 118), e2=(98, 90), h2=(98, 118))
u1 = dict(head=(132, 22), neck=(132, 38), hip=(130, 94), k=(132, 122), f=(134, 150), k2=(124, 120), f2=(118, 146),
          e=(134, 66), h=(134, 94), e2=(128, 66), h2=(128, 94))
ex("step_up", "Montée sur banc (step-up)", "Cuisses, fessiers, équilibre",
   ["Un pied entier posé sur le banc (hauteur ≈ genou), haltères en mains.",
    "Monte en poussant uniquement sur la jambe du haut.",
    "Tiens-toi droit en haut, puis redescends lentement.",
    "Fais toutes les répétitions d'une jambe, puis change."],
   ["Pousser avec la jambe du bas", "Genou qui part vers l'intérieur", "Banc trop haut"],
   [(figure(u0, [box, ("db", 104, 122)]), "Début"), (figure(u1, [box, ("db", 134, 98), ("arrow", 60, 120, 60, 60)]), "Fin")])

# Hip thrust
hb = ("rect", 34, 116, 40, 22)
h0 = dict(head=(62, 108), neck=(74, 120), hip=(108, 170), k=(140, 142), f=(150, 188), k2=(136, 142), f2=(144, 188),
          e=(92, 150), h=(108, 160))
h1 = dict(head=(62, 108), neck=(74, 120), hip=(114, 126), k=(146, 128), f=(150, 188), k2=(142, 130), f2=(144, 188),
          e=(94, 120), h=(114, 120))
ex("hip_thrust", "Hip thrust", "Fessiers, ischios",
   ["Haut du dos appuyé sur le banc, pieds à plat, haltère ou barre sur le bassin.",
    "Pousse dans les talons pour monter le bassin jusqu'à l'alignement épaules-genoux.",
    "Serre fort les fessiers 1 s en haut, menton rentré.",
    "Redescends lentement."],
   ["Cambrer le bas du dos en haut", "Pieds trop loin", "Pousser avec la pointe des pieds"],
   [(figure(h0, [hb, ("db", 108, 162)]), "Début"), (figure(h1, [hb, ("db", 114, 118), ("arrow", 175, 170, 175, 120)]), "Fin")])

# Mollets debout
stp = ("rect", 92, 176, 40, 14)
m0 = standing(dx=8, dy=-10, hands=(112, 102)); m0.update(f=(118, 178), f2=(112, 178))
m1 = {k: (v[0], v[1] - 14) for k, v in m0.items()}
ex("mollets", "Mollets debout", "Mollets (très important pour courir)",
   ["Avant des pieds sur une marche, talons dans le vide, une main en appui.",
    "Descends les talons le plus bas possible (étirement).",
    "Monte sur la pointe des pieds le plus haut possible, 1 s en haut.",
    "Mouvement lent, sans rebond."],
   ["Faire des petits rebonds", "Plier les genoux", "Amplitude trop courte"],
   [(figure(m0, [stp]), "Talons en bas"), (figure(m1, [stp, ("arrow", 160, 150, 160, 110)]), "Sur la pointe")])

# Rowing un bras
rb = ("rect", 36, 136, 96, 12)
w0 = dict(head=(150, 98), neck=(136, 104), sh=(134, 106), hip=(74, 112), k=(86, 150), f=(88, 188), k2=(66, 136), f2=(40, 136),
          e=(132, 134), h=(130, 162), e2=(128, 120), h2=(124, 136))
w1 = dict(w0); w1.update(e=(116, 90), h=(124, 118))
ex("rowing_un_bras", "Rowing haltère un bras", "Dos, arrière d'épaule, biceps",
   ["Genou et main du même côté sur le banc, dos plat parallèle au sol.",
    "Haltère bras tendu sous l'épaule.",
    "Tire l'haltère vers la hanche en gardant le coude près du corps.",
    "Redescends lentement, puis change de bras."],
   ["Tourner le buste pour tirer", "Dos rond", "Tirer vers l'épaule au lieu de la hanche"],
   [(figure(w0, [rb, ("db", 130, 166)]), "Début"), (figure(w1, [rb, ("db", 124, 122), ("arrow", 170, 170, 170, 120)]), "Fin")])

# Dead bug
b0 = dict(head=(36, 176), neck=(50, 180), sh=(52, 180), hip=(110, 182), k=(112, 146), f=(144, 146), k2=(108, 148), f2=(140, 148),
          e=(54, 152), h=(56, 124), e2=(50, 152), h2=(52, 124))
b1 = dict(b0); b1.update(k=(146, 176), f=(184, 172), e2=(30, 176), h2=(8, 172))
ex("dead_bug", "Dead bug", "Abdominaux profonds, gainage",
   ["Allongé sur le dos, bras tendus vers le plafond, jambes à 90°.",
    "Colle le bas du dos au sol pendant tout l'exercice.",
    "Tends lentement un bras en arrière et la jambe opposée en avant.",
    "Reviens au centre et change de côté (1 + 1 = 1 répétition)."],
   ["Bas du dos qui décolle", "Aller trop vite", "Bloquer sa respiration"],
   [(figure(b0), "Départ"), (figure(b1), "Bras et jambe opposés tendus")])

# Tapis incliné
tm = ("line", 30, 186, 176, 160, 10, "#d9d3cc")
tp = dict(head=(108, 30), neck=(106, 48), hip=(102, 104), k=(118, 140), f=(124, 170), k2=(92, 142), f2=(78, 178),
          e=(96, 76), h=(104, 100), e2=(116, 76), h2=(124, 94))
ex("tapis", "Marche rapide sur tapis incliné", "Cardio (brûle les graisses sans traumatiser les jambes)",
   ["Pente 8 à 10 %, vitesse 5,5 à 6 km/h.",
    "Ne te tiens pas aux barres : bras qui balancent, buste droit.",
    "Tu dois être essoufflé mais capable de parler."],
   ["Se tenir aux barres", "Pente trop forte qui oblige à se pencher"],
   [(figure(tp, [tm, ("line", 176, 160, 176, 70, 4), ("line", 160, 70, 182, 70, 5)]), "Position")])

# Échauffement cardio
ex("echauffement", "Échauffement cardio (rameur ou vélo)", "Cœur, articulations",
   ["8 min à allure facile, en accélérant un peu les 2 dernières minutes.",
    "Puis 2 × 10 squats au poids du corps et 10 rotations de bras."],
   ["Sauter l'échauffement", "Partir trop fort"], [])

# --- Séance C (haut du corps + gainage) -------------------------------------
# Tirage horizontal assis (poulie basse)
seatc = ("rect", 58, 150, 52, 10)
c0 = dict(head=(86, 80), neck=(88, 96), sh=(90, 100), hip=(90, 148), k=(126, 138), f=(152, 160), k2=(122, 140), f2=(148, 162),
          e=(112, 112), h=(134, 118), e2=(108, 114), h2=(130, 120))
c1 = dict(c0); c1.update(e=(70, 118), h=(98, 126), e2=(66, 120), h2=(94, 128))
ex("rowing_assis", "Tirage horizontal assis (poulie basse)", "Milieu du dos, arrière d'épaule, biceps",
   ["Assis, pieds sur les cales, genoux légèrement fléchis, dos droit.",
    "Bras tendus devant, tire la poignée vers le nombril.",
    "Serre les omoplates à la fin du mouvement, coudes près du corps, 1 s de pause.",
    "Reviens lentement bras tendus sans arrondir le dos."],
   ["Se balancer d'avant en arrière", "Hausser les épaules", "Dos rond en avant"],
   [(figure(c0, [seatc, ("line", 156, 150, 156, 172, 5, INK), ("line", 134, 118, 196, 150, 2)]), "Début"),
    (figure(c1, [seatc, ("line", 156, 150, 156, 172, 5, INK), ("line", 98, 126, 196, 150, 2), ("arrow", 170, 100, 120, 100)]), "Fin")])

# Développé épaules haltères assis
benchc = ("rect", 76, 148, 46, 10)
o0 = dict(head=(96, 76), neck=(96, 92), sh=(98, 96), hip=(96, 148), k=(130, 148), f=(134, 188), k2=(126, 150), f2=(128, 188),
          e=(108, 116), h=(106, 92), e2=(102, 116), h2=(100, 92))
o1 = dict(o0); o1.update(e=(104, 66), h=(104, 38), e2=(98, 66), h2=(98, 38))
ex("dev_epaules", "Développé épaules haltères (assis)", "Épaules, triceps",
   ["Assis sur un banc avec dossier droit, haltères à hauteur des oreilles, paumes vers l'avant.",
    "Pousse les haltères vers le haut jusqu'à bras presque tendus.",
    "Redescends lentement à hauteur des oreilles.",
    "Garde le dos collé au dossier, abdos serrés."],
   ["Cambrer le dos", "Descendre trop bas", "Taper les haltères en haut"],
   [(figure(o0, [benchc, ("line", 80, 100, 80, 150, 6, "#d9d3cc"), ("db", 106, 88)]), "Début"),
    (figure(o1, [benchc, ("line", 80, 100, 80, 150, 6, "#d9d3cc"), ("db", 104, 34), ("arrow", 150, 100, 150, 50)]), "Fin")])

# Pompes
q0 = dict(head=(162, 104), neck=(150, 110), sh=(148, 112), hip=(96, 140), k=(68, 162), f=(40, 186), e=(150, 150), h=(150, 186))
q1 = dict(head=(164, 152), neck=(152, 158), sh=(150, 160), hip=(96, 170), k=(68, 178), f=(40, 186), e=(130, 168), h=(150, 186))
ex("pompes", "Pompes", "Pectoraux, épaules, triceps, gainage",
   ["Mains un peu plus larges que les épaules, corps gainé de la tête aux pieds.",
    "Descends la poitrine près du sol, coudes à 45° du corps.",
    "Pousse pour remonter bras tendus.",
    "Trop dur ? Fais-les genoux au sol, en gardant le corps aligné."],
   ["Fesses en l'air ou bassin qui tombe", "Coudes écartés à 90°", "Demi-mouvements"],
   [(figure(q0), "Bras tendus"), (figure(q1, [("arrow", 185, 100, 185, 150)]), "En bas")])

# Bird dog
g0 = dict(head=(156, 120), neck=(142, 126), sh=(140, 128), hip=(80, 132), k=(84, 186), f=(54, 186), k2=(80, 186), f2=(50, 186),
          e=(140, 158), h=(140, 186), e2=(136, 158), h2=(136, 186))
g1 = dict(g0); g1.update(e=(168, 124), h=(194, 120), k=(48, 130), f=(14, 128))
ex("bird_dog", "Bird dog", "Gainage, bas du dos, fessiers (protège le dos du coureur)",
   ["À quatre pattes, mains sous les épaules, genoux sous les hanches, dos plat.",
    "Tends en même temps un bras devant et la jambe opposée derrière.",
    "Tiens 2 secondes sans bouger le bassin, comme si un verre d'eau était posé sur ton dos.",
    "Reviens et change de côté (1 + 1 = 1 répétition)."],
   ["Bassin qui tourne", "Dos qui se creuse", "Aller trop vite"],
   [(figure(g0), "Départ"), (figure(g1), "Bras et jambe opposés tendus")])

# --- Vélo d'appartement (cardio) ----------------------------------------------
vb = dict(head=(122, 52), neck=(112, 68), sh=(112, 70), hip=(84, 112), k=(118, 124), f=(110, 166), k2=(106, 138), f2=(94, 178),
          e=(128, 86), h=(142, 98), e2=(124, 88), h2=(138, 100))
ex("velo", "Vélo d'appartement (cardio)", "Cœur, cuisses (sans choc pour les articulations)",
   ["Règle la selle : jambe presque tendue quand la pédale est en bas.",
    "Résistance moyenne, cadence 80-90 tours/min.",
    "Buste relâché, mains posées sur le guidon sans t'appuyer de tout ton poids.",
    "Tu dois être essoufflé mais capable de parler (5-6/10)."],
   ["Selle trop basse (genoux qui souffrent)", "Résistance trop dure qui fait pédaler lentement", "Dos rond et épaules crispées"],
   [(figure(vb, [("line", 84, 118, 98, 172, 6, SOFT), ("line", 142, 98, 132, 172, 6, SOFT), ("line", 70, 116, 96, 116, 6, INK),
                 ("rect", 66, 172, 96, 8), ("line", 134, 98, 150, 98, 5, INK)]), "Position")])
