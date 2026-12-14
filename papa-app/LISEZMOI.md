# Mon français — l'appli de Papa (Android)

Appli pour apprendre le français parlé du quotidien, avec la traduction en arabe sous chaque phrase.
Elle fonctionne **sans Internet** : la voix est celle du téléphone, les polices sont intégrées.

## Contenu du dossier

| Élément | Rôle |
|---|---|
| `web/index.html` | L'appli elle-même : toutes les leçons, les exercices, le texte. **C'est le seul fichier à modifier.** |
| `android/` | Le projet Android qui emballe la page en APK, avec la voix du téléphone. |
| `construire-apk.bat` | Windows : double-clic pour fabriquer `MonFrancais.apk`. |
| `construire-apk.sh` | Même chose sur Mac ou Linux. |
| `apk/MonFrancais.apk` | APK de **test** construit automatiquement par GitHub (voir plus bas). |

## Ce soir : fabriquer l'APK sur le PC

0. **Dézipper le dossier** de préférence dans `C:\PapaApp` : un chemin court, sans espace ni accent,
   évite les erreurs de Gradle sous Windows.
1. **Installer Android Studio** (gratuit) : https://developer.android.com/studio
   Au premier lancement, laisser l'assistant faire l'installation **Standard** jusqu'au bout
   (il télécharge le SDK Android, plusieurs Go : prévoir 20 à 40 minutes).
2. **Double-cliquer sur `construire-apk.bat`.**
   La première fois, Gradle télécharge ses outils : 5 à 15 minutes. Les fois suivantes : environ 1 minute.
3. Le fichier **`MonFrancais.apk`** apparaît dans ce dossier.

Si le script échoue : ouvrir Android Studio → *Open* → choisir le dossier `android` →
attendre la fin de la synchronisation → menu *Build* → *Build App Bundle(s) / APK(s)* → *Build APK(s)*.

> **La clé de signature** est créée au premier passage dans `android/keystore/`.
> **Gardez une copie de ce dossier** (clé USB, Drive privé) : sans la même clé, une mise à jour
> ne s'installe pas par-dessus l'ancienne version, et il faut désinstaller (la progression est perdue).
> Ne la mettez jamais sur GitHub : le dépôt est public (elle est exclue par `.gitignore`).

## Installer sur le téléphone et la tablette

1. Copier `MonFrancais.apk` sur l'appareil (câble USB, Google Drive, WhatsApp à soi-même…).
2. L'ouvrir depuis l'appli *Fichiers*. Android demande d'**autoriser l'installation d'applis inconnues**
   pour cette appli : accepter.
3. Si Play Protect affiche « Appli non vérifiée » : *Plus de détails* → *Installer quand même*.
4. L'icône bleue **« Mon français »** apparaît.

## Premier lancement (à faire par la famille)

1. **Réglages** (roue en haut à droite) : prénom, ville, personne à appeler, téléphone, adresse.
2. **Tester** la voix. Si elle ne parle pas, ou pas en français :
   bouton **Voix du téléphone** → moteur *Services vocaux Google* → installer **Français (France)**.
3. **Taille du texte** : choisir le A le plus confortable.
4. Faire la leçon 1 ensemble.

## Mettre à jour l'appli

1. Modifier `web/index.html` (les phrases sont dans le tableau `S`, une leçon par bloc).
2. Relancer `construire-apk.bat`.
3. Installer le nouvel APK **par-dessus** l'ancien : la progression est conservée (même clé).

## Progression et sauvegarde

- La progression est enregistrée **dans l'appareil**. Téléphone et tablette ont chacun la leur.
- *Réglages → Sauvegarde* : **Copier le code** puis le coller sur l'autre appareil (*Restaurer*).
  À faire aussi **avant de désinstaller** l'appli.

## L'APK de test de GitHub

À chaque modification de `web/` ou `android/`, GitHub Actions reconstruit l'appli et dépose
`apk/MonFrancais.apk`. Il sert à vérifier que tout se construit et à tester tout de suite.
Il est signé avec une clé jetable : pour passer ensuite à l'APK construit sur le PC,
**sauvegarder la progression, désinstaller, installer, restaurer**.

## Fiche technique

- Android 5.0 et plus (minSdk 21, targetSdk 34), téléphone et tablette, portrait et paysage.
- Aucune permission demandée, aucune connexion Internet, aucune publicité, aucun suivi.
- Voix : moteur de synthèse vocale du téléphone (pont Java → page web dans `MainActivity.java`).
- Bouton retour d'Android : revient à l'écran précédent de l'appli.
