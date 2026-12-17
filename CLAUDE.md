# CLAUDE.md — règles communes à toutes les chaînes d'Alaa

## Voix ElevenLabs : quelle voix pour quelle chaîne (décidé le 17/12/2026)

| Chaîne | Voix | ID |
|---|---|---|
| **Sakina Kids** | Voix Sakina habituelle : `Sakina-Kids-FR-IVC` | `LRnruiHfyadbJQKy1AZn` |
| **Sakina Adultes** et **toutes les autres chaînes** (Fortunes & Ruines, IA vs Humains, futures chaînes et applis) | Clones polyvalents `Voix-Universelle-*`, selon la langue | voir ci-dessous |

Clones polyvalents (détails et réglages : `voix-universelle/voices.json`) :

| Langue | Voix | ID |
|---|---|---|
| Français | `Voix-Universelle-FR` | `Sen7XkDKf8BX2XR9qE3g` |
| Anglais | `Voix-Universelle-EN` | `VVycDOdNFhEYmU68JiZo` |
| Arabe | `Voix-Universelle-AR` | `R779X7gz8kuun1gZRuNd` |

Règles :
- **Langue** : si elle n'est pas évidente dans la demande, la demander à Alaa avant de générer. Toujours utiliser le clone natif de la langue (pas le clone FR qui parle une autre langue).
- **Ne jamais mélanger deux voix dans un même épisode.** Pour corriger un épisode déjà narré avec une autre voix, garder cette voix-là (Fortunes & Ruines : `VOICE=previous`).
- **Réglages de génération par usage** (narration, shorts, pédagogie, enfants) : `voix-universelle/voices.json`, section `presets`.
- Les générations coûtent des crédits : demander l'accord avant toute génération longue ou en série.
- Les extraits audio de la voix clonée ne sont jamais commités (`.gitignore`).
