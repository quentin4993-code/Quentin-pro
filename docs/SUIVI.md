# Suivi du projet

> Mettre à jour à chaque session de travail.

## État actuel

| Élément | Statut |
|---|---|
| Installation Remotion | ✅ v4.0.543 |
| Méthode d'envoi des vidéos lourdes (Releases GitHub) | ✅ Validée |
| Direction artistique | ✅ Validée — voir [DA.md](DA.md) |
| Méthode de travail | ✅ À jour — voir [METHODE.md](METHODE.md) |
| Vidéo Jour 3 (`Jour3`) | ✅ V5 validée (« parfait ») |
| Vidéo Jour 4 (`Jour4`) | 🟡 V5 livrée — en attente de retours |

Légende : ✅ fait · 🟡 en cours · ⬜ à faire · ⛔ bloqué

## Vidéos

| ID composition | Sujet | Format | Durée | Statut | Source | Fichier final |
|---|---|---|---|---|---|---|
| `Jour3` | Vlog course « Jour 3/22 », sortie longue 10 km | 1080×1920 · 30 fps | 43 s | ✅ V5 validée | `rushes-1` | `out/Jour3-TikTok-V5.mp4` |
| `Jour4` | Classement du matériel de trail (indispensable / utile / pas indispensable) | 1080×1920 · 30 fps | 1 min 21 | 🧪 V7 (DA neutre) | Release `jour-4` | `out/Jour4-TikTok-V7-neutre.mp4` |
| `Jour5` | « Jour 5/22 » séance renfo : intro, sac, échauffement, circuit, corde à sauter | 1080×1920 · 30 fps | 63 s | 🟡 V2 | Release `jour-5` | `out/Jour5-TikTok-V2.mp4` (+ `-sans-musique`) |
| `Jour5Court` | Version courte du Jour 5 (ouverture dans l'action) | 1080×1920 · 30 fps | 22 s | 🧪 test | Release `jour-5` | `out/Jour5-COURT-V1-AVEC-MUSIQUE.mp4` / `-SANS-MUSIQUE` |
| `Jour6` | « Le D+ expliqué simplement » (Communauté, au bureau) | 1080×1920 · 30 fps | 49 s | 🟡 V1 | Release `jour-6` | `out/Denivele-V1-SANS-MUSIQUE.mp4` (+ `-AVEC-MUSIQUE`) |
| `Lent` | « Courir lentement pour progresser » (Communauté, au bureau) | 1080×1920 · 30 fps | 38 s | 🟡 V1 | Release `jour-1` | `out/Lent-V1-SANS-MUSIQUE.mp4` (+ `-AVEC-MUSIQUE`) |
| `Semaine` | « Combien de fois par semaine courir quand on débute » (Communauté) | 1080×1920 · 30 fps | 34 s | 🟡 V1 | Release `jour-2` | `out/Semaine-V1-SANS-MUSIQUE.mp4` (+ `-AVEC-MUSIQUE`) |
| `HelloWorld` | Test d'installation | 1920×1080 · 30 fps | 5 s | ✅ | — | — |

## Prochaines étapes

- [ ] Recevoir les rushes du jour suivant (`rushes-2`) avec le numéro du jour et la distance
- [ ] Monter en suivant [METHODE.md](METHODE.md) et [DA.md](DA.md)
- [ ] (Option) Faire une version « modèle » réutilisable si la série garde la même structure

---

## Historique des demandes de Quentin

| # | Demande | Ce qui a été fait |
|---|---|---|
| 1 | Installer Remotion | Projet Remotion + React + TypeScript, rendu de test |
| 2 | Créer les fichiers suivi, méthode, DA | `docs/SUIVI.md`, `docs/METHODE.md`, `docs/DA.md` |
| 3 | Pouvoir m'envoyer des vidéos lourdes | Dossier `public/videos/` (limite 25 Mo) puis **Releases GitHub** (2 Go) avec lien pré-rempli |
| 4 | Peut-on travailler sur iPad / téléphone ? | Non en direct : seulement sur ordinateur (Claude Desktop). Sur iPad → Releases |
| 5 | Première vidéo : hook écrit, sous-titres classiques, musique adaptée, vidéo dynamique qui donne envie de rester | V1 : transcription Whisper, hook, sous-titres, musique, coupes, appel à s'abonner |
| 6 | Ajouter des animations + enlever le « JOUR 3/22 » d'origine (répétition) | V2 : texte d'origine effacé, animations ajoutées |
| 7 | Trop de zooms et de flashs, plans trop courts (« bâclé ») ; ajouter une ligne de circuit en bas départ → arrivée ; hook et fin « super cool » | V3 : zooms/flashs/secousses retirés, plans de 1,5–3,5 s avec fondus, **ligne de parcours** |
| 8 | Trop d'écritures en jaune ; enlever « CAP SUR L'OCÉAN », « LES 5 DERNIERS KM », « ON NE LÂCHE RIEN » | V4 : plus de mots en jaune ni de gros textes sur les paysages (et « C'EST PARTI ») |
| 9 | Enlever la jauge « mi-parcours » du haut (doublon) ; musique nulle → plus motivante ; « fais quelque chose de bien » | V5 : jauge du haut retirée, vraie musique « Raving Energy » (Kevin MacLeod) ; fichiers numérotés par version |
| 10 | Enregistrer tout ce qu'on s'est dit et ma DA pour les prochaines vidéos | DA, méthode, suivi et `CLAUDE.md` mis à jour |
| 11 | Photo de couverture TikTok dans le style du hook | 2 couvertures : `out/Couverture-Jour3-Course.jpg` et `out/Couverture-Jour3-Visage.jpg` |
| 12 | Description TikTok accrocheuse | 3 options dans `docs/DESCRIPTIONS.md` |
| 14 | Raccourci pour envoyer les vidéos lourdes | Page https://claude.ai/artifact/RYnegRCEi893sVQPtRhuJx |
| 13 | « MON 1ER TRAIL » fait croire que je cours le trail, alors que je le **prépare** | Couvertures → « PRÉPA 1ER TRAIL » (V2), descriptions corrigées, règle ajoutée dans la DA et `CLAUDE.md` |

---

## Journal

### 2026-11-15 — Mise en place
- Installation de Remotion, React et TypeScript ; composition de test `HelloWorld`.
- Création de `SUIVI.md`, `METHODE.md`, `DA.md`.
- Envoi de vidéo : le dossier `public/videos/` ne suffit pas (25 Mo max par le site GitHub) → **Releases GitHub** (`rushes-1`) : `rush1.mov`, 51 s, vertical 4K, vlog course « JOUR 3/22 ».
- Environnement cloud **« Quentin-pro »** créé : accès à huggingface.co (transcription) puis incompetech.com (musique).

### 2026-11-15 — Jour 3, V1
- Transcription Whisper, sous-titres corrigés.
- Musique synthétisée maison (abandonnée depuis).
- Montage 51 s → 38 s, hook, sous-titres, barre de progression, appel à s'abonner ; voix normalisée.

### V2
- Texte « JOUR 3/22 » d'origine effacé (`scripts/prepare_rush.sh`, option `DELOGO`) et caché sous le hook.
- Animations : transitions flou/zoom, mots-clés en jaune, compteur 10 KM, carte mi-parcours, gros textes sur les paysages, secousses. *(La plupart retirées ensuite.)*

### V3 — retours
- Retiré : zooms, flashs/flous, secousses de l'image. Plans de paysage rallongés (1,5–3,5 s) avec fondus de 6 images.
- Ajout de la **ligne de parcours** en bas (`src/tiktok/Circuit.tsx`). Barre du haut retirée.

### V4 — retours
- Retiré : mots en jaune dans les sous-titres, gros textes sur les paysages.

### V5 — retours (validée : « parfait »)
- Retiré : carte « MI-PARCOURS » en haut.
- Musique : « Raving Energy » – Kevin MacLeod, CC BY 4.0, passage 1:11 → 1:55 (`public/music/raving-energy.mp3`). Crédit à mettre dans la description TikTok.
- Fichiers livrés avec numéro de version (`out/Jour3-TikTok-V5.mp4`).

### Enregistrement de la DA
- `docs/DA.md` réécrit avec tous les choix validés et la liste de ce qu'il ne faut plus faire.
- `docs/METHODE.md` réécrit avec le processus complet (envoi → préparation → transcription → montage → rendu → livraison).
- `CLAUDE.md` ajouté à la racine pour que les prochaines sessions appliquent la DA automatiquement.

### Couverture Jour 3
- Composant `src/tiktok/Cover.tsx` + compositions `CoverJour3Course` (image à 41,3 s) et `CoverJour3Visage` (image à 24,5 s).
- Fichiers : `out/Couverture-Jour3-Course.jpg`, `out/Couverture-Jour3-Visage.jpg`.

### Nettoyage
- Fichiers de travail supprimés à la demande de Quentin (il a tout enregistré) : rushes téléchargés (`public/videos/`), images de couverture (`public/covers/`), rendus (`out/`), fichiers temporaires.
- Gardé : DA, méthode, suivi, descriptions, code du montage, police et musique.
- Pour refaire un rendu du Jour 3 : retélécharger `rushes-1` depuis les Releases (si elle existe encore) puis relancer `scripts/prepare_rush.sh` (voir `METHODE.md`).

### 2026-11-16 — Jour 4, V1
- Rushes : Release `jour-4` (3 fichiers DJI Mimo) : 2 prises de l'intro (4 s) + face caméra intérieur de 4 min 09, sans images de course.
- Sujet : classement de 12 objets (gilet, flasques, frontale, veste, gels/barres, bâtons, lunettes, casquette/buff, crème anti-frottement, sifflet, montre GPS, écouteurs).
- Source unique `public/videos/jour4.mp4` = intro (prise a, 0,3 → 3,6 s) + vidéo principale ; temps de la principale décalés de +3,3 s.
- Montage 4 min 09 → 1 min 04 : pauses, répétitions et ratés de fin coupés ; coupes vérifiées en retranscrivant le son monté.
- Pas de ligne de parcours ni de compteur km (pas de course) → **tableau de classement** en haut (`src/tiktok/TierBoard.tsx`), « entre les deux » = étiquette en pointillés à cheval sur deux colonnes.
- Hook « MATOS DE TRAIL / INDISPENSABLE ? / Jour 4/22 · prépa 1er trail ». Musique « Raving Energy » (version longue `raving-energy-long.mp3`), basse sous la voix, fondu de fin.
- Couvertures : `out/Couverture-Jour4-Visage-V1.jpg`, `out/Couverture-Jour4-Large-V1.jpg`. Descriptions : `docs/DESCRIPTIONS.md`.

### Jour 4, V2 — retours
- Retiré « Jour 4/22 » partout (hook, couvertures, descriptions) : « ça n'a rien à voir ».
- Fin : « Abonne-toi pour la suite » au lieu de « pour suivre les 22 jours ».
- Hook : « MATOS DE TRAIL / INDISPENSABLE ? / Mon classement honnête ». Couvertures : même texte.
- Règles ajoutées dans `DA.md` et `CLAUDE.md`.

### Jour 4, V3 — bruitages
- Demande : ajouter des bruitages (clics, pops) pour plus de dynamisme, notamment quand les objets se rangent.
- Bruitages générés par `scripts/make_sfx.py` → `public/sfx/` : pop (aigu INDISPENSABLE / moyen UTILE / grave PAS INDISPENSABLE), whoosh + impact sur le hook, whoosh à l'apparition du tableau, ding sur « Abonne-toi ».
- Activés par `sfx: true` dans le montage. Vérifié : 12 pops alignés sur les verdicts, ~7 dB sous le niveau global.

### Jour 4, V4 — retours
- « On ne voit pas les objets » → à l'annonce de chaque objet, une **carte** (icône + nom) entre à droite du visage ; au verdict elle **vole** jusqu'à sa colonne, l'étiquette rebondit avec un flash jaune.
- « Pas d'animation de bruit au placement » → whoosh à l'arrivée de la carte, whoosh au départ du vol, **pop bien audible** (volume 0,9) à l'atterrissage.
- « Trop bref » → explications remises pour chaque objet (blancs > 0,35 s coupés) : 1 min 04 → 1 min 53.
- Icônes : Material Design Icons (Apache 2.0) dans `src/tiktok/icons.ts`, casquette dessinée à la main.
- Sous-titres refaits à partir du son monté (`subtitleTime: "output"`) puis relus à la main.

### Jour 4, V5 — retours
- « Garde pas tous les détails, alterne entre les deux » → verdict + **une** explication par objet : 1 min 53 → 1 min 21.
- Synchro vérifiée : son final retranscrit = temps des sous-titres (écart ≤ 0,1 s).

### 2026-11-17 — Jour 4, V6 : test DA « neutre », sans musique
- Musique électro supprimée de la vidéo **et du projet** (« plus jamais ce genre de son »). Vérifié : pendant les blancs, −58 dB (silence) au lieu de −41 dB.
- Nouvelle présentation « moins IA, plus naturelle » : Inter en casse normale, beige / marron / blanc + bleu, hook en simple phrase, sous-titres à ombre légère, tableau et cartes beiges, fondus doux, fin en pastille.
- Bruitages gardés mais plus discrets (pas d'impact au hook, pas de ding).
- Composition `Jour4Neutre` (`theme: "neutre"`).

### Jour 4, V7 — retours
- V6 avait modifié les textes (hook fusionné, libellés en minuscules) : **refusé**. V7 reprend **exactement** les textes de la V5 ; seule la présentation (police, couleurs, animations) change.
- Règle ajoutée dans `CLAUDE.md` et `DA.md` : un changement de DA ne touche jamais aux textes.

### 2026-11-17 — Jour 5, V1 (séance renfo)
- 11 rushs (Release `jour-5`), remis dans l'ordre de tournage par l'heure enregistrée. Intro montée 1 → 3 → 2 (la vidéo 2 commence par « mais avant ça » : elle suit logiquement la 3).
- Les vidéos du sac (tournées après la séance) placées juste après l'intro, comme demandé.
- Hook « Pas un seul kilomètre aujourd'hui… et pourtant, ça va piquer. » + « Jour 5/22 · prépa 1er trail ». « RENFO » révélé entre les mains au moment où elles s'ouvrent (5,15 → 6,35 s du rush).
- Carte « Le programme » synchronisée avec la voix ; échauffement (élastique, tête, hanches, genoux) ; circuit (squats, pompes, fentes, burpees, « 10 répétitions », « Circuit training · 5 tours ») ; corde à sauter « 5 × 1 minute » ; fin « Abonne-toi pour la suite ».
- Musique : « RetroFuture Clean » (Kevin MacLeod, funk-rock, sans synthé), montée d'énergie de 2:04 calée sur le premier plan d'action ; coupes sur les temps (92 BPM). Voix ~12 dB au-dessus de la musique dans l'intro. Version sans musique livrée aussi.
- Couvertures : `Couverture-Jour5-Renfo-V1.jpg` (geste RENFO) et `Couverture-Jour5-Saut-V1.jpg` (burpee en l'air).

### Jour 5, V2 — retours (« le reste tout est nickel »)
- Corde à sauter : l'ancien passage (30,5 → 36,4 s) contenait un raté → remplacé par **41,2 → 47,3 s**, vérifié image par image (régularité du mouvement la plus haute du rush, corde qui passe à chaque tour).
- Musique : « RetroFuture Clean » refusée (« ça donne pas envie ») → **« Hotrock »** (Kevin MacLeod, rock 128 BPM, batterie / basse / guitare / saxos, tonalité majeure), départ fort de 1:37 calé sur le premier plan d'action ; coupes recalées sur le nouveau tempo (mêmes plans, mêmes textes).

### Jour 5 — version courte (test « 100 vues »)
- Constat : les vidéos plafonnent à ~100 vues (TikTok + Insta) → test d'une version **22 s** qui démarre dans l'action.
- Ouverture sur le burpee avec le hook **affiché dès la 1re image** ; puis RENFO + « séance renfo, let's go ! » ; sac ; élastique ; squats / pompes / fentes / burpees (~2,3 s chacun) ; corde (passage sans raté) ; « Abonne-toi pour la suite ». Mêmes textes et même style que la version longue.
- Coupes sur les temps de « Hotrock » ; musique baissée pendant la phrase. Livré avec et sans musique.
- À faire : comparer les stats (durée moyenne, % regardé en entier, vues) avec la version longue.

### 2026-11-17 — Jour 6 : « Le D+ expliqué simplement » (V1)
- 14 rushs au bureau (Release `jour-6`), une phrase par prise. Prises retenues : hook r14, définition r02 (meilleure des 4), r05, r06, r07, r08, r10 (plus fluide que r09), r11 et r12 (2e prise à l'intérieur du fichier).
- Phrase « même si tu finis là où tu as commencé… » non tournée → montrée par le schéma (Départ / Arrivée au même niveau, D+ 500 / D– 500).
- Schémas animés synchronisés sur les mots : définition + flèche ; profil 10 km (montées bleues +100/+200/+200, compteur D+ → 500 m ; descentes marron, D– 500 m) ; immeuble qui se remplit jusqu'à 170 étages ; règle 100 m D+ ≈ +1 km ; calcul 10 km + 500 m D+ ≈ 15 km à plat ; checklist « les kilomètres / le D+ » ; question + « Abonne-toi pour la suite ».
- Mise en page : schémas en bas (torse), sous-titres sous le menton, visage jamais caché. Pops discrets. Livré sans musique (principal) + avec « Hotrock » très bas.
- Couvertures : `Couverture-Denivele-Hook-V1.jpg` (10 km ≠ 10 km), `Couverture-Denivele-Question-V1.jpg` (C'est quoi le D+ ? + mini profil).

### D+ — V2 + miniatures « pro »
- V2 : rafale de 14 petits « D+ » qui apparaissent un par un (« tic » sonore à chacun) sur « et c'est à cause de ça ».
- Miniatures refaites (« mes images ressemblent à rien ») : silhouette détourée sur fond beige + courbes de niveau + profil + énorme « D+ » bleu derrière + bandeau titre. `out/Miniature-Denivele-Doigts-V1.jpg`, `out/Miniature-Denivele-Question-V1.jpg`.

### 2026-11-17 — « Courir lentement pour progresser » (V1)
- 13 rushs (Release `jour-1`). Prises : hook r02 (trail en premier, pause sur « courir… »), r04, r06, r08 (2e prise), r09, r10 (2e moitié = prise complète), r12, r13 (2e prise). Phrase « récup / blessures » non tournée.
- Cadrage différent (tête basse, mur libre) → schémas EN HAUT, sous-titres au-dessus de la tête.
- Animations : « LENTEMENT » lettre par lettre (tic par lettre) ; pastille « Le secret des coureurs qui progressent » ; barre 80 % très facile / 20 % ; « = endurance fondamentale » ; test de la parole (✓ parler, chanter, faire des phrases / ✗ essoufflé → trop vite) ; moteur (muscles + cœur qui bat) ; 20 % séances dures « tu envoies » ; question + « Abonne-toi pour la suite ».
- Miniatures « pro » : `Miniature-Lent-Surpris-V1.jpg` (80/20 · Cours plus lentement), `Miniature-Lent-Explique-V1.jpg` (LENT · Tu cours trop vite). Composant générique `CoverPro` dans `src/tiktok/CoverJ6Pro.tsx`.

### « Courir lentement » V2 — hook plus punchy
- Retour : « le hook est trop mou, les gens s'endorment ». Nouveau hook : arrivée caméra (recul rapide) + whoosh/impact, blocs POUR ALLER / PLUS VITE / EN TRAIL, / IL FAUT COURIR… au rythme de la voix avec tics, puis avancée caméra + assombrissement + « LENTEMENT » qui claque (gros impact). Sous-titres masqués pendant le hook (le texte animé les remplace). Reste inchangé.

### 2026-11-17 — « Combien de fois par semaine » (V1)
- 6 rushs (Release `jour-2`), plusieurs phrases par prise. Prises : r01 (2e « tu débutes »), r02 (2e prise « super motivé »), r03, r04, r05 (sans le « pour ma part » tronqué), r06.
- Phrases non tournées (2-3 sorties, repos, progrès pendant le repos) → montrées par la carte « semaine type ».
- Hook punch (arrivée caméra, TU DÉBUTES ? / UN CONSEIL : / NE COURS PAS TOUS LES JOURS qui claque). Cartes : piège du débutant ; jauges souffle / muscles ; semaine type 2-3 sorties + repos, + 1 séance ; compteur « Ma prépa trail » 2 → 5 séances ; question + abonnement.
- Miniatures pro : `Miniature-Semaine-A-V1.jpg` (2-3× · Pas tous les jours !), `Miniature-Semaine-B-V1.jpg` (REPOS · Combien par semaine ?).

### « Combien par semaine » V2
- Sous-titres déplacés **en bas** et **agrandis** (Inter 700, 60 px, ombre plus marquée). Préférence enregistrée dans `CLAUDE.md`.

### Miniatures « Combien par semaine » V2 (photo retouchée)
- Demande : « améliore ma tête, les photos sont pourries ».
- Nouvelles images choisies dans les rushes : yeux ouverts, sourcils levés, bouche fermée, sans micro devant la bouche (r06 à 2,76 s, r04 à 2,14 s).
- Retouche naturelle : `scripts/retouche_portrait.py` (débruitage, balance chaude, ombres/cernes relevées, lissage doux de la peau, netteté légère) + détourage qui ne garde que la silhouette (plus de main coupée au bord). Photo descendue (imgTop −80) : le micro passe derrière le bandeau titre.
- Fichiers : `out/Miniature-Semaine-C-V2.jpg` (2-3×), `out/Miniature-Semaine-D-V2.jpg` (REPOS). Compositions `MiniatureSemaineC/D`.
- **À faire pour toutes les prochaines miniatures** : choisir l'image image par image (expression, yeux, pas de micro) et passer la photo dans `retouche_portrait.py`.

### Vidéo courte « 3 exercices genoux » V1 (format 15-20 s)
- Rushes : Release `jour-1` (IMG_8950 hook mimé, 8951 fentes, 8952 chaise au mur, 8953 montée sur chaise). **Pas de voix** → vidéo portée par le texte + bruitages.
- Montage `src/tiktok/Genoux.tsx` (18,8 s) : hook punch « MAL AUX / GENOUX ? » calé sur les bras en croix, « 3 EXERCICES » sur les 3 doigts, étiquettes d'exercice (numéro + nom + reps) en haut, à gauche pour la montée sur chaise (la tête monte en haut de l'image), points 1/3-3/3, fin « 2× par semaine · Enregistre la vidéo » + « Abonne-toi pour la suite ».
- Répétitions vérifiées image par image : fentes 5,75-10,75 s, chaise 6,5-10,5 s, montée 6,5-11 s (pas de raté).
- Sorties : `out/Genoux-V1-SANS-MUSIQUE.mp4`, `out/Genoux-V1-AVEC-MUSIQUE.mp4` (Hotrock), couvertures `out/Couverture-1-Genoux-V1.jpg` (bras en croix, GENOUX) et `out/Couverture-2-Genoux-V1.jpg` (fente, 3).
- Fiche de tournage : `docs/tournage-genoux.html` (https://claude.ai/artifact/R7D7gDZkjGjCuWZ38aoxZR).

### Jour 6/22 — premier run social à Saint-Paul, V1 (montage sobre)
- Rushes : Release `jour-6` (IMG_8957 → 8976 + photo de groupe IMG_8992). Demande : « sobre et classique, laisser les mots comme je les ai dits, belles coupes sur les blancs ».
- `src/tiktok/Run6.tsx` + `run6.data.ts` (59,8 s) : 8 plans face caméra coupés au mot près (sous-titres Inter 700 58 px en bas), pastille « Jour 6/22 · prépa 1er trail » au début, 8 plans d'ambiance (falaises, groupe, coucher de soleil) en fondus de 6 images avec le son d'ambiance bas, pastille « Run social · 1re édition », fin sur la photo de groupe + « Abonne-toi pour la suite ». Pas de musique, pas d'effets.
- Vérifié en re-transcrivant l'audio final : aucun mot coupé.
- Sortie : `out/Jour6-RunSocial-V1.mp4`.

### J-17 — vidéo de lancement de la série « premier trail » V1 (nouveau style naturel)
- Rushes : Release `jour-17` (prise face caméra assis sur une chaise rouge devant la canne, plans trail / montée / coucher de soleil / drone) + affiche de la course et tracé de la sortie de 18 km envoyés en image.
- La course s'appelle **Leu Trail des Musées** (26 km / 560 D+). Quentin dit « urban trail de Saint-Lieu, la première édition » → coupé (« je vais prendre le départ… d'un trail de 26 km ») et l'affiche est montrée à ce moment-là.
- `src/tiktok/J17.tsx` (30,8 s) : coupes sur les blancs, voix de la prise face caméra qui continue sur l'affiche, le tracé « 18 km », le sentier, la montée, le coucher de soleil et le drone ; « J-17 » seul texte de hook ; sous-titres simples sans animation ; aucun bruitage ; fondu au noir final.
- Vérifié en re-transcrivant l'audio final : phrases complètes, coupe invisible à l'oreille.
- Sortie : `out/J17-Lancement-V1.mp4` (20 Mo).
- **V2** : le tracé seul est remplacé par la capture Strava (18,00 km · 484 m D+ · 2 h 22 min). Sortie `out/J17-Lancement-V2.mp4`.
- **V3** (Quentin : « tous mes moments de bug », « écran noir avec le chrono, ça ressemble à rien ») : faux départs retirés (« Moi c'est… » et « Ça veut dire que… » dits deux fois — repérés en re-transcrivant AVEC les hésitations, prompt « euh… »), plan de la mer sur « j'habite sur l'île de La Réunion », stats Strava (tracé + 18,00 km · 484 m · 2 h 22) en surimpression sur le plan où il court face à la mer au lieu de l'écran noir, plans selfie montée/mer ajoutés, micro-fondus audio de 2 images à chaque coupe. Sortie `out/J17-Lancement-V3.mp4`.
- **Leçon** : toujours re-transcrire le rendu final avec un prompt d'hésitations pour détecter les répétitions ; ne jamais montrer une capture d'écran plein écran, la poser sur une vraie image.
- **V4** (Quentin : « moi c'est Quentin deux fois », « au début on entend n'importe quoi ») : piste son reconstruite en **8 phrases complètes**, chaque phrase extraite et re-transcrite SEULE avant montage (bornes posées dans les silences mesurés au 1/20 s) : plus de bruit d'assise avant « Il me reste 17 jours », plus de « Moi c'est… » / « Ça veut dire que… » en double, plus de coupe au milieu de « départ d'… » (phrase « je vais prendre le départ » retirée : « Le 6 décembre 2026, un trail de 26 km… » sur l'affiche). Le son ne redémarre plus aux changements d'image. Rendu final re-transcrit : chaque phrase une seule fois. Sortie `out/J17-Lancement-V4.mp4` (24,6 s, 18 Mo).
- **Méthode à garder** : 1) transcrire la prise par fenêtres avec prompt d'hésitations (VAD coupé) ; 2) choisir uniquement des phrases complètes ; 3) mesurer l'énergie autour de chaque borne ; 4) re-transcrire chaque morceau seul ; 5) re-transcrire le rendu final.
- **V5** (retours précis de Quentin, « tout le reste c'est bien ») : respiration de 0,35 s entre « Le 6 décembre 2026, » et « un trail de 26 km » (l'affiche arrive sur ce temps, plus de coupe « collée ») ; plan de la mer prolongé (silence de 1 s après « j'habite sur l'île de La Réunion ») ; plan Strava prolongé sur « Ça veut dire » (on ne voit plus le moment où il attend avant de parler) ; petit logo « + S'abonner » façon TikTok sur le drone à « n'hésite pas à t'abonner » (demandé par Quentin, exception à la règle « pas de bouton »). Sortie `out/J17-Lancement-V5.mp4` (26,4 s, 19 Mo).
- **V6** : phrase d'une traite « Le 6 décembre 2026, je vais prendre le départ d'un trail de 26 km avec plus de 500 m de D+ » (raccord testé à l'oreille-machine sur 8 combinaisons : fin à 34,33 s sur le « d » de « de l'Urbain », reprise à 37,28 s sur « un » → « départ d'un trail »). Plus de silence ajouté. Piste voix unique `public/videos/j17/voice.wav` montée à l'échantillon près (6 ms de fondu par phrase) au lieu de morceaux Remotion arrondis à l'image. Le raccord est caché sous l'affiche (qui arrive à « je vais prendre le départ »). Sortie `out/J17-Lancement-V6.mp4`.

### ✅ 20 nov 2026 — retour de Quentin : « Le réel a super bien marché » (J-17, lancement)
- **Format validé** : prise face caméra assis (chaise dehors, micro), voix qui continue sur de vraies images (mer, affiche, plan de course + stats Strava en surimpression, drone), phrase de série « Il me reste X jours pour être capable de courir 26 km » + « J-X » seul texte de hook, sous-titres simples, aucun bruitage ni animation, logo « + S'abonner » sur le dernier plan.
- **À reproduire** pour chaque vidéo de la série (J-16, J-15…). Le numéro = jour de PUBLICATION ; une vidéo par jour, publiée le jour même (le 19/11 : lancement l'après-midi + sortie le soir, tous deux en J-17).
- Méthode audio obligatoire : phrases complètes uniquement, bornes dans les silences, piste voix montée à l'échantillon près (`voice.wav`), re-transcription du rendu final avec prompt d'hésitations.

### J-16 — renfo avec le groupe Sport & Co 974 V1
- Rushes : Release `jour-16` (intro, présentation du groupe, plans de la séance sur la piste, bilan, infos pratiques).
- Nouveau composant réutilisable `src/tiktok/Episode.tsx` (format validé J-17) + données `src/tiktok/j16.data.ts` générées : 11 morceaux de phrases vérifiés un par un (retirés : « hum » après « l'animer », « Ça se place… », « euh » avant « C'était juste exceptionnel », deux hésitations dans « petit jeu ludique avec des abdos, avec un peu de culture générale »). Voix `public/videos/j16/voice.wav` (chaque rush nettoyé + normalisé avant montage). Plans de la séance muets sur « où on se rejoint… », le circuit, le jeu et le lieu ; visage sur le reste ; « J-16 » ; logo « + S'abonner » sur la dernière phrase.
- Rendu final re-transcrit : chaque phrase une seule fois, aucune hésitation. Sortie `out/J16-Renfo-V1.mp4` (37 s, 24 Mo).
- **V2** (Quentin : « améliorer le son de ma voix, qu'on entende moins autour ») : réduction de bruit spectrale non stationnaire (`noisereduce`, prop_decrease 0,9) sur chaque rush, puis passe-haut 100 Hz, coupe-haut 11 kHz, −2 dB à 220 Hz (moins sourd), +3 dB à 3,2 kHz (voix plus claire), de-esser, compresseur, porte de bruit douce, normalisation (‑16 LUFS, **‑ar 48000 obligatoire** sinon loudnorm sort en 192 kHz). Bruit de fond dans les pauses : −45 dB → −61 dB. Même montage, son remplacé. Sortie `out/J16-Renfo-V2.mp4`.
- **À appliquer par défaut** à toutes les prochaines vidéos (voix dehors).

### J-15 — 10 km en 4 blocs de 15 min V1
- Rushes : Release `jour-15` (intro dans la voiture, explication des blocs, plans pendant la course, « Xe bloc terminé » après chaque bloc, plans de fin face à la mer) + temps intermédiaires Strava (IMG_9084) et résultat (IMG_9086).
- Blocs reconstitués avec les temps cumulés : bloc 1 (0-15 min) = km 1-2 ; bloc 2 (15-30) = km 3-5 ; bloc 3 (30-45) = km 6-7 ; bloc 4 (45-60) = km 8-9 + 0,6 km. Vitesse = 60 / allure.
- `src/tiktok/J15.tsx` + `j15.data.ts` (50,6 s) : allures du bloc (« Km 3 · 5:57 /km · 10,1 km/h ») affichées pendant les images du bloc et la phrase « bloc terminé » ; résultat Strava (tracé + 9,68 km · 6:12 /km · 1 h 00) sur le dernier plan face à la mer ; voix nettoyée (noisereduce + EQ) ; « hum » retiré dans l'explication. Sortie `out/J15-Blocs-V1.mp4` (34 Mo).
- **V2** (Quentin : « ma voix fait très robot ») : la réduction de bruit spectrale (`noisereduce`) abîme la voix quand il y a beaucoup de vent (rushes en courant) → remplacée par un traitement doux : passe-haut 120 Hz (vent), `afftdn` léger (nr 8), EQ, compresseur doux, normalisation. Même montage. Sortie `out/J15-Blocs-V2.mp4`.
- **Règle** : plus de `noisereduce` agressif. Traitement voix par défaut = la chaîne douce ci-dessus ; un peu de bruit naturel vaut mieux qu'une voix robotique.
- **V3** (Quentin : « on sent le début de chaque vidéo, les blancs… coupe tout nickel ») : chaque prise face caméra recoupée au plus près de la parole avec l'enveloppe sonore au 1/20 s (début et fin de chaque prise, souffle/vent avant de parler retiré) ; pauses internes coupées (« EF, … ensuite », « Deuxième bloc fini. … Ça pique », « Troisième bloc terminé. … Plus que un », « Quatrième bloc. … C'est fini »). 50,6 s → 43,9 s. Sortie `out/J15-Blocs-V3.mp4`.
- **Règle** : toujours couper chaque prise de 0,05 s avant le premier mot à 0,05 s après le dernier, et réduire toute pause > 0,25 s.

### J-14 — journée foot, vidéo « chill » V1
- Rushes : Release `jour-14` (6 prises face caméra + plan du terrain de foot). Pas de couverture (Quentin la fournit).
- Coupes automatiques au plus près de la parole (`scratchpad/tight.py` : enveloppe au 1/100 s, silences > 0,22 s réduits) puis vérifiées une par une à la transcription ; retirés : « euh » ×2, « uuune » traînant (« une session de foot »), blanc + « donc » hésitant avant « Ça m'a suffi pour ce week-end », fin hésitante « et de vous donner… pour… pour venir » (la phrase s'arrête à « je prendrai le temps de vous répondre »).
- Plan du terrain de foot sur « je vous mettrai juste le cadre où on a joué, qui était juste magnifique ». Logo « S'abonner » déplacé en haut (ne cache plus le visage sur les vidéos face caméra). Voix : traitement doux. Sortie `out/J14-Foot-V1.mp4` (41 s, 26 Mo).

### J-13 — récup étirements / mobilité à la plage + surprise tortue V1
- Rushes : Release `jour-13` (9 prises face caméra dont plusieurs doublons, 4 longues séquences d'étirements au DJI, plage, vagues, drone de la tortue).
- Tri : hook IMG_9133 (version complète « 26 km et 600 de D+ »), IMG_9134, IMG_9135 (meilleure version du programme + teaser surprise ; retirés : « euh » avant « de la mobilité », blanc avant « étirements » et « et puis »), IMG_9140 1re phrase seulement (« Je vais vous mettre des petites images de la plage qui est juste magnifique ») en voix sur vagues + plage. Écartés : IMG_9132 (incomplet), 9136/9139 (« euh »), 9137/9138 (doublons du teaser).
- Montage muet de 4 mouvements (bras au ciel, chien tête en haut, posture de l'enfant, squat bras tendu), puis la tortue au drone (recadrée ×1,3 pour mieux la voir, 8 s) et « S'abonner » sur la fin. Sortie `out/J13-Recup-V1.mp4` (33 s, 22 Mo).
- **V2** (Quentin : « laisse ma voix d'origine ») : son des rushes tel quel (aucun filtre), mêmes coupes, juste un réglage de volume global linéaire. Sortie `out/J13-Recup-V2.mp4`. **Règle pour toutes les prochaines vidéos : voix d'origine.**
- **V3** (Quentin : « on ne voit pas assez d'étirements ») : étirement bras au ciel pendant « Au programme, j'ai fait un petit peu des étirements » (au lieu du visage) + montage de 7 mouvements de 2,3 s (étirement épaule, posture de l'enfant, chat-vache, chien tête en haut, étirement de hanche, torsion allongée, squat bras tendu) avant la tortue. Voix d'origine. Sortie `out/J13-Recup-V3.mp4` (42 s, 27 Mo).
- **V4** (Quentin : « je préfère les deux autres vidéos où j'explique le programme », « coupe le son quand tu montres la mer », « plein de petites séquences d'étirements ») : explication = IMG_9139 (« Au programme du jour, étirement et mobilité, je me suis posé sur la plage, à Cap Homard » — 3 « euh » retirés) + IMG_9140 complète (images de la plage + teaser surprise), devant les palmiers. La mer (vagues + plage) est maintenant dans la partie sans voix. 11 courtes séquences d'étirements de 1,4 s. Voix d'origine. Sortie `out/J13-Recup-V4.mp4` (44 s, 28 Mo).

### J-12 — rando en forêt, perdu, demi-tour sous la pluie V1
- Rushes : Release `jour-12` (19 fichiers DJI : prises face caméra au départ / perdu / autre chemin / retour + plans de forêt, boue, escaliers, mousse, panneau, brume, fleur).
- Tri : hook r01 ; présentation r02 (2e essai, sans le nom de la rando ni les « euh / donc donc ») ; « je me suis perdu » r12 ; « autre chemin / portion fermée » r13 (sans « et là j'ai pris un autre chemin mais… ») ; récit du demi-tour r19 (pas r18, moins bon) avec « hum » et blancs retirés ; question aux abonnés r03 pour finir (« Hésitez pas à me dire en commentaire si vous préparez des courses en 2027… »).
- Plans : marche sur le sentier sur la présentation, montage muet de 6 s (chemin, escaliers, mousse, fleur), jungle sur « dans la jungle », panneau sur « portion du sentier fermée », brume sur « ça s'est mis à se couvrir », boue sur « la gadou », forêt sur « ravines ».
- Voix d'origine : aucun filtre, seulement un gain par prise pour égaliser le volume (+12 dB sur la prise « perdu », très basse). Sortie `out/J12-Rando-V1.mp4` (46 s, 29 Mo).

### J-11 — run social #3 (Cap La Houssaye → Saint-Paul) V1
- Rushes : Release `jour-11` (6 prises dans la voiture, 9 plans de la sortie, photo de groupe IMG_9206).
- Tri : hook IMG_9186 ; édition 3 IMG_9187 ; séance IMG_9190 (meilleure que 9188 ; « euh », « hum » et « donc donc » retirés) ; nouvelles personnes IMG_9191 ; « C'est parti ! » ; montage MUET de 7 plans (chemin, groupe qui court, mer, groupe sous la falaise, côte, plage au coucher de soleil, soleil) ; infos run social/renfo IMG_9192 (faux départ « je vous… je vous met… » retiré) avec la photo de groupe sur « comme ça je vous mettrai dans le groupe » + « S'abonner ».
- Voix d'origine (gain par prise seulement). Sortie `out/J11-RunSocial-V1.mp4` (45 s, 26 Mo). Couverture : selfie de groupe + « Run social #3 · J-11 · Cap La Houssaye ».

### J-10 — séance de côtes V1
- Rushes : Release `jour-10` (prises en K-way au départ, échauffement, arrivée « lieu du carnage », 2 montées, explication de la difficulté, fin 11 km).
- Tri : hook IMG_9211, programme 9212, K-way 9217 (« donc euh » retiré), objectif D+ et échauffement 9219 (pieds + chemin en image sur l'échauffement), arrivée 9220, « premier temps fini » 9223, « deuxième montée finie » 9226, difficulté 9227 (on garde « pas raide mais longue » + « tenir la régularité, c'est là où c'est dur » ; retirés : le détail faux plat et « 600, 600 mètres »), bilan 9232 (11 km). Écartés : bouts sans paroles utiles (« Quentin, Quentin… »).
- Deux passages muets pour la musique (6 s de montée, 3,6 s de paysage). Voix d'origine (gain par prise). Sortie `out/J10-Cotes-V1.mp4` (49 s, 30 Mo). Couverture : en pleine montée + « Séance de côtes · J-10 · 11 km ».

### J-10 — V2 (26/11/2026)
- Ajout du résultat Strava (demandé) : tracé orange + « Distance 10,73 km · D+ 323 m · Temps 1 h 19 », posé en haut sur un plan paysage (IMG_9229) pendant « On a fait presque 11 km. C'était bon, ça. Une bonne séance. ».
- Logo « S'abonner » décalé sur « Je suis content » pour ne pas chevaucher les chiffres.
- `Episode.tsx` accepte maintenant un champ optionnel `strava` (réutilisable pour les prochains épisodes).
- Livré : `out/J10-Cotes-V2.mp4` (~31 Mo).

### J-9 — V1 (27/11/2026) — jour de repos
- Rushes : 9249-9251 (face caméra à la plage), plans muets 9252 (plage), 9255 (arbres), 9256/9257 (mer), 9258/9259/9261 (couchant). 9255 « Bonsoir », 9260 « C'est 18h15 », 9261 « Moi je suis Kévin » non utilisés (son coupé).
- Pas de phrase « Il me reste 9 jours… » dans les rushes → hook « J-9 » seul.
- Coupés : « Non, plus sérieusement », « hum », « euh » (×3), « et euh… et voilà », « Voilà ». Montage vérifié par re-transcription.
- Voix d'origine, gain par prise. 3,2 s de couchant muet à la fin + « S'abonner ».
- Générateur : scratchpad `j9/gen.py` → `src/tiktok/j9.data.ts`, `public/videos/j9/voice.wav`.
- Livré : `out/J9-Repos-V1.mp4` (~17 Mo), couvertures `Couverture-J9-Oiseau.jpg` / `Couverture-J9-Couchant.jpg`.

### J-9 — V2 (27/11/2026)
- Ajout de IMG_9247 en ouverture : « Il me reste 9 jours pour être capable de courir 26 km et 600 de D+. » (volume aligné sur les autres prises).
- Ajout de IMG_9263 (soleil orange) en dernier plan, après le palmier ; fin de 3,6 s sans aucun son (vérifié : silence total).
- Tous les plans où Quentin ne parle pas restent muets.
- Livré : `out/J9-Repos-V2.mp4` (~19 Mo, 32 s).

### J-8 — V1 (28/11/2026) — dernière sortie longue
- 38 rushes (9268-9309) + capture Strava (IMG_9328 : 12,21 km · 339 m · 1 h 31).
- Histoire : intro « Il me reste 8 jours » → départ 5h30, même boucle que le début de la prépa → montage course muet (pieds, savane, selfie, pont, falaise) → « C'est dur aujourd'hui » → alimentation (2-3 jours mal mangé, jambes lourdes, « si t'as pas une bonne nutrition c'est mort ») → plans muets (flamboyant, falaise) → fin de sortie + Strava sur la mer → repos, dernière semaine, « on devrait être prêts » → route au soleil muette + S'abonner.
- Coupés : « Putain », 9273 (doublon 12-14 km), 9280 (5h30/chaleur), 9304, toutes les reprises et blancs. Re-transcription OK.
- Générateur : scratchpad `j8/gen.py`. Livré : `out/J8-SortieLongue-V1.mp4` (~35 Mo, 53 s), couvertures `Couverture-J8-Falaise.jpg` / `Couverture-J8-Course.jpg`, puis (demandé « meilleure couverture ») `Couverture-J8-Aube.jpg` (lever de soleil sur le sentier) / `Couverture-J8-Portrait.jpg`, titre « 12 km à 5h30 ».
- 3e série de couvertures J-8 (« Fais en d'autre ») : Cash (« Je l'ai payé cash »), Dur (« C'était trop dur »), Falaise2 (« Plus que 8 jours »), Pont (« Dernière sortie longue »).

### Carrousel J-6 « Ma prépa en chiffres » (30/11/2026)
- Chiffres Strava semaine par semaine (19 oct → 29 nov) : 227,6 km · 6 048 m D+ · 35 h 55 (arrondi « 36 h »). Plus grosse semaine 26 oct-1 nov (41,1 km · 8 h 31).
- 7 diapos (`src/tiktok/CarouselJ6.tsx`, compositions `CarJ6Insta` 1080×1350 et `CarJ6TikTok` 1080×1920, 1 image = 1 diapo) : couverture casquette/mer · 3 gros chiffres (piste de dos) · semaine par semaine (barres simples) · « 8 fois la distance, 10 fois le D+ » (trio) · « Jamais tout seul » (4 photos de groupe) · « Et des jours où j'en pouvais plus » · affiche « Rendez-vous le 6 décembre ».
- Photos dans `public/car-j6/` (non versionnées : photos de personnes). Livré : `out/carrousel-J6/J6-Insta-1..7.jpg` et `J6-TikTok-1..7.jpg`.
- Carrousel J-6 V1 mis à jour avec 3 nouvelles photos (sommet croix du Grand Bénare en couverture, mer de nuages, cascade) → 8 diapos (ajout « La Réunion comme terrain de jeu »).
- Version B (« fais autre chose pour voir ») : `src/tiktok/CarouselJ6B.tsx` (`CarJ6BInsta` / `CarJ6BTikTok`), un grand chiffre par photo en bas à gauche + petit trait orange Strava : 227 km · 6 048 m (≈ 2× le Piton des Neiges) · 36 h · 41 km (plus grosse semaine) · jamais tout seul · 6 jours · 26 km. Livré : `out/carrousel-J6-B/`.
- Version B retenue par Quentin. Comparatif D+ changé : « 10 fois le dénivelé de la course » (6 048 / 560 ≈ 10,8) au lieu du Piton des Neiges ; dernière diapo = affiche (comme sur sa capture).
- Couverture du carrousel B : phrase de la série « J-6 · Il me reste 6 jours pour être capable de courir 26 km » + « Ma prépa en chiffres », texte en haut dans le ciel (visage dégagé).

### J-4 — V1 (02/12/2026) — reprise sur la piste après la tempête
- Rushes dans une Release **brouillon** `jour-4` (même tag que l'ancien Jour 4) : téléchargés via `gh api … releases/assets/<id>` (Accept octet-stream).
- Histoire : « Il me reste 4 jours » → programme piste d'athlé 4-5 km → garder l'activation des jambes, reprendre gentiment sans forcer → montage course muet (pieds, selfies piste) → « 5 km terminés, ça fait du bien » → tempête hier → (plan muet : il boit) → « plus ça arrive, plus je me demande si je suis prêt… dans 4 jours je prends le départ de mon premier trail officiel » → abonnez-vous jusqu'à la ligne de départ → stade muet + S'abonner.
- Coupés : « à allure » (incompréhensible), « Là ça fait deux jours… » + passage EF (redites), « euh » ×4, « de… de », blancs. Re-transcription OK.
- Générateur : scratchpad `j4/gen.py` (sous-titres multi-coupes). Livré : `out/J4-Piste-V1.mp4` (~34 Mo, 52 s), couvertures `Couverture-J4-Piste.jpg` (« Reprise après la tempête ») / `Couverture-J4-Ciel.jpg` (« Suis-je prêt ? »).
- Couvertures J-4 avec la photo de Quentin sur la piste (envoyée) : `Couverture-J4-PhotoPret.jpg` (« Suis-je prêt ? ») / `Couverture-J4-PhotoTempete.jpg`.

### J-2 — V1 (04/12/2026) — dernière sortie au Cap La Houssaye, tortues
- 30 rushes (9446-9488). Gardés : intro « Il me reste 2 jours », « dernière sortie du programme », 4-5 km tranquille, « C'est parti, let's go », dauphins « exceptionnel », Cap La Houssaye meilleur endroit dauphins/tortues, et la réaction aux tortues (« Regarde-moi ça ! C'est beau ! Incroyable ! ») gardée avec le son (moment fort) sur les plans de tortue recadrés ×1,8.
- Son coupé : route sous la falaise, selfie course, couchant, mer, plans de fin. Écartés : plans de mer sans intérêt, « Bonsoir », passants, « ça ça ça », « pa pa pa », hallucinations whisper.
- Générateur : scratchpad `j2/gen.py`. Livré : `out/J2-Tortues-V1.mp4` (~26 Mo, 41 s), couvertures `Couverture-J2-Tortue.jpg` / `Couverture-J2-Cap.jpg`.
- **J-2 V2** (Quentin : « pourquoi t'as pas mis les dauphins », « tortue de meilleure qualité », « plus d'images de course », « dans l'ordre ») : dauphins qui surfent dans la vague (IMG_9467 8,4-11,8 s, recadré sur la vague), tortue de IMG_9485 (la plus nette, tête hors de l'eau) avec « Elle est belle ! » / « Oh la chance ! », recadrage tortues moins fort (×1,4 au lieu de ×1,8) ; 11 plans de course muets au lieu de 4, tout dans l'ordre du tournage (départ → côte/rochers/route/falaise/savane → dauphins → explication → route au couchant → tortues → fin). Livré : `out/J2-Tortues-V2.mp4` (~35 Mo, 55 s).
- **J-2 V3** (« on voit toujours pas les dauphins ») : ailerons repérés image par image et zoomés : IMG_9465 1,5-3,6 s (à côté du catamaran, zoom ×5), IMG_9470 0-3,6 s (zoom ×6), + dauphins dans la vague IMG_9467 au ralenti ×0,5 (zoom ×3). Les 3 plans enchaînés après la course, avant « On a eu la chance de voir un groupe de dauphins ». Livré : `out/J2-Tortues-V3.mp4` (~38 Mo, 60 s).
- **J-2 V4** (« tu fais de la merde », « l'oiseau sert à rien », « deux vidéos pareilles avec les coureurs ») : retiré le plan vague/oiseau (9467) et le doublon coureurs (9461) et le passant (9476) ; dauphins = 3 plans zoomés trouvés par détection automatique des ailerons (9465 à côté du catamaran, 9470 0-3,6 s, 9470 5,3-7 s le plus net : dos + aileron) ; étalonnage global plus chaud/contrasté/net à l'encodage final (eq + colorbalance + unsharp). Livré : `out/J2-Tortues-V4.mp4` (~38 Mo, 55 s).
- **J-2 V5** (« pourquoi tu zoomes, garde l'image de bonne qualité ») : plus aucun zoom, dauphins (9465, 9470 ×2) et tortues (9485-87) dans le cadre d'origine, pleine qualité. Livré : `out/J2-Tortues-V5.mp4`. Leçon : ne pas recadrer les rushs de Quentin, il préfère l'image d'origine nette.
- Couvertures J-2 nettes sans zoom (image la plus nette choisie par mesure de netteté) : `Couverture-J2-Selfie.jpg`, `Couverture-J2-Couchant.jpg`, `Couverture-J2-Tortue2.jpg`.

### J-1 — V1 (05/12/2026) — retrait du dossard
- Rushes ajoutés à la Release `jour-1` (9492-9504). Histoire : « Demain je cours mon premier trail officiel de 26 km et 600 de D+ » → « aujourd'hui je cherche mon premier dossard » → direction Saint-Leu, Leclerc Portail partenaire → montage muet (parking, galerie, retrait, file, bénévole) → « le dossard est récupéré, numéro 26184, ils sont beaux » → t-shirt (le laver, courir avec demain) → « rendez-vous à demain » → fin muette sur le dossard + S'abonner.
- Prises selfie en voiture (9502) **en miroir** : retournées (hflip) pour que le dossard se lise à l'endroit. Écartés : doublons 9495/9503/9504, « euh », bruit de sac plastique.
- Livré : `out/J1-Dossard-V1.mp4` (~28 Mo, 41 s), couvertures `Couverture-J1-Dossard.jpg` (« J'ai mon dossard ! ») / `Couverture-J1-Dossard2.jpg` (« Demain, c'est le jour J »).

### Carrousel J-1 « Mon sac pour demain » (05/12/2026)
- 3 photos de Quentin (tenue + dossard, eau/énergie, accessoires) → 5 diapos (`src/tiktok/CarouselJ1.tsx`, `CarJ1Insta` 1080×1350 / `CarJ1TikTok` 1080×1920) : couverture 3 photos + « Mon sac pour demain », puis 1 diapo par photo (photo entière sans recadrage sur fond flouté + liste du matériel), fin sur le dossard « Rendez-vous demain ». Style du carrousel J-6 B (Inter, trait orange).
- Photos dans `public/car-j1/` (non versionnées). Livré : `out/carrousel-J1/`.

### Jour J — Documentaire V1 (07/12/2026)
- 53 rushes (Release `jour-0`, DJI Osmo 4h20 → 9h32 + iPhone), renommés `d_HHMMSS` / `i_NNNN`, remis dans l'ordre de la journée (heure du nom DJI + ordre d'export iPhone).
- `src/tiktok/Doc.tsx` + `j0.data.ts` (généré par scratchpad `j0/gen.py`) : 35 plans verticaux découpés dans la 4K (aucun zoom), plans iPhone tenus de côté remis droits (transpose=2), son coupé sauf paroles et moments forts (« T'es prêt ou pas ? », compte à rebours du départ en gros chiffres, « il casse les pattes le sable », « allez allez », Km 10, Km 17, le gars en chaussures de paddle, « il reste 5 km », « Allez Quentin ! », arrivée).
- Frigo : date « Dimanche 6 décembre 2026 » en haut à gauche dès le noir, « 4h30 · Saint-Paul » apparaît quand la lumière du frigo s'allume (1,65 s). Repères sobres : 5h00 Direction Saint-Leu, 5h24 Saint-Leu, 6h00 Le départ, Km 10, Km 17, Km 21, L'arrivée.
- 2 min 17. Livré : `out/J0-Documentaire-V1.mp4` (< 50 Mo).
- **V2 paysage** (« garde les images en paysage ») : composition `DocPaysage` 1920×1080, chaque plan en image entière (`seg_XX_h.mp4`), date/heure en haut à gauche, sous-titres en bas. Livré : `out/J0-Documentaire-Paysage-V2.mp4`.
- **V3 paysage** : fin remplacée par les 2 nouveaux rushs (Release brouillon `jour-0`) : IMG_3261 (passage de l'arche filmé par un proche, « L'arrivée ») puis dji 09:32 recoupé, son d'ambiance gardé. Livré : `out/J0-Documentaire-Paysage-V3.mp4`.
- Couvertures documentaire : `Couverture-J0-Depart.jpg` (vertical, « Mon premier trail ») et `Couverture-J0-DepartH.jpg` (paysage 1920×1080), image du départ sous l'arche.
- **V4 avec musique** : « Inspired » – Kevin MacLeod (incompetech.com, CC BY 4.0, `public/music/inspired.mp3`), piano/cordes/batterie, montante, non électro ; mixée sous le documentaire V3 (fondu d'entrée 2,5 s, sortie 4 s), baissée automatiquement quand on parle (sidechain). Livré : `out/J0-Documentaire-Paysage-V4-AVEC-MUSIQUE.mp4` (V3 = version sans musique). Crédit à mettre dans la description.
- « Inspired » refusée (« j'aime pas »). **V5** : 2 essais — ROCK = « Hotrock » (Kevin MacLeod, déjà validée sur Jour 5) ; EPIQUE = « Movement Proposition » (Kevin MacLeod, orchestral). Même mixage (baisse auto sous la voix). Livrés : `out/J0-Documentaire-Paysage-V5-MUSIQUE-ROCK.mp4` / `-EPIQUE.mp4`.
- Couverture finale avec la photo médaille (IMG_9582) : `Couverture-J0-Medaille.jpg` (vertical, « Mon premier trail · 26 km · le documentaire »).

### Cilaos — V1 (15/12/2026) — montage simple sans son
- 33 rushes (Release `rushes-20261215-1108`, sortie du 14/12) : route de Cilaos (pont, tunnel, voiture, « Bienvenue à Cilaos », église) puis rando (panneau, sentier, roches, bassin, amie, escalade, selfie, vues, rivière, canyon, nuages).
- Demande : « fais un truc simple, prends les meilleures images, enlève le son ». 21 plans de 1,8 à 3 s dans l'ordre, paysage 1920×1080, aucun texte, aucun son, étalonnage léger, fondu de fin. Livré : `out/Cilaos-V1-SANS-SON.mp4` (48 s, 33 Mo).
- **V2** : ajout au départ de 2 vues de montagne sur la route (IMG_3314 2,8 s, IMG_3310 2,6 s) avant le pont. 53 s. Livré : `out/Cilaos-V2-SANS-SON.mp4`.
- **V3** : fin sans doublon (retiré le 2e plan de canyon presque identique), ajout de la vue sur les pics depuis la route du départ de rando, chaque rush n'apparaît qu'une fois. 54 s. Livré : `out/Cilaos-V3-SANS-SON.mp4`.

### Cilaos V4 (15/12/2026) — `out/Cilaos-V4-SANS-SON.mp4`
- Demande : « faire sortir des montagnes le nom de la rando BASSIN ROCHE ».
- Premier plan (i_3314) allongé à 3,8 s : titre « BASSIN ROCHE » (Montserrat 900, blanc) qui monte de derrière la crête, visible seulement dans le ciel (masque ciel image par image), passe derrière les arbres, puis s'efface. Reste du montage identique à V3 (55 s, sans son, 38,9 Mo).
- Script : `tools/cilaos/titre_bassin_roche.py`, liste des plans : `tools/cilaos/plans_v4.txt`.
