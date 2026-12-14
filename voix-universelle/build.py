# Fiche d'enregistrement : clone de voix polyvalent (toutes chaînes, toutes applis).
# Usage : python3 build.py  puis  node pdf.cjs
import html, re

TEXT = """[naturel · présentation] Bonjour, et bienvenue. ⏸ Je m'appelle Alaa, et ici, on prend le temps de comprendre les choses. Simplement. Sans blabla. ⏸ Installe-toi, on commence.
[conteur · histoire] Il était une fois un petit village, perdu entre deux montagnes. ⏸ Chaque matin, un vieil homme ouvrait sa boutique, saluait les enfants… et attendait. Personne ne savait vraiment quoi. ⏸ Jusqu'au jour où une lettre est arrivée.
[pédagogue · explication] Alors, comment ça marche ? ⏸ Une intelligence artificielle, c'est un programme qui apprend à partir d'exemples. On lui montre des millions de textes, d'images ou de sons, et elle repère des régularités. ⏸ Le prompt, c'est simplement la consigne qu'on lui donne. Rien de magique : des statistiques, beaucoup de calcul, et un peu de cloud.
[énergique · accroche de short] Stop ! ⏸ Tu penses être à l'abri ? Regarde bien ce qui va suivre. Trente secondes. Une seule question. Et la réponse va te surprendre !
[précis · chiffres et dates] Quelques repères. ⏸ Le quatorze juillet mille sept cent quatre-vingt-neuf. ⏸ Deux mille vingt-six. ⏸ Trois virgule cinq pour cent. ⏸ Mille deux cent cinquante euros. ⏸ Dix heures trente, cent dix kilomètres-heure, et vingt-quatre heures sur vingt-quatre.
[doux · calme] Maintenant, on respire doucement. ⏸ Ferme les yeux. La lune est ronde, le ciel est tranquille, et tout le monde se repose. ⏸ Bonne nuit, petit cœur. Demain est un nouveau jour.
[sérieux · information] Un point important. ⏸ Les informations présentées ici ont été vérifiées à partir de sources publiques. Si une erreur s'est glissée, nous la corrigerons, et nous le dirons clairement.
[curieux · question] Et toi, tu en penses quoi ? ⏸ Est-ce que tu aurais fait pareil ? Ou est-ce que tu aurais tout arrêté avant la fin ? ⏸ Franchement… je me pose encore la question.
[familier · conversation] Bon. ⏸ Je vais être honnête avec toi : la première fois, j'ai complètement raté. Mais genre, vraiment raté ! ⏸ Bref. On a recommencé, et cette fois, ça a marché.
[surpris · émotion] Attends… ⏸ c'est pas possible. Tout ça, en une seule nuit ? ⏸ Incroyable.
[grave · tension] Et puis, sans prévenir, tout s'est arrêté. ⏸ Plus de lumière. Plus de bruit. ⏸ Juste le silence.
[convaincant · appel à l'action] Si cette vidéo t'a appris quelque chose, abonne-toi et active la cloche. ⏸ Partage-la à quelqu'un qui en a besoin. Ça m'aide énormément, et c'est gratuit.
[chaleureux · conclusion] Merci d'avoir été là jusqu'au bout. ⏸ Prends soin de toi, et à très bientôt."""

CONSIGNES = """
<h2>1 · Principe</h2>
<p>Un clone instantané reproduit <b>la moyenne</b> de ce que tu lui donnes. Pour qu'il serve partout (chaînes, applis, enfants, shorts, narration), il faut un enregistrement <b>au centre</b> : ta voix naturelle et vivante, avec des variations <b>modérées</b>. Pas de cri, pas de chuchotement, pas de voix de personnage : un excès tire tout le clone de son côté.</p>
<p>La variété (calme, énergique, sérieux) viendra ensuite du <b>texte</b> et des <b>réglages de génération</b> (partie 5), pas de l'enregistrement.</p>

<h2>2 · Réglages Audacity (une seule fois)</h2>
<ol>
<li><b>Micro</b> : barre « Périphérique » → ton micro (USB de préférence), canal <b>1 (Mono)</b>.</li>
<li><b>Fréquence du projet</b> : <b>44 100 Hz</b> (en bas à gauche, ou Édition → Préférences → Qualité).</li>
<li><b>Niveau</b> : pics entre <b>−12 et −6 dB</b>, jamais dans le rouge. On ajuste le gain du micro, pas la voix.</li>
<li><b>Pièce</b> : calme, rideaux tirés, porte fermée, téléphone en silencieux, aucun ventilateur ni frigo. Une pièce avec des tissus sonne mieux qu'une pièce vide.</li>
<li><b>Distance</b> : bouche à <b>15–20 cm</b>, légèrement de côté contre les « p » et « b » qui claquent.</li>
<li><b>Tout en une seule session</b> : même jour, même micro, même distance, même pièce. Un mélange de prises différentes rend le clone instable.</li>
</ol>

<h2>3 · Comment lire</h2>
<ul>
<li><b>Ton de base</b> : toi qui expliques quelque chose à un ami intéressé. Naturel, clair, souriant.</li>
<li><b>Les indications entre crochets</b> ([doux], [énergique]…) sont des <b>nuances</b>, pas des rôles. Reste toujours reconnaissable : +20 % d'énergie, pas +200 %.</li>
<li><b>⏸</b> = courte pause d'une demi-seconde. Les nombres sont écrits en lettres pour fixer la prononciation.</li>
<li><b>Erreur ?</b> Ne t'arrête pas : 2 secondes de silence, puis relis la phrase entière. Tu couperas ensuite.</li>
<li><b>Avant</b> : un verre d'eau à température ambiante, ni lait ni café. Lis le texte une fois à voix haute pour t'échauffer, sans enregistrer.</li>
</ul>

<h2>4 · Après l'enregistrement</h2>
<ol>
<li>Coupe les erreurs, toux, respirations bruyantes et blancs de plus de 2 s (sélection → <b>Suppr</b>). Garde les respirations naturelles légères.</li>
<li><b>Effets</b> : au maximum <b>Effet → Volume et compression → Normaliser à −1 dB</b>. Pas d'écho, pas d'égaliseur, pas de réduction de bruit agressive : le clone copierait le défaut.</li>
<li><b>Vérifie la durée</b> : vise <b>2 min 30 à 3 min</b> de parole nette après nettoyage.</li>
<li><b>Export</b> : Fichier → Exporter l'audio → <b>WAV</b> (ou MP3 192 kbit/s). Nom : <b>voix-universelle-FR.wav</b>.</li>
<li><b>ElevenLabs</b> : Voices → Add a new voice → <b>Instant Voice Clone</b> → dépose le fichier → nom : <b>Voix-Universelle-FR</b> → coche la confirmation de droits.</li>
</ol>
<p class="note">⚠️ Repères à vérifier dans la documentation ElevenLabs du moment : 1 à 3 minutes suffisent généralement pour un clone instantané, et davantage n'améliore pas forcément le résultat. Un clone professionnel demande beaucoup plus d'audio (souvent 30 min et plus) et une offre supérieure : pour lui, le meilleur matériau sera tes vraies narrations d'épisodes, pas une fiche.</p>

<h2>5 · Réglages de génération par usage (points de départ)</h2>
<table>
<tr><th>Usage</th><th>Stability</th><th>Similarity</th><th>Style</th><th>Speed</th></tr>
<tr><td>Narration longue, documentaire (réglage déjà validé sur F&amp;R)</td><td>0,50</td><td>0,80</td><td>0,15</td><td>1,0</td></tr>
<tr><td>Shorts énergiques, accroches</td><td>0,35–0,40</td><td>0,80</td><td>0,30–0,40</td><td>1,05–1,1</td></tr>
<tr><td>Pédagogie, information, application</td><td>0,55–0,60</td><td>0,80</td><td>0,10</td><td>1,0</td></tr>
<tr><td>Enfants, calme, douaas (Sakina)</td><td>0,65–0,70</td><td>0,80</td><td>0,05–0,10</td><td>0,90–0,95</td></tr>
</table>
<p class="note">Modèle : <b>eleven_multilingual_v2</b> pour la stabilité ; speaker boost activé. ❓ Ces valeurs sont des hypothèses de départ, pas des règles officielles : on les cale par un test d'écoute. Les balises d'émotion du type [whispers] ou [excited] n'existent que sur certains modèles récents (⚠️ à vérifier).</p>

<h2>6 · Test de validation (5 min, avant toute production)</h2>
<ol>
<li>Génère ces 4 phrases avec les 4 réglages ci-dessus :
<br>« Tu penses être à l'abri ? Regarde bien. »
<br>« En mille neuf cent vingt, à Boston, tout a commencé par une promesse. »
<br>« Ferme les yeux, petit cœur, et respire doucement. »
<br>« Le prompt, c'est la consigne qu'on donne à l'intelligence artificielle. »</li>
<li>Note chaque rendu de 1 à 5 : ressemblance, naturel, prononciation.</li>
<li><b>Règle de décision</b> : si un usage reste sous 3/5 malgré les réglages, crée pour lui un <b>clone spécialisé</b> (même méthode, texte du seul registre concerné) au lieu de forcer le clone universel.</li>
</ol>
"""

CSS = """@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@700&display=swap');
@page{size:A4;margin:15mm 16mm}
body{font-family:Inter,Arial,sans-serif;color:#15171C;font-size:11.5pt;line-height:1.5}
.head{background:#1B2433;color:#F3F5F8;padding:16px 18px;display:flex;gap:16px;align-items:center}
.badge{width:52px;height:52px;border-radius:50%;background:conic-gradient(#3FA7A0 0 33%,#E9A23B 0 66%,#7C6FE0 0);display:flex;align-items:center;justify-content:center}
.badge span{width:26px;height:26px;border-radius:50%;background:#1B2433}
h1{font-family:'Space Grotesk';font-size:21pt;margin:0}
.meta{font-family:'JetBrains Mono';font-size:9pt;color:#9FD8D3;letter-spacing:.5px;margin-top:3px}
.box{border-left:5px solid #3FA7A0;background:#EEF6F5;padding:10px 14px;margin:12px 0}
h2{font-family:'Space Grotesk';font-size:13.5pt;margin:18px 0 6px;color:#1B2433;border-bottom:2px solid #DDE3EA;padding-bottom:3px}
li{margin:3px 0}.note{font-size:9.8pt;color:#555}
table{border-collapse:collapse;width:100%;font-size:10pt;margin:6px 0}
th,td{border:1px solid #D5DBE3;padding:5px 7px;text-align:left;vertical-align:top}
th{background:#1B2433;color:#fff;font-weight:600}
td:not(:first-child){font-family:'JetBrains Mono';white-space:nowrap}
.read{page-break-before:always}
.read p{font-size:16pt;line-height:1.7;margin:0 0 13px}
.read .tag{font-family:'JetBrains Mono';font-size:9.5pt;color:#2E8A84;display:block;letter-spacing:.3px}
"""

paras = []
for line in TEXT.split('\n'):
    m = re.match(r'\[(.*?)\]\s*(.*)', line)
    paras.append(f'<p><span class="tag">[{html.escape(m.group(1))}]</span>{html.escape(m.group(2))}</p>')
clean = re.sub(r'\[.*?\]\s*', '', TEXT).replace('⏸', '…')
words = len(re.sub(r'\[.*?\]|⏸', '', TEXT).split())
page = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Clone de voix polyvalent</title><style>{CSS}</style></head><body>
<div class="head"><div class="badge"><span></span></div><div><h1>Clone de voix polyvalent · Français</h1>
<div class="meta">TOUTES CHAÎNES · APPLIS · ENFANTS · SHORTS · NARRATION · ~{words} MOTS · ≈ 2 MIN 30 À 3 MIN</div></div></div>
<div class="box"><b>Fichier à exporter :</b> voix-universelle-FR.wav<br><b>Nom dans ElevenLabs :</b> Voix-Universelle-FR<br>
Un seul enregistrement de référence, conçu pour servir à Sakina Kids, Fortunes &amp; Ruines, IA vs Humains et tes futures applis. Il couvre 13 registres, les chiffres, les dates, les anglicismes courants et tous les sons du français.</div>
{CONSIGNES}
<div class="read"><h2>7 · Texte à lire</h2>{''.join(paras)}</div>
</body></html>"""
open('Clone-Voix-Polyvalent_FR.html', 'w').write(page)
open('Clone-Voix-Polyvalent_FR.txt', 'w').write(clean + '\n')
print(words, 'mots')
