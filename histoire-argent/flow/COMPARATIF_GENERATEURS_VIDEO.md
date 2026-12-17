# Fortunes & Ruines · Où générer les plans vidéo au meilleur prix
Réponse de Claude · 17/12/2026 · pour comparaison avec la réponse de ChatGPT

**Question** : à part Google Flow, où générer les 10 plans du Short N°001 (environ 8 s chacun, vertical 9:16, style documentaire historique, sans visage ni texte), pour le même résultat et beaucoup moins cher ?

**Méthode** :
- Les prix ElevenLabs ont été **mesurés sur le compte d'Alaa**, avec une estimation à blanc : aucune génération, aucun crédit dépensé, même prompt pour chaque modèle.
- Les prix Flow et des autres services viennent de l'aide Google (partiellement lue) et de **guides tiers** qui se contredisent souvent ⚠️.
- Les tarifs de la vidéo IA changent tous les mois : à revérifier avant de payer.

---

## 1 · Tableau comparatif

| Option | Prix d'un plan | 10 plans | Fiabilité du prix | Remarques |
|---|---|---|---|---|
| **Flow, Veo 3.1 Lite, Google AI Plus** (≈ 4,99 $/mois, 200 crédits) | ≈ 0,25 $ (10 crédits) | ≈ 2,50 $, avec **2 variantes par plan** possibles dans le forfait | ⚠️ Guides tiers, et crédits par modèle selon l'aide Google | Vérifier que l'offre Plus donne accès à Flow et à Lite en France |
| **Flow, Veo 3.1 Lite, Google AI Pro** (≈ 19,99 $/mois, 1 000 crédits) | ≈ 0,20 $ | ≈ 2 $ | ⚠️ Guides tiers | Environ 100 plans par mois, de quoi couvrir aussi la vidéo longue |
| **ElevenLabs, Kling 2.5 Turbo** (généré par Claude) | 0,39 $, soit **≈ 0,19 $ avec la remise MCP de 50 %** | ≈ 2 $ (≈ 10 600 crédits) | ✅ Mesuré sur le compte | Remise limitée à **10 vidéos**. Crédits pris sur le même solde que la voix |
| **ElevenLabs, Veo 3.1 Lite** (généré par Claude) | 0,44 $, soit ≈ 0,22 $ avec la remise | ≈ 2,20 $ | ✅ Mesuré | Même modèle que dans Flow |
| ElevenLabs, Wan 2.6 | 0,55 $ | 5,50 $ | ✅ Mesuré | Pas de gain évident |
| ElevenLabs, MiniMax H3 | 0,72 $ | 7,20 $ | ✅ Mesuré | Pas de gain évident |
| ElevenLabs, Seedance 2 Mini | 0,83 $ | 8,30 $ | ✅ Mesuré | Plus cher qu'attendu via ElevenLabs |
| ElevenLabs, Seedance 2.5 Flash | 1,67 $ | 16,70 $ | ✅ Mesuré | Trop cher pour des plans d'ambiance |
| CapCut, Seedance 2.0 Mini | ≈ 0,007 $/s | presque gratuit | ⚠️ Guide tiers | **480p seulement** : trop flou pour un Short en 1080p |
| Applis Kling ou Hailuo, crédits gratuits du jour | 0 $ | 0 $, mais lent | ⚠️ | Filigrane fréquent sur les offres gratuites, inutilisable tel quel |
| API Gemini, Veo 3.1 Lite (720p) | ≈ 0,05 $/s, soit ≈ 0,40 $ pour 8 s | ≈ 4 $ | ⚠️ Guide tiers (août 2026) | Demande une clé API et du code |
| Veo 3.1 standard (API ou Flow « Qualité ») | ≈ 0,40 $/s, soit ≈ 3,20 $ pour 8 s | ≈ 32 $ | ⚠️ Guides tiers | Inutilement cher pour ce besoin |

## 2 · Constats
1. **Le piège n'est pas Flow, c'est le modèle choisi dans Flow.** En mode « Qualité » (Veo standard), un plan coûte environ dix fois plus cher qu'en **Veo 3.1 Lite**.
2. **Lite et Kling Turbo suffisent pour nos plans** : ambiance, objets, foules de dos, sans dialogue ni visage. Le haut de gamme n'apporte presque rien ici.
3. **La 480p ne convient pas** : en Short 1080×1920, l'image sera visiblement floue.
4. **Gratuit ne veut pas dire utilisable** : les filigranes et les limites de résolution des offres gratuites obligent à refaire les plans.

## 3 · Recommandation
- **Pour le Short N°001 :** Claude génère les 10 plans via ElevenLabs, avec **Kling 2.5 Turbo**, pour **≈ 2 $** grâce à la remise de 50 % limitée à 10 vidéos. Aucun abonnement à prendre, et le montage s'enchaîne directement (recadrage, chiffres, tampon, voix). On teste d'abord un seul plan (f02) avant de lancer les autres. Point de vigilance : environ 10 600 crédits pris sur le solde de la voix.
- **Pour la suite de la chaîne**, avec un épisode long et 3 Shorts par semaine : **Google Flow avec l'offre AI Pro (≈ 19,99 $/mois) et Veo 3.1 Lite**. C'est le moins cher par plan en volume, et les crédits ElevenLabs restent pour la voix.
- **Les prompts** de `PROMPTS_FLOW_N001.md` fonctionnent tels quels avec Kling, Veo Lite et Flow.

## 4 · Grille pour comparer avec la réponse de ChatGPT

| Critère | Claude | ChatGPT |
|---|---|---|
| Option la moins chère proposée pour 10 plans | Kling 2.5 Turbo via ElevenLabs (≈ 2 $), ou Flow Lite sur l'offre Plus (≈ 2,50 $) | |
| Prix mesurés ou seulement cités ? | ElevenLabs mesuré, le reste cité avec ⚠️ | |
| Résolution vérifiée (≥ 720p, idéalement 1080p) ? | Oui, la 480p est exclue | |
| Filigrane des offres gratuites signalé ? | Oui | |
| Coût en volume (vidéo longue, un épisode par semaine) traité ? | Oui, Flow Pro | |
| Compatibilité avec nos prompts et notre montage | Oui | |
| Sources citées | Oui (voir ci-dessous) | |

## Sources
- Google Flow, gestion des crédits : https://support.google.com/flow/answer/16526234
- Google One, offres IA : https://support.google.com/googleone/answer/16287445
- Toolstandard, *Cheapest AI Video Generator* (oct. 2026) : https://toolstandard.com/pricing/cheapest-ai-video-generator/
- WaveSpeed, *Google Flow Pricing 2026* : https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/
- WaveSpeed, *Google Veo 3 Pricing 2026* : https://wavespeed.ai/blog/cost-and-billing/google-veo-3-pricing/
- MindStudio, *Google Flow pricing, credits, tiers* : https://www.mindstudio.ai/blog/google-flow-pricing-credits-tiers-explained
- invideo, *AI Video Model Pricing (Aug 2026)* : https://invideo.io/blog/ai-video-model-pricing/
- OpenRouter, *AI Video Generation API Pricing per Second* : https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/
- Atlas Cloud, *Cheapest AI Video Generation APIs in 2026* : https://www.atlascloud.ai/blog/tips/cheapest-ai-video-generation-api-2026
- Estimations ElevenLabs : mesurées sur le compte d'Alaa le 17/12/2026 (prix plein affiché, remise MCP de 50 % appliquée au moment du débit sur 10 vidéos).
