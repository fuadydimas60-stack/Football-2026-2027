# PES 2026: Update Eropa & Indonesia 2026/2027 (APK Builder)

Paket siap unggah ke GitHub untuk membangun file `app-debug.apk` secara otomatis memakai **Capacitor 9**, **Node.js 24**, **Java 21**, dan **GitHub Actions** (orientasi terkunci **Landscape** & mode **Fullscreen Immersive**).

## Cara Upload & Build APK di GitHub (Web UI)

1. Buat repositori baru di GitHub (misal: `pes-2026-eropa-indonesia`), pilih **Public** atau **Private**, kosongkan centang README.
2. Ekstrak file ZIP ini di komputermu.
3. Di repositori GitHub baru, klik **Add file → Upload files**, lalu seret/unggah **isi** folder ini (termasuk folder `.github/`, `www/`, `package.json`, `capacitor.config.json`, `.gitignore`, `README.md`).
   - *Catatan:* jika unggah folder `.github` tersembunyi di web UI tidak ikut terseret, buat file baru manual dengan klik **Add file → Create new file**, ketik nama `.github/workflows/build-apk.yml`, lalu tempel isi file `build-apk.yml`.
4. Klik **Commit changes**.
5. Buka tab **Actions** → tunggu workflow **Build Android APK** selesai (±2–4 menit) hingga centang hijau.
6. Klik run yang selesai → bagian **Artifacts** → unduh **PES-2026-APK**, lalu ekstrak untuk mendapatkan **`app-debug.apk`**.

## Catatan Koneksi Internet
Versi ini masih memuat **Three.js 0.170.0** (`esm.sh`), **Tailwind CSS** (`cdn.tailwindcss.com`), dan **Google Fonts** dari internet, jadi pastikan HP terhubung ke internet saat membuka game pertama kali / bermain.
