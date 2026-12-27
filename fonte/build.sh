set -e
cd "$(dirname "$0")"
J=/usr/lib/android-sdk/platforms/android-23/android.jar
rm -rf obj bin; mkdir -p obj bin
javac -nowarn -source 8 -target 8 -bootclasspath $J -d obj src/br/idiomasdomundo/offline/*.java
dalvik-exchange --dex --min-sdk-version=24 --output=bin/classes.dex obj
aapt package -f --min-sdk-version 24 --target-sdk-version 34 -M AndroidManifest.xml -S res -A assets -I $J -F bin/base.apk
(cd bin && aapt add base.apk classes.dex >/dev/null)
zipalign -f -p 4 bin/base.apk bin/aligned.apk
[ -f chave.jks ] || { openssl rand -hex 16 > senha.txt; keytool -genkeypair -keystore chave.jks -alias idm -keyalg RSA -keysize 2048 -validity 10000 -storepass "$(cat senha.txt)" -keypass "$(cat senha.txt)" -dname "CN=Idiomas do Mundo"; }
apksigner sign --ks chave.jks --ks-key-alias idm --ks-pass file:senha.txt --out IdiomasDoMundo_2.apk bin/aligned.apk
