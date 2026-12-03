# Kivy-app

Exported from PyForge. A Kivy app, built into an Android APK by Buildozer on GitHub Actions.

## Build the APK
1. Create an empty repository on GitHub and push this folder to the `main` branch
   (`git init && git add -A && git commit -m "first" && git branch -M main &&
   git remote add origin <repo-url> && git push -u origin main`).
2. Open the repository's **Actions** tab. *Build APK* runs on every push (or press **Run workflow**).
   The first build downloads the Android SDK/NDK and takes 20-40 minutes; later builds reuse the cache.
3. Download the **apk** artifact from the finished run and install it.

## Notes
- Buildozer starts `main.py`. Settings live in `buildozer.spec`.
- `requirements` in `buildozer.spec` was detected from your imports. python-for-android does not install dependencies
  of dependencies, so add any missing ones there if the app crashes on start with an ImportError.
- Android permissions you ticked in PyForge are in `android.permissions`.
- Generated without a test build: if the first run fails, the Actions log shows exactly what to fix.
# kivy-app
