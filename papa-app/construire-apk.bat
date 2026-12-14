@echo off
setlocal
title Mon francais - construction de l'APK
cd /d "%~dp0android"

echo.
echo === Mon francais : construction de l'APK ===
echo.

rem --- 1. Java : celui fourni avec Android Studio ---
if not defined JAVA_HOME if exist "%ProgramFiles%\Android\Android Studio\jbr\bin\java.exe" set "JAVA_HOME=%ProgramFiles%\Android\Android Studio\jbr"
if not defined JAVA_HOME if exist "%LOCALAPPDATA%\Programs\Android Studio\jbr\bin\java.exe" set "JAVA_HOME=%LOCALAPPDATA%\Programs\Android Studio\jbr"
if not defined JAVA_HOME (
  echo [ERREUR] Java introuvable. Installez Android Studio puis relancez ce fichier.
  goto :fin
)
echo Java : %JAVA_HOME%

rem --- 2. SDK Android : installe par l'assistant d'Android Studio ---
if not defined ANDROID_HOME if exist "%LOCALAPPDATA%\Android\Sdk" set "ANDROID_HOME=%LOCALAPPDATA%\Android\Sdk"
if not defined ANDROID_HOME (
  echo [ERREUR] SDK Android introuvable. Ouvrez Android Studio une premiere fois
  echo          et terminez l'assistant d'installation, choix Standard.
  goto :fin
)
echo SDK  : %ANDROID_HOME%

rem --- 3. Cle de signature de la famille : creee une seule fois, A GARDER ---
if not exist "keystore\monfrancais.jks" (
  echo Creation de la cle de signature...
  if not exist keystore mkdir keystore
  "%JAVA_HOME%\bin\keytool.exe" -genkeypair -keystore keystore\monfrancais.jks -alias monfrancais -keyalg RSA -keysize 2048 -validity 10000 -storepass monfrancais -keypass monfrancais -dname "CN=Mon francais, O=Famille, C=FR"
  if errorlevel 1 goto :erreur
)
> keystore\keystore.properties echo storeFile=monfrancais.jks
>> keystore\keystore.properties echo storePassword=monfrancais
>> keystore\keystore.properties echo keyAlias=monfrancais
>> keystore\keystore.properties echo keyPassword=monfrancais

rem --- 4. Construction (la premiere fois : 5 a 15 minutes de telechargements) ---
call gradlew.bat --no-daemon assembleRelease
if errorlevel 1 goto :erreur

copy /y "app\build\outputs\apk\release\app-release.apk" "%~dp0MonFrancais.apk" >nul
echo.
echo  OK ! L'APK est pret : %~dp0MonFrancais.apk
echo  Copiez-le sur le telephone et la tablette, puis ouvrez-le pour l'installer.
goto :fin

:erreur
echo.
echo [ERREUR] La construction a echoue. Lisez le message ci-dessus,
echo          ou ouvrez le dossier android dans Android Studio.

:fin
echo.
pause
