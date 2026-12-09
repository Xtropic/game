#!/usr/bin/env bash
# Builds The Lull as an installable Android app (APK) that plays fully offline.
#
# The web build (dist/) is packed into the APK under assets/www and played by a full-screen WebView
# (android/src/.../MainActivity.java). No Gradle, no Google Maven: just the Android SDK's command-line tools,
# which Ubuntu/Debian package:  sudo apt-get install aapt apksigner zipalign android-sdk-platform-23 dalvik-exchange
# (any Android SDK works too: set ANDROID_JAR to its platforms/android-*/android.jar and put build-tools on PATH).
#
# usage: tools/android/build.sh [--skip-web]
# env:   LULL_KEYSTORE  signing key (default: build/android/lull.keystore, made on first run). KEEP THE SAME KEY for
#                       every build: Android only installs an update over the old app (keeping its saves) when both
#                       were signed with the same key.
#        LULL_KEYPASS   its password (default "thelull")
#        LULL_VERSION   versionCode (default: commit count), shown version comes from package.json
set -euo pipefail
cd "$(dirname "$0")/../.."
ROOT=$PWD
OUT=$ROOT/build/android
ANDROID_JAR=${ANDROID_JAR:-/usr/lib/android-sdk/platforms/android-23/android.jar}
DX=$(command -v d8 || command -v dalvik-exchange || command -v dx)
KEYSTORE=${LULL_KEYSTORE:-$OUT/lull.keystore}
KEYPASS=${LULL_KEYPASS:-thelull}
CODE=${LULL_VERSION:-$(git rev-list --count HEAD 2>/dev/null || echo 1)}
NAME=$(node -p "require('./package.json').version")

[[ "${1:-}" == "--skip-web" ]] || npm run build

rm -rf "$OUT/stage" && mkdir -p "$OUT/stage"/{assets,res,gen,classes}
S=$OUT/stage
# the game: everything the page loads, without source maps or the 3D test page
cp -r dist "$S/assets/www"
find "$S/assets/www" -name '*.map' -delete
rm -f "$S/assets/www/test3d.html"
cp -r android/res/. "$S/res/"
python3 tools/android/icon.py public/portraits/rhea.jpg "$S/res"
sed -e "s/android:versionCode=\"[0-9]*\"/android:versionCode=\"$CODE\"/" -e "s/android:versionName=\"[^\"]*\"/android:versionName=\"$NAME\"/" \
  android/AndroidManifest.xml > "$S/AndroidManifest.xml"

aapt package -f -m -M "$S/AndroidManifest.xml" -S "$S/res" -I "$ANDROID_JAR" -J "$S/gen"
javac -nowarn -Xlint:-options -source 8 -target 8 -encoding UTF-8 -bootclasspath "$ANDROID_JAR" -d "$S/classes" \
  $(find "$S/gen" android/src -name '*.java')
if [[ "$(basename "$DX")" == d8 ]]; then d8 --output "$S" --lib "$ANDROID_JAR" $(find "$S/classes" -name '*.class');
else "$DX" --dex --output="$S/classes.dex" "$S/classes"; fi

# mp3/jpg/png/webp are already compressed: store them as they are so they load straight from the APK
aapt package -f -M "$S/AndroidManifest.xml" -S "$S/res" -A "$S/assets" -I "$ANDROID_JAR" \
  -0 mp3 -0 jpg -0 png -0 webp -F "$S/unsigned.apk"
(cd "$S" && aapt add unsigned.apk classes.dex >/dev/null)
zipalign -f -p 4 "$S/unsigned.apk" "$S/aligned.apk"

if [[ ! -f "$KEYSTORE" ]]; then
  echo "making a new signing key at $KEYSTORE (keep it: later builds must use the same one)"
  keytool -genkeypair -keystore "$KEYSTORE" -storepass "$KEYPASS" -keypass "$KEYPASS" -alias lull \
    -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=The Lull" >/dev/null
fi
apksigner sign --ks "$KEYSTORE" --ks-pass "pass:$KEYPASS" --ks-key-alias lull --out "$OUT/the-lull.apk" "$S/aligned.apk"
apksigner verify "$OUT/the-lull.apk"
echo "built $OUT/the-lull.apk ($(du -h "$OUT/the-lull.apk" | cut -f1), version $NAME ($CODE))"
