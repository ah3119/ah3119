# Fortunes & Ruines · Comparatif des prompts Flow ChatGPT × Claude · Dossier 001
Rempli par Claude le 17/12/2026, **à la lecture, sans avoir vu de clip**. Les notes de fiabilité restent des estimations tant que les tests ne sont pas faits.

## 1 · La différence de fond
- **ChatGPT** demande à Veo du **motion design 2D** : documents ivoire sur grille noire, schémas avec flèches, cadre rouge vide pour le tampon, carton de fin.
- **Claude** demande à Veo des **plans réalistes** : presse en gros plan, foule de la rue Quincampoix, mains qui signent, guichet, affiche de l'édit, billets qui brûlent.

**L'argument décisif, absent de la grille :** les documents, schémas, tampons et cartons, le moteur Remotion du projet les produit déjà, gratuitement, au pixel près et sans texte faux (voir le Short final `ep01-short-fusion`). Faire générer ces éléments par Veo, c'est payer pour un résultat moins net, avec trois risques connus :
- Veo respecte mal les couleurs HEX précises ⚠️ ;
- il peine à laisser des « zones vierges » ;
- il glisse souvent du pseudo-texte sur les documents ⚠️.

Ce sont des constats d'usage courants, pas des mesures faites sur nos plans. **Veo n'apporte de valeur que pour ce que le code ne sait pas faire** : la matière réelle, la lumière, la foule, le mouvement.

## 2 · Barème sur 100 (à la lecture)

| Critère | Poids | ChatGPT /5 | Claude /5 | Différence observée |
|---|---:|---:|---:|---|
| Rigueur historique et clarté de la mécanique | 25 | 4 | 4 | ChatGPT : abstrait, peu de risque d'anachronisme, mécanique par schémas. Claude : concret, risque d'anachronisme sur la foule et les décors. Dans les deux cas, la mécanique exacte est portée par les incrustations du montage |
| Lisibilité sur téléphone et espace pour les incrustations | 20 | 5 | 3 | ChatGPT réserve le quart inférieur et le bord droit (sous-titres, boutons TikTok). Claude ne réservait que le haut et le bas |
| Cohérence graphique entre les plans | 20 | 4 | 4 | Même bloc de style chez les deux. L'image de référence F01 proposée par ChatGPT est un plus |
| Force de l'accroche (2 premières secondes) | 15 | 2 | 4 | ChatGPT : un titre d'action qui glisse sur une grille, statique. Claude : la presse qui frappe en gros plan |
| Facilité de montage sur la voix FR | 10 | 5 | 3 | ChatGPT : 6 s, une action, puis un plan fixe à la fin. Claude : 8 s, sans consigne de fin |
| Fiabilité de génération (estimée) | 10 | 2 | 3 | ChatGPT : schémas, zones vierges, HEX et documents sans texte, tout ce que Veo réussit mal. Claude : foules et mains, risque d'anatomie ratée, mais c'est le registre naturel de Veo |
| **Total pondéré** | **100** | **76** | **72** | |

**Lecture :** sur le papier, ChatGPT l'emporte de peu, grâce à ses consignes techniques. Mais une partie de sa valeur (documents, schémas, tampon, carton) **double ce que Remotion fait déjà mieux**. La meilleure version est une fusion : les **scènes de Claude** et les **contraintes techniques de ChatGPT**. C'est le fichier `PROMPTS_FLOW_N001_FINAL.md`.

## 3 · Décision par plan

| Plan | Fonction | Choix | Motif |
|---|---|---|---|
| F01 | Titre d'action et premier prix | **Claude + technique ChatGPT** | La presse qui frappe accroche mieux. Le titre d'action et « 500 » sont posés par Remotion |
| F02 | Prix proche de 10 000 livres | **Claude + technique** | La foule apporte ce que Remotion fait mal. « 10 000 » vient du montage |
| F03 | Condamnation | **Claude + technique** | Silhouette de dos dans une ruelle de Londres. La sentence « RECONSTITUTION » est un document Remotion posé par-dessus |
| F04 | Nomination aux finances | **Claude + technique** | Les mains qui signent et le sceau de cire. La nomination vient du montage |
| F05 | Dette échangée contre des actions | **Claude + technique** | Les mains au comptoir. Le schéma « titres de dette → actions » est l'incrustation `Transaction` de Remotion, plus fiable qu'un schéma généré |
| F06 | Actions rachetées avec des billets | **Claude + technique** | Le guichet de la Banque royale. Le schéma « actions → billets » vient du montage |
| F07 | Davantage de billets circulent | **Claude + technique** | La presse qui s'emballe. Les « no counts, no gold » de ChatGPT sont repris dans l'esprit |
| F08 | Édit du 21 mai et tampon | **Claude + technique** | L'affiche et la foule. **Le tampon KRACH reste celui du montage**, au bon instant et sans risque. Le cadre rouge vide de ChatGPT est abandonné |
| F09 | Retrait de l'édit | **Claude + technique** | Les billets qui brûlent. Le document du 27 mai vient du montage |
| F10 | Conclusion et carton | **Claude + technique**, assombri | La salle vide sert de fond au carton de fin, qui est fabriqué par Remotion |

## 4 · Repris de ChatGPT dans la version finale
- **6 s par clip, une seule action, puis un plan fixe d'une seconde à la fin.**
- **Quart inférieur et bord droit libres** : sous-titres et boutons de l'application.
- **Plan silencieux, sans musique et sans morphing.**
- **F01 validé, puis utilisé comme image de référence** pour F02 à F10.
- **Mode Agent de Flow**, si tu veux enchaîner les plans.
- Veo 3.1 Lite, ou Omni Flash 1.2 si Lite n'est pas disponible.

## 5 · Test conseillé avant de tout générer
Le protocole de ChatGPT est bon, on le garde : **F01, F06 et F08** dans chacune des deux versions, soit 6 clips, environ 60 crédits Flow en Lite ⚠️ (10 crédits par clip, selon les guides). Ensuite, regarde les 6 clips sur ton téléphone. Si la version 2D de ChatGPT te plaît plus à l'image, on change d'avis : la décision doit se prendre sur pièce, pas seulement sur le papier.
