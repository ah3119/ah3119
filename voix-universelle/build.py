# Fiche d'enregistrement : clone de voix polyvalent (toutes chaînes, toutes applis).
# Usage : python3 build.py  puis  node pdf.cjs
import html, re

TEXT_FR = """[naturel · présentation] Bonjour, et bienvenue. ⏸ Je m'appelle Alaa, et ici, on prend le temps de comprendre les choses. Simplement. Sans blabla. ⏸ Installe-toi, on commence.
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
<li><b>Export</b> : Fichier → Exporter l'audio → <b>WAV</b> (ou MP3 192 kbit/s). Nom : <b>{OUT}</b>.</li>
<li><b>ElevenLabs</b> : Voices → Add a new voice → <b>Instant Voice Clone</b> → dépose le fichier → nom : <b>{VOICE}</b> → coche la confirmation de droits.</li>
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
<li>Génère ces 4 phrases avec les 4 réglages ci-dessus :{TESTS}</li>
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

TEXT_EN = """[naturel · natural · intro] Hi, and welcome. ⏸ My name is Alaa, and here, we take the time to really understand things. Simply. No fluff. ⏸ Get comfortable, let's begin.
[conteur · storyteller] Once upon a time, there was a small village, hidden between two mountains. ⏸ Every morning, an old man opened his shop, waved at the children… and waited. Nobody really knew for what. ⏸ Until the day a letter arrived.
[pédagogue · teacher] So, how does it work? ⏸ An artificial intelligence is a program that learns from examples. We show it millions of texts, images or sounds, and it spots patterns. ⏸ The prompt is simply the instruction we give it. Nothing magical: statistics, a lot of computing, and a bit of cloud.
[énergique · hook] Stop! ⏸ Think you're safe? Watch closely. Thirty seconds. One question. And the answer will surprise you!
[précis · numbers and dates] A few landmarks. ⏸ July fourteenth, seventeen eighty-nine. ⏸ Twenty twenty-six. ⏸ Three point five percent. ⏸ One thousand two hundred and fifty euros. ⏸ Ten thirty, seventy miles per hour, and twenty-four seven.
[doux · calm] Now, let's breathe slowly. ⏸ Close your eyes. The moon is full, the sky is quiet, and everyone is resting. ⏸ Good night, sweetheart. Tomorrow is a new day.
[sérieux · serious] One important point. ⏸ The information presented here has been checked against public sources. If a mistake slipped through, we'll fix it, and we'll say so clearly.
[curieux · curious] And you, what do you think? ⏸ Would you have done the same? Or would you have stopped before the end? ⏸ Honestly… I'm still asking myself that question.
[familier · casual] Okay. ⏸ I'll be honest with you: the first time, I completely failed. Like, really failed! ⏸ Anyway. We tried again, and this time, it worked.
[surpris · surprised] Wait… ⏸ that's impossible. All of that, in a single night? ⏸ Unbelievable.
[grave · tense] And then, without warning, everything stopped. ⏸ No light. No sound. ⏸ Just silence.
[convaincant · call to action] If this video taught you something, subscribe and hit the bell. ⏸ Share it with someone who needs it. It helps me a lot, and it's free.
[chaleureux · warm] Thanks for staying until the end. ⏸ Take care, and see you very soon."""

TEXT_AR = """[طبيعي · présentation] مرحبًا، وأهلًا بكم. ⏸ اسمي علاء، وهنا نأخذ وقتَنا لنفهمَ الأشياء. ببساطة. ومن دون كلامٍ زائد. ⏸ تفضّلوا، لنبدأ.
[حكاية · conteur] كان يا ما كان، قريةٌ صغيرة بين جبلين. ⏸ في كلِّ صباح، كان شيخٌ عجوز يفتح دكّانَه، ويُحيّي الأطفال… وينتظر. لم يكن أحدٌ يعرف ماذا ينتظر بالضبط. ⏸ حتى جاء اليومُ الذي وصلت فيه رسالة.
[شرح · pédagogue] إذن، كيف يعمل ذلك؟ ⏸ الذكاءُ الاصطناعي برنامجٌ يتعلّم من الأمثلة. نعرض عليه ملايينَ النصوص والصور والأصوات، فيكتشف فيها أنماطًا متكرّرة. ⏸ والبرومبت هو ببساطة التعليمةُ التي نعطيه إيّاها. لا سحرَ في الأمر: إحصاءات، وحساباتٌ كثيرة، وقليلٌ من الحوسبة السحابية.
[حماس · accroche] توقّف! ⏸ هل تظنّ أنك في مأمن؟ انظر جيدًا إلى ما سيأتي. ثلاثون ثانية. سؤالٌ واحد. والجوابُ سيفاجئك!
[دقّة · chiffres et dates] بعضُ المعالم. ⏸ الرابعَ عشرَ من يوليو، عامَ ألفٍ وسبعمئةٍ وتسعةٍ وثمانين. ⏸ عامُ ألفين وستةٍ وعشرين. ⏸ ثلاثةٌ فاصلةُ خمسةٍ في المئة. ⏸ ألفٌ ومئتان وخمسون يورو. ⏸ العاشرةُ والنصف، مئةٌ وعشرةُ كيلومتراتٍ في الساعة، وعلى مدارِ أربعٍ وعشرين ساعة.
[هدوء · calme] والآن، نتنفّس بهدوء. ⏸ أغمض عينيك. القمرُ مكتمل، والسماءُ هادئة، والجميعُ يرتاح. ⏸ تُصبح على خير يا صغيري. غدًا يومٌ جديد.
[جدّية · information] نقطةٌ مهمّة. ⏸ المعلوماتُ المعروضة هنا تمّ التحقّقُ منها من مصادرَ عامّة. وإن وقع خطأ، فسنصحّحه، وسنقول ذلك بوضوح.
[فضول · question] وأنت، ما رأيك؟ ⏸ هل كنتَ ستفعل الشيءَ نفسه؟ أم كنتَ ستتوقّف قبل النهاية؟ ⏸ بصراحة… ما زلتُ أطرح على نفسي هذا السؤال.
[عفوية · familier] حسنًا. ⏸ سأكون صريحًا معك: في المرّة الأولى، فشلتُ تمامًا. فشلًا حقيقيًا! ⏸ المهمّ. أعدنا المحاولة، وهذه المرّة نجحت.
[دهشة · surprise] انتظر… ⏸ هذا غيرُ معقول. كلُّ هذا في ليلةٍ واحدة؟ ⏸ لا يُصدَّق.
[توتّر · grave] ثم، ومن دون سابقِ إنذار، توقّف كلُّ شيء. ⏸ لا ضوء. لا صوت. ⏸ فقط الصمت.
[إقناع · appel à l'action] إن تعلّمتَ شيئًا من هذا الفيديو، فاشترك في القناة وفعّل الجرس. ⏸ وشاركه مع شخصٍ يحتاج إليه. هذا يساعدني كثيرًا، وهو مجّاني.
[دفء · conclusion] شكرًا لأنك بقيتَ معنا حتى النهاية. ⏸ اعتنِ بنفسك، وإلى اللقاء قريبًا."""

DOCS = {
 "FR": dict(file="Clone-Voix-Polyvalent_FR", title="Clone de voix polyvalent · Français", out="voix-universelle-FR.wav", voice="Voix-Universelle-FR",
   lang="fr", dir="ltr", text=TEXT_FR,
   intro="Clone principal, en français. Il couvre 13 registres, les chiffres, les dates, les anglicismes courants et tous les sons du français.",
   tests=["Tu penses être à l'abri ? Regarde bien.", "En mille neuf cent vingt, à Boston, tout a commencé par une promesse.",
          "Ferme les yeux, petit cœur, et respire doucement.", "Le prompt, c'est la consigne qu'on donne à l'intelligence artificielle."]),
 "EN": dict(file="Clone-Voix-Polyvalent_EN", title="Clone de voix polyvalent · Anglais", out="voix-universelle-EN.wav", voice="Voix-Universelle-EN",
   lang="en", dir="ltr", text=TEXT_EN,
   intro="Texte à lire en anglais. Garde ton accent naturel : n'imite pas un Américain ou un Britannique, cherche la clarté et le rythme. Les étiquettes entre crochets sont en français et en anglais.",
   tests=["Think you're safe? Watch closely.", "In nineteen twenty, in Boston, it all started with a promise.",
          "Close your eyes, sweetheart, and breathe slowly.", "The prompt is the instruction we give to the artificial intelligence."]),
 "AR": dict(file="Clone-Voix-Polyvalent_AR", title="Clone de voix polyvalent · Arabe", out="voix-universelle-AR.wav", voice="Voix-Universelle-AR",
   lang="ar", dir="rtl", text=TEXT_AR,
   intro="Texte à lire en arabe standard (fus'ha), sur un ton parlé et vivant, pas solennel. Les nombres sont écrits en toutes lettres pour fixer leur prononciation. ⚠️ Fais relire le texte par un arabophone avant d'enregistrer, surtout la partie chiffres et dates.",
   tests=["هل تظنّ أنك في مأمن؟ انظر جيدًا.", "في عامِ ألفٍ وتسعمئةٍ وعشرين، في بوسطن، بدأ كلُّ شيء بوعد.",
          "أغمض عينيك يا صغيري، وتنفّس بهدوء.", "البرومبت هو التعليمةُ التي نعطيها للذكاء الاصطناعي."]),
}

CSS += """.rtl p{font-family:'Noto Naskh Arabic',serif;font-size:18.5pt;line-height:2.05}
.rtl .tag{font-family:'Noto Naskh Arabic','JetBrains Mono',serif;font-size:11pt}
.ar{font-family:'Noto Naskh Arabic',serif;font-size:13pt}
.choice{border:1px solid #D5DBE3;padding:8px 12px;margin:10px 0;font-size:10.5pt}
"""
CSS = CSS.replace("family=JetBrains+Mono:wght@700&", "family=JetBrains+Mono:wght@700&family=Noto+Naskh+Arabic:wght@500;700&")

CHOICE = """<div class="choice"><b>Un clone par langue ?</b> Oui, c'est recommandé. Le modèle multilingue peut faire parler ton clone français en anglais ou en arabe, mais il garde alors l'accent et la musique du français. Trois clones (FR, EN, AR), un par langue, donnent un rendu plus naturel. ❓ À confirmer par le test de la partie 6 : si le clone français parle bien anglais ou arabe, tu économises un enregistrement.</div>"""

for k, d in DOCS.items():
    paras = []
    for line in d['text'].split('\n'):
        m = re.match(r'\[(.*?)\]\s*(.*)', line)
        paras.append(f'<p><span class="tag">[{html.escape(m.group(1))}]</span>{html.escape(m.group(2))}</p>')
    clean = re.sub(r'\[.*?\]\s*', '', d['text']).replace('⏸', '…')
    words = len(re.sub(r'\[.*?\]|⏸', '', d['text']).split())
    cls = ' class="ar" dir="rtl"' if d['dir'] == 'rtl' else ''
    tests = ''.join(f'<br><span{cls}>« {html.escape(t)} »</span>' for t in d['tests'])
    cons = CONSIGNES.replace('{OUT}', d['out']).replace('{VOICE}', d['voice']).replace('{TESTS}', tests)
    page = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{d['title']}</title><style>{CSS}</style></head><body>
<div class="head"><div class="badge"><span></span></div><div><h1>{d['title']}</h1>
<div class="meta">TOUTES CHAÎNES · APPLIS · ENFANTS · SHORTS · NARRATION · ~{words} MOTS · ≈ 2 MIN 30 À 3 MIN</div></div></div>
<div class="box"><b>Fichier à exporter :</b> {d['out']}<br><b>Nom dans ElevenLabs :</b> {d['voice']}<br>
Un enregistrement de référence pour Sakina Kids, Fortunes &amp; Ruines, IA vs Humains et tes futures applis. {html.escape(d['intro'])}</div>
{CHOICE}
{cons}
<div class="read {'rtl' if d['dir']=='rtl' else ''}" dir="{d['dir']}" lang="{d['lang']}"><h2 dir="ltr" style="text-align:left">7 · Texte à lire</h2>{''.join(paras)}</div>
</body></html>"""
    open(d['file'] + '.html', 'w').write(page)
    open(d['file'] + '.txt', 'w').write(clean + '\n')
    print(k, words, 'mots')
