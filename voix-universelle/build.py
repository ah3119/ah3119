# Fiches d'enregistrement du clone de voix polyvalent : un PDF complet par langue.
# Usage : python3 build.py  puis  node pdf.cjs
import html, re
from texts import TEXT_FR, TEXT_EN, TEXT_AR

# ── Registres : consignes de lecture communes aux 3 langues ──────────────────
# (nom, multiplicateur de débit, consigne d'intonation)
REG = [
 ("Naturel · présentation", 1.00, "Ta voix de tous les jours, avec un léger sourire. Les phrases affirmatives finissent en descendant. C'est le registre de référence du clone."),
 ("Conteur · histoire", 0.90, "Un peu plus lent, voix posée. Ralentis sur « …et attendait », laisse un vrai suspense, puis baisse le ton sur la dernière phrase."),
 ("Pédagogue · explication", 1.00, "Clair, bien articulé. Monte légèrement sur la question d'ouverture et appuie sur les mots-clés, comme pour un ami qui découvre le sujet."),
 ("Énergique · accroche", 1.15, "Attaque nette sur le premier mot, phrases courtes et détachées, montée sur la fin. Énergie dans le souffle, pas dans le volume : tu ne cries jamais."),
 ("Précis · chiffres et dates", 0.85, "Lent et articulé. Chaque nombre est isolé par sa pause. Ton neutre et sûr, comme un présentateur qui donne un score."),
 ("Doux · calme", 0.80, "Environ 20 % plus lent, volume un peu plus bas mais jamais chuchoté. Voix souriante et finales très descendantes. Registre Sakina Kids."),
 ("Sérieux · information", 0.95, "Ton stable, sans sourire, débit régulier. Inspire confiance : pas de dramatisation."),
 ("Curieux · question", 1.00, "De vraies questions, avec une montée franche en fin de phrase. Le dernier mot (« Franchement… ») est pensif, en suspens."),
 ("Familier · conversation", 1.05, "Relâché, comme au téléphone avec un ami. Un petit rire est permis sur « vraiment raté ». Rythme parlé, pas lu."),
 ("Surpris · émotion", 1.00, "Premier mot suspendu, puis accélération. Le dernier mot est détaché, avec un vrai étonnement, sans surjouer."),
 ("Grave · tension", 0.85, "Plus lent et plus bas. Allonge les pauses (environ 1 s) entre les phrases courtes. Le dernier mot presque murmuré, mais audible."),
 ("Convaincant · appel à l'action", 1.05, "Direct, comme si tu regardais la caméra. Appuie sur les verbes d'action. Sourire sur le dernier mot."),
 ("Chaleureux · conclusion", 0.95, "Lent, sourire marqué, ton reconnaissant. Termine en descendant doucement."),
]

# ── Mots à appuyer, par langue (soulignés dans le texte) ─────────────────────
APPUI = {
 "FR": [["comprendre","Simplement"],["attendait","lettre"],["exemples","consigne","magique"],["Stop","abri","surprendre"],[],
        ["doucement","nuit"],["vérifiées","clairement"],["toi","pareil","encore"],["complètement","vraiment","marché"],
        ["possible","seule nuit"],["tout","silence"],["abonne-toi","Partage-la","gratuit"],["bout","bientôt"]],
 "EN": [["understand","Simply"],["waited","letter"],["examples","instruction","magical"],["Stop","safe","surprise"],[],
        ["slowly","night"],["checked","clearly"],["you","same","still"],["completely","really","worked"],
        ["impossible","single night"],["everything","silence"],["subscribe","Share","free"],["end","soon"]],
 "AR": [["لنفهمَ","ببساطة"],["وينتظر","رسالة"],["الأمثلة","التعليمةُ","سحرَ"],["توقّف","مأمن","سيفاجئك"],[],
        ["بهدوء","خير"],["التحقّقُ","بوضوح"],["وأنت","نفسه","زلتُ"],["تمامًا","حقيقيًا","نجحت"],
        ["معقول","واحدة"],["شيء","الصمت"],["فاشترك","وشاركه","مجّاني"],["النهاية","قريبًا"]],
}

PIEGES = {
 "FR": """<ul>
<li><b>Liaisons</b> : fais les liaisons obligatoires (« les‿enfants », « Il était‿une fois », « des‿images »), sans en ajouter de fausses.</li>
<li><b>Nombres</b> : lis-les exactement comme écrits (« mille sept cent quatre-vingt-neuf », pas « dix-sept cent »).</li>
<li><b>Anglicismes</b> : « prompt » et « cloud » à la française, naturellement, comme tu les dis d'habitude.</li>
<li><b>Le « e » muet</b> : parle naturellement. Ne prononce pas chaque « e » comme à la dictée, ne les avale pas tous non plus.</li>
<li><b>Questions</b> : en français parlé, la montée de la voix fait la question. Marque-la nettement.</li>
</ul>""",
 "EN": """<ul>
<li><b>Le « th »</b> : langue entre les dents pour <i>the, this, three, that, thirty, thanks</i>. Ni « ze » ni « tree ».</li>
<li><b>Accent tonique</b> : ar-ti-<b>FI</b>-cial in-<b>TEL</b>-li-gence · sta-<b>TIS</b>-tics · in-<b>STRUC</b>-tion · <b>MA</b>-gi-cal · sur-<b>PRISE</b> · com-<b>PLETE</b>-ly.</li>
<li><b>Le « h » s'entend</b> : <i>hidden, hit, helps, how, honestly</i>… sauf <i>hour</i> et <i>honestly</i> où il est muet.</li>
<li><b>Terminaisons en -ed</b> : <i>arrived, failed, tried</i> en « d » ; <i>stopped, checked, worked</i> en « t » ; <i>waited</i> en « id ».</li>
<li><b>Contractions</b> (<i>let's, we'll, it's, that's, I'm</i>) : dis-les contractées, c'est ce qui rend la voix naturelle.</li>
<li><b>Dates</b> : <i>seventeen eighty-nine</i>, <i>twenty twenty-six</i>, comme écrit.</li>
</ul>""",
 "AR": """<ul>
<li><b>Fin de phrase (الوقف)</b> : devant une pause, on ne prononce pas la voyelle finale ni le tanwin (سكون). Seul le tanwin « ـًا » se lit « a » (تمامًا → tamâmâ). Le « ة » final se lit « a ».</li>
<li><b>Emphatiques</b> : ص ض ط ظ ق bien appuyées, et distinctes de س د ت ذ ك.</li>
<li><b>Gutturales</b> : ح ≠ ه et ع ≠ ء. Ce sont elles qui font sonner l'arabe juste : prends ton temps.</li>
<li><b>Shadda (ـّ)</b> : la consonne est doublée et tenue (توقّف، مهمّة، مجّاني، المرّة).</li>
<li><b>Nombres</b> : lis exactement les voyelles écrites. ⚠️ C'est la partie à faire relire en priorité.</li>
<li><b>Registre</b> : fus'ha <b>parlée</b>, comme un bon présentateur jeunesse. Pas de ton de sermon ni de récitation.</li>
</ul>""",
}

DOCS = {
 "FR": dict(name="Français", flag="FR", text=TEXT_FR, rate=2.6, out="voix-universelle-FR.wav", voice="Voix-Universelle-FR",
   lang="fr", dir="ltr", slot=1,
   intro="Clone principal. À enregistrer en premier : c'est ta langue la plus naturelle, elle te chauffe la voix.",
   tests=["Tu penses être à l'abri ? Regarde bien.", "En mille neuf cent vingt, à Boston, tout a commencé par une promesse.",
          "Ferme les yeux, petit cœur, et respire doucement.", "Le prompt, c'est la consigne qu'on donne à l'intelligence artificielle."]),
 "EN": dict(name="Anglais", flag="EN", text=TEXT_EN, rate=2.6, out="voix-universelle-EN.wav", voice="Voix-Universelle-EN",
   lang="en", dir="ltr", slot=2,
   intro="Garde ton accent naturel : n'imite ni un Américain ni un Britannique. Vise la clarté et le rythme. Les étiquettes sont en français et en anglais.",
   tests=["Think you're safe? Watch closely.", "In nineteen twenty, in Boston, it all started with a promise.",
          "Close your eyes, sweetheart, and breathe slowly.", "The prompt is the instruction we give to the artificial intelligence."]),
 "AR": dict(name="Arabe", flag="AR", text=TEXT_AR, rate=2.1, out="voix-universelle-AR.wav", voice="Voix-Universelle-AR",
   lang="ar", dir="rtl", slot=3,
   intro="Arabe standard (fus'ha), sur un ton parlé et vivant. Nombres écrits en toutes lettres. ⚠️ Fais relire le texte par un arabophone avant la séance, surtout les chiffres et les dates.",
   tests=["هل تظنّ أنك في مأمن؟ انظر جيدًا.", "في عامِ ألفٍ وتسعمئةٍ وعشرين، في بوسطن، بدأ كلُّ شيء بوعد.",
          "أغمض عينيك يا صغيري، وتنفّس بهدوء.", "البرومبت هو التعليمةُ التي نعطيها للذكاء الاصطناعي."]),
}

PAUSE_SEC = 0.6

def fmt(s):
    s = int(round(s)); return f"{s//60} min {s%60:02d} s" if s >= 60 else f"{s} s"

def paragraphs(d, code):
    out, total = [], 0.0
    for i, line in enumerate(d['text'].split('\n')):
        m = re.match(r'\[(.*?)\]\s*(.*)', line)
        txt = m.group(2)
        words = len(txt.replace('⏸', '').split())
        pauses = txt.count('⏸')
        reg, mult, consigne = REG[i]
        sec = words / (d['rate'] * mult) + pauses * PAUSE_SEC * (1.6 if mult < 0.9 else 1)
        total += sec
        body = html.escape(txt)
        for w in APPUI[code][i]:
            ew = html.escape(w)
            if code == 'AR':
                assert ew in body, (code, i, w)
                body = body.replace(ew, f'<b class="ap">{ew}</b>', 1)
            else:
                pat = r'(?<![\w-])' + re.escape(ew) + r'(?![\w-])'
                assert re.search(pat, body), (code, i, w)
                body = re.sub(pat, f'<b class="ap">{ew}</b>', body, count=1)
        body = body.replace('⏸', '<span class="ps">‖</span>')
        speed = "normal" if 0.97 <= mult <= 1.03 else (f"+{round((mult-1)*100)} %" if mult > 1 else f"−{round((1-mult)*100)} %")
        out.append(f"""<div class="para"><div class="pmeta" dir="ltr"><span class="num">{i+1:02d}</span><span class="reg">{reg}</span>
<span class="chip">⏱ ≈ {fmt(sec)}</span><span class="chip">débit {speed}</span></div>
<div class="cons" dir="ltr">{consigne}</div><p>{body}</p></div>""")
        out_words = words
    return ''.join(out), total

CSS = """@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@500;700&family=Noto+Naskh+Arabic:wght@500;700&display=swap');
@page{size:A4;margin:14mm 15mm 16mm}
*{box-sizing:border-box}
body{font-family:Inter,Arial,sans-serif;color:#15171C;font-size:10.8pt;line-height:1.48;margin:0}
.head{background:#1B2433;color:#F3F5F8;padding:16px 18px;display:flex;gap:16px;align-items:center}
.badge{width:54px;height:54px;border-radius:50%;background:conic-gradient(#3FA7A0 0 33%,#E9A23B 0 66%,#7C6FE0 0);display:flex;align-items:center;justify-content:center;flex:none}
.badge span{width:30px;height:30px;border-radius:50%;background:#1B2433;color:#fff;font:700 11px 'JetBrains Mono';display:flex;align-items:center;justify-content:center}
h1{font-family:'Space Grotesk';font-size:20pt;margin:0;line-height:1.1}
.meta{font-family:'JetBrains Mono';font-size:8.6pt;color:#9FD8D3;letter-spacing:.4px;margin-top:4px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:12px 0}
.kpi{border:1px solid #D5DBE3;padding:8px 10px}
.kpi b{display:block;font-family:'Space Grotesk';font-size:15pt;color:#1B2433}
.kpi span{font-size:8.8pt;color:#5A6472;text-transform:uppercase;letter-spacing:.4px}
.box{border-left:5px solid #3FA7A0;background:#EEF6F5;padding:9px 13px;margin:10px 0}
h2{font-family:'Space Grotesk';font-size:13pt;margin:16px 0 6px;color:#1B2433;border-bottom:2px solid #DDE3EA;padding-bottom:3px;break-after:avoid}
li{margin:2.5px 0}.note{font-size:9.4pt;color:#555}
table{border-collapse:collapse;width:100%;font-size:9.6pt;margin:6px 0;break-inside:avoid}
th,td{border:1px solid #D5DBE3;padding:4.5px 7px;text-align:left;vertical-align:top}
th{background:#1B2433;color:#fff;font-weight:600}
td.m{font-family:'JetBrains Mono';white-space:nowrap}
tr.me td{background:#FFF4DE;font-weight:700}
.ar{font-family:'Noto Naskh Arabic',serif;font-size:12.5pt}
.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:9.4pt;margin:6px 0 10px;color:#333}
.read{break-before:page}
.para{break-inside:avoid;border-top:1px solid #E3E8EE;padding:9px 0 4px}
.pmeta{display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:9pt}
.num{font-family:'JetBrains Mono';font-weight:700;color:#fff;background:#1B2433;padding:1px 6px}
.reg{font-family:'Space Grotesk';font-weight:700;font-size:10.5pt;color:#2E8A84}
.chip{font-family:'JetBrains Mono';font-size:8.4pt;border:1px solid #CFD6DF;padding:1px 6px;color:#3A4350}
.cons{font-size:9.4pt;color:#4A5361;font-style:italic;margin:3px 0 5px}
.para p{font-size:15.5pt;line-height:1.65;margin:0}
.rtl .para p{font-family:'Noto Naskh Arabic',serif;font-size:18pt;line-height:2}
.ap{color:#B4531B;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:3px;font-weight:700}
.ps{color:#7C6FE0;font-weight:700;margin:0 .25em}
.sign{margin-top:14px;font-size:9.4pt;border:1px dashed #B9C2CE;padding:8px 12px}
"""

SEANCE_ROWS = [("Réglages Audacity, test du niveau", "5 min", None),
               ("🇫🇷 Français", "10 min", 1), ("Pause, eau", "5 min", None),
               ("🇬🇧 Anglais", "10 min", 2), ("Pause", "5 min", None),
               ("🇸🇦 Arabe (plus de reprises prévues)", "10–15 min", 3),
               ("Réécoute des 3 prises, reprises immédiates", "10 min", None)]

def page(code, d):
    paras, total = paragraphs(d, code)
    words = len(re.sub(r'\[.*?\]|⏸', '', d['text']).split())
    rtl = d['dir'] == 'rtl'
    tcls = ' class="ar" dir="rtl"' if rtl else ''
    tests = ''.join(f'<li><span{tcls}>« {html.escape(t)} »</span></li>' for t in d['tests'])
    seance = ''.join(f'<tr class="{"me" if s==d["slot"] else ""}"><td>{html.escape(a)}{" ← cette fiche" if s==d["slot"] else ""}</td><td class="m">{b}</td></tr>' for a,b,s in SEANCE_ROWS)
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Clone de voix · {d['name']}</title><style>{CSS}</style></head><body>
<div class="head"><div class="badge"><span>{d['flag']}</span></div><div><h1>Clone de voix polyvalent · {d['name']}</h1>
<div class="meta">FICHE D'ENREGISTREMENT · RÉGLAGES · TEXTE · TEMPS · INTONATION · SÉANCE {d['slot']}/3</div></div></div>

<div class="kpis">
<div class="kpi"><b>{fmt(total)}</b><span>Durée de lecture visée</span></div>
<div class="kpi"><b>{words} mots</b><span>13 paragraphes</span></div>
<div class="kpi"><b>{d['rate']:.1f} mots/s</b><span>Débit de base</span></div>
<div class="kpi"><b>10–15 min</b><span>Temps de séance, reprises comprises</span></div>
</div>
<div class="box"><b>Fichier à exporter :</b> {d['out']} &nbsp;·&nbsp; <b>Nom dans ElevenLabs :</b> {d['voice']}<br>{html.escape(d['intro'])}</div>

<h2>1 · Principe</h2>
<p>Un clone instantané reproduit <b>la moyenne</b> de ce que tu enregistres. Pour qu'il serve partout (chaînes, applis, enfants, shorts, narration), lis <b>au centre</b> : ta voix naturelle et vivante, avec des variations modérées. Pas de cri, pas de chuchotement, pas de voix de personnage. La variété viendra ensuite des <b>réglages de génération</b> (partie 7).</p>

<h2>2 · Plan de la séance (les 3 langues le même jour)</h2>
<table><tr><th>Étape</th><th>Durée</th></tr>{seance}</table>
<p class="note">Même pièce, même micro, même distance, même gain pour les 3 langues. <b>Une piste Audacity par langue</b> (Fichier → Nouveau). Garde la même énergie de base partout : si tu es plus timide en anglais ou plus solennel en arabe, les trois clones ne se ressembleront pas.</p>

<h2>3 · Réglages Audacity</h2>
<table>
<tr><th>Réglage</th><th>Valeur</th><th>Où</th></tr>
<tr><td>Micro</td><td class="m">USB, canal 1 (Mono)</td><td>Barre « Périphérique »</td></tr>
<tr><td>Fréquence du projet</td><td class="m">44 100 Hz</td><td>En bas à gauche, ou Édition → Préférences → Qualité</td></tr>
<tr><td>Niveau d'entrée</td><td class="m">pics −12 à −6 dB</td><td>Vumètre d'enregistrement. On règle le gain du micro, jamais la voix.</td></tr>
<tr><td>Distance</td><td class="m">15–20 cm, de biais</td><td>Contre les « p » et « b » qui claquent</td></tr>
<tr><td>Silence de départ</td><td class="m">3 s</td><td>Laisse 3 s sans parler au début de chaque piste (référence du bruit de fond)</td></tr>
</table>
<p class="note">Pièce : calme, rideaux tirés, porte fermée, téléphone en silencieux, ni ventilateur ni frigo. Un dressing ou une pièce avec des tissus sonne mieux qu'une pièce vide. Avant : de l'eau à température ambiante, ni lait ni café. Lis le texte une fois à voix haute, sans enregistrer.</p>

<h2>4 · Comment lire</h2>
<ul>
<li><b>Chaque paragraphe</b> a son registre, sa durée visée, son débit et sa consigne d'intonation (page suivante).</li>
<li><span class="ps">‖</span> = pause courte d'une demi-seconde. Dans les registres lents (grave, précis, doux), elle s'allonge à près d'une seconde.</li>
<li><b class="ap">Mot souligné</b> = mot à appuyer : un peu plus fort et un peu plus long, sans le crier.</li>
<li>Les <b>durées</b> sont des repères, pas un chrono. Mieux vaut 20 % plus lent et naturel que dans le temps et récité.</li>
<li><b>Erreur ?</b> Ne t'arrête pas : 2 s de silence, puis relis tout le paragraphe. Tu couperas ensuite.</li>
</ul>
<h2>5 · Pièges de prononciation · {d['name']}</h2>
{PIEGES[code]}

<h2>6 · Après l'enregistrement</h2>
<ol>
<li>Coupe les erreurs, toux, bruits de bouche et blancs de plus de 2 s (sélection → <b>Suppr</b>). Garde les respirations naturelles légères.</li>
<li><b>Effets</b> : seulement <b>Effet → Volume et compression → Normaliser à −1 dB</b>. Ni écho, ni égaliseur, ni réduction de bruit agressive : le clone copierait le défaut.</li>
<li>Vérifie la durée : environ <b>{fmt(total*0.95)} à {fmt(total*1.25)}</b> de parole nette.</li>
<li><b>Export</b> : Fichier → Exporter l'audio → <b>WAV</b> (ou MP3 192 kbit/s) → <b>{d['out']}</b>.</li>
<li><b>ElevenLabs</b> : Voices → Add a new voice → <b>Instant Voice Clone</b> → dépose le fichier → nom <b>{d['voice']}</b> → langue {d['name'].lower()} → coche la confirmation de droits.</li>
</ol>
<p class="note">⚠️ Repères à vérifier dans la documentation ElevenLabs du moment : 1 à 3 min suffisent généralement pour un clone instantané. Un clone professionnel demande bien plus d'audio (souvent 30 min et plus) et une offre supérieure ; ses meilleures sources seront tes vraies narrations d'épisodes.</p>

<h2>7 · Réglages de génération par usage (points de départ)</h2>
<table>
<tr><th>Usage</th><th>Stability</th><th>Similarity</th><th>Style</th><th>Speed</th></tr>
<tr><td>Narration longue, documentaire (validé sur F&amp;R)</td><td class="m">0,50</td><td class="m">0,80</td><td class="m">0,15</td><td class="m">1,00</td></tr>
<tr><td>Shorts énergiques, accroches</td><td class="m">0,35–0,40</td><td class="m">0,80</td><td class="m">0,30–0,40</td><td class="m">1,05–1,10</td></tr>
<tr><td>Pédagogie, information, application</td><td class="m">0,55–0,60</td><td class="m">0,80</td><td class="m">0,10</td><td class="m">1,00</td></tr>
<tr><td>Enfants, calme, douaas (Sakina)</td><td class="m">0,65–0,70</td><td class="m">0,80</td><td class="m">0,05–0,10</td><td class="m">0,90–0,95</td></tr>
</table>
<p class="note">Modèle <b>eleven_multilingual_v2</b>, speaker boost activé. ❓ Ces valeurs sont des hypothèses de départ, à caler à l'écoute : ce ne sont pas des règles officielles.</p>

<h2>8 · Test de validation (5 min)</h2>
<ol>{tests}</ol>
<p>Génère ces 4 phrases avec les 4 réglages, puis note chaque rendu de 1 à 5 : <b>ressemblance</b>, <b>naturel</b>, <b>prononciation</b>. Si un usage reste sous 3/5 malgré les réglages, crée un <b>clone spécialisé</b> pour cet usage plutôt que de forcer celui-ci.</p>

<div class="read {'rtl' if rtl else ''}" dir="{d['dir']}" lang="{d['lang']}">
<h2 dir="ltr" style="text-align:left">9 · Texte à lire · {d['name']} · ≈ {fmt(total)}</h2>
<div class="legend" dir="ltr"><span><span class="ps">‖</span> pause</span><span><b class="ap">mot</b> à appuyer</span><span>⏱ durée visée du paragraphe</span><span>débit : par rapport à ton débit de base</span></div>
{paras}
<div class="sign" dir="ltr">✔ Fin de la lecture. Garde 3 s de silence avant d'arrêter l'enregistrement.</div>
</div>
</body></html>""", total

for code, d in DOCS.items():
    h, total = page(code, d)
    f = f"Clone-Voix-Polyvalent_{code}"
    open(f + '.html', 'w').write(h)
    open(f + '.txt', 'w').write(re.sub(r'\[.*?\]\s*', '', d['text']).replace('⏸', '…') + '\n')
    print(code, fmt(total))
