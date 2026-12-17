# Génère la page « Copier » et le PDF à partir d'un fichier de prompts Flow.
# Usage : python3 build_page.py PROMPTS.md sortie.html sortie-pdf.html "Titre" "Sous-titre"
import re, json, html, sys
src, out_html, out_pdf, title, lead = sys.argv[1:6]
md = open(src).read()
blocks = re.findall(r"### (F\d\d) · ([^\n]+)\n\*([^\n]+)\*[^\n]*\n```\n(.*?)\n```", md, re.S)
data = []
for fid, head, fr, p in blocks:
    t, _, line = head.partition(' · ')
    data.append({"id": fid, "time": t, "line": line.strip(), "fr": fr, "prompt": p.strip()})
J = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
CSS = open(__file__.replace('build_page.py', 'page.css')).read()
HEAD = ('<title>' + html.escape(title) + '</title>\n'
  '<meta name="claude:search" content="Page de prompts vidéo pour Google Flow, blocs numérotés avec un bouton Copier par prompt, pour un Short historique de la chaîne Fortunes et Ruines. Fond noir, accents jaunes et rouges, style dossier d\'enquête.">\n'
  '<meta name="claude:viewport-fit-sides" content="cover">\n'
  '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter+Tight:wght@400;700&family=JetBrains+Mono:wght@400;700&display=swap">')
BODY = ('<header class="band"><span class="badge" aria-hidden="true">F<i>&amp;</i>R</span><h1>' + html.escape(title) + '</h1>'
  '<p class="lead">' + html.escape(lead) + '</p>'
  '<ul class="settings"><li>Veo 3.1 Lite</li><li>8 secondes</li><li>Portrait 9:16</li><li>1 résultat</li></ul>'
  '<ol class="steps"><li><b>Génère F01 seul</b>, vérifie-le sur ton téléphone (pas de texte, pas de tache d\'encre), puis prends-en une <b>image fixe</b>.</li>'
  '<li>Joins cette image de F01 comme <b>référence</b> à chaque plan suivant. Commence par <b>F06 et F08</b>, puis le reste.</li>'
  '<li>Régénère tout plan avec du texte lisible, un visage net ou un anachronisme.</li>'
  '<li>Télécharge les clips entiers en MP4, renommés <b>F01.mp4</b> à <b>F09.mp4</b>, et envoie-les à Claude. F10 est fait au montage : ne pas le générer.</li></ol></header>'
  '<main class="band" id="list"></main>'
  '<footer class="band">Textes, chiffres, documents « RECONSTITUTION », tampon KRACH, sources et sous-titres sont ajoutés au montage : Flow ne génère que l\'image. À la publication, déclare le contenu IA.</footer>')
SCRIPT = """{
const shots=__DATA__;
const esc=s=>s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const list=document.getElementById('list');
list.innerHTML=shots.map((s,i)=>`<section class="shot" id="${esc(s.id.toLowerCase())}"><div class="top"><span class="id">${esc(s.id)}</span><span class="time">${esc(s.time)}</span><span class="line">${esc(s.line)}</span></div><p class="fr">${esc(s.fr)}</p><pre id="p${i}">${esc(s.prompt)}</pre><div class="bar"><button type="button" id="b${i}" data-i="${i}">Copier ${esc(s.id)}</button><span class="msg" id="m${i}" aria-live="polite"></span></div></section>`).join('');
list.addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b)return;
  const i=+b.dataset.i,pre=document.getElementById('p'+i),m=document.getElementById('m'+i);
  const done=t=>{m.textContent=t;b.classList.add('ok');setTimeout(()=>b.classList.remove('ok'),1500)};
  const select=()=>{const r=document.createRange();r.selectNodeContents(pre);const s=getSelection();s.removeAllRanges();s.addRange(r)};
  try{navigator.clipboard.writeText(shots[i].prompt).then(()=>done('Copié ✓'),()=>{select();done('Texte sélectionné : fais Copier')})}
  catch(_){select();done('Texte sélectionné : fais Copier')}
});
}""".replace('__DATA__', J)
open(out_html, 'w').write(HEAD + '<style>' + CSS + '</style>' + BODY + '<script>' + SCRIPT + '</script>')
rows = ''.join(f'<section class="shot"><div class="top"><span class="id">{d["id"]}</span><span class="time">{html.escape(d["time"])}</span><span class="line">{html.escape(d["line"])}</span></div><p class="fr">{html.escape(d["fr"])}</p><pre>{html.escape(d["prompt"])}</pre></section>' for d in data)
pdf = ("<!doctype html><html lang='fr'><head><meta charset='utf-8'>" + HEAD.replace('<meta name="claude:viewport-fit-sides" content="cover">', '')
  + '<style>' + CSS + '@page{size:A4;margin:12mm}body{-webkit-print-color-adjust:exact;print-color-adjust:exact}.band{max-width:none}.shot{break-inside:avoid}ol.steps{color:#0B0B0C}</style></head><body>'
  + BODY.replace('<main class="band" id="list"></main>', '<main class="band">' + rows + '</main>') + '</body></html>')
open(out_pdf, 'w').write(pdf)
print(len(data), 'plans')
