#!/usr/bin/env bash
# Mon français : construction de l'APK (Mac / Linux)
set -e
cd "$(dirname "$0")/android"

if [ -z "$JAVA_HOME" ]; then
  for j in "/Applications/Android Studio.app/Contents/jbr/Contents/Home" "$HOME/android-studio/jbr" "/opt/android-studio/jbr"; do
    [ -x "$j/bin/java" ] && export JAVA_HOME="$j" && break
  done
fi
[ -z "$JAVA_HOME" ] && { echo "[ERREUR] Java introuvable : installez Android Studio."; exit 1; }

if [ -z "$ANDROID_HOME" ]; then
  for s in "$HOME/Library/Android/sdk" "$HOME/Android/Sdk"; do
    [ -d "$s" ] && export ANDROID_HOME="$s" && break
  done
fi
[ -z "$ANDROID_HOME" ] && { echo "[ERREUR] SDK Android introuvable : terminez l'assistant d'Android Studio."; exit 1; }

# Clé de signature de la famille : créée une seule fois, à garder.
if [ ! -f keystore/monfrancais.jks ]; then
  mkdir -p keystore
  "$JAVA_HOME/bin/keytool" -genkeypair -keystore keystore/monfrancais.jks -alias monfrancais -keyalg RSA -keysize 2048 \
    -validity 10000 -storepass monfrancais -keypass monfrancais -dname "CN=Mon francais, O=Famille, C=FR"
fi
printf 'storeFile=monfrancais.jks\nstorePassword=monfrancais\nkeyAlias=monfrancais\nkeyPassword=monfrancais\n' > keystore/keystore.properties

chmod +x gradlew
./gradlew --no-daemon assembleRelease
cp app/build/outputs/apk/release/app-release.apk ../MonFrancais.apk
echo "OK : APK prêt dans $(cd .. && pwd)/MonFrancais.apk"
