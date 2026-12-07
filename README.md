# SMANGGAR EXAM

Prototipe aplikasi Android pendamping ujian untuk SMAN Pesanggaran.

## Status saat ini

Versi 0.1.0 adalah **prototipe launcher**. Aplikasi menampilkan tautan Google Forms dan membukanya melalui aplikasi browser Android. Ini belum merupakan secure exam browser dan **belum mengunci perangkat**.

Jangan gunakan untuk ujian resmi sebelum fitur kiosk/lock-task diuji pada perangkat sekolah dan dibangun sebagai aplikasi Android yang dikelola dengan kebijakan perangkat yang sesuai.

## Konfigurasi

Tautan awal dapat diganti pada konstanta `DEFAULT_EXAM_URL` di `main.py`.

## Menjalankan di komputer

```bash
python -m pip install kivy
python main.py
```

## Build APK

Build otomatis disiapkan melalui GitHub Actions. Jalankan workflow **Build Android APK** dari tab Actions. APK hanya artefak uji, bukan bukti bahwa penguncian perangkat sudah aktif.

## Rencana pengembangan

1. Implementasi WebView di dalam aplikasi.
2. Rancangan mode kiosk Android / Lock Task dan persyaratan provisioning perangkat.
3. Uji kompatibilitas Google Forms dan add-on timer.
4. Uji alur pengiriman respons sampai masuk ke Google Sheets.
5. Uji keamanan pada berbagai merek dan versi Android.

## Privasi dan keamanan

Jangan menaruh token, password guru, kredensial Google, atau data siswa di repositori publik. Repositori ini bersifat Public.
