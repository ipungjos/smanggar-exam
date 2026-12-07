# SMANGGAR EXAM

Aplikasi ujian Android berbasis Python + Kivy untuk SMAN Pesanggaran.

## Versi 0.2.0 — WebView prototype

- Halaman beranda Kivy yang diperbarui.
- Tautan Google Forms bawaan dapat diedit.
- Pada Android, formulir ditampilkan melalui Android WebView di dalam aplikasi.
- Tombol KEMBALI pada header WebView menavigasi riwayat halaman atau kembali ke beranda.
- Pada desktop, tautan dibuka di browser default sebagai fallback.

## Status keamanan

**Belum menjadi secure exam browser.** WebView di dalam aplikasi tidak dengan sendirinya mencegah siswa berpindah aplikasi, mengambil screenshot, membuka panel notifikasi, atau menggunakan perangkat lain.

Mode kiosk Android / Lock Task memerlukan konfigurasi dan provisioning perangkat yang sesuai. Fitur tersebut belum diaktifkan. Jangan gunakan aplikasi ini sebagai satu-satunya pengamanan ujian resmi sebelum pengujian perangkat dan pengelolaan Android selesai.

## Tautan formulir bawaan

Didefinisikan pada konstanta `DEFAULT_EXAM_URL` di `main.py`. Guru dapat mengubahnya sebelum build.

## Menjalankan di komputer

```bash
python -m pip install kivy
python main.py
```

## Build APK

GitHub Actions menjalankan Buildozer. Buka tab Actions, pilih workflow **Build Android APK**, lalu unduh artifact `smanggar-exam-debug-apk` setelah run berhasil.

## Roadmap

1. Uji WebView pada perangkat Android dan pastikan Google Forms dapat dikirim.
2. Uji kompatibilitas timer dan respons ke Google Sheets.
3. Rancang Android Lock Task / kiosk dengan metode provisioning yang sesuai.
4. Uji keamanan, navigasi, aksesibilitas, dan berbagai versi Android.
5. Siapkan rilis bertanda tangan untuk distribusi setelah pengujian.

## Privasi

Repositori ini Public. Jangan menyimpan password, token, kredensial guru, atau data pribadi siswa di dalam kode atau commit.
