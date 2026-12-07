# SMANGGAR EXAM

Portal ujian digital untuk SMAN Pesanggaran.

## Web Edition (versi utama yang sedang disiapkan)

Website statis berbasis HTML, CSS, dan JavaScript. Siswa dapat membuka portal melalui browser HP Android atau komputer tanpa memasang APK.

### Berkas website
- `index.html` — halaman portal dan area formulir ujian.
- `style.css` — tampilan responsif.
- `app.js` — interaksi halaman.

### Formulir
Website menampilkan Google Forms melalui iframe dan menyediakan tautan alternatif **Buka di browser**. Tautan formulir siswa yang digunakan adalah:
https://docs.google.com/forms/d/e/1FAIpQLSf9mvrGw213Pkg-s2D3PPduKRf1zumYA9Bjta7A9OIsIIDwJg/viewform

Google Forms dan spreadsheet rekap nilai tetap dikelola terpisah. Website ini tidak menyimpan identitas, jawaban, atau nilai siswa.

### Penerbitan melalui GitHub Pages
Workflow `.github/workflows/deploy-pages.yml` menerbitkan isi repositori ke GitHub Pages.

Jika Pages belum pernah diaktifkan:
1. Buka **Settings → Pages** pada repositori.
2. Pada **Build and deployment → Source**, pilih **GitHub Actions**.
3. Buka tab **Actions** dan periksa workflow **Deploy SMANGGAR EXAM Website**.
4. Setelah deployment berhasil, alamat website akan tampil pada bagian **Settings → Pages** dan ringkasan workflow.

## Catatan keamanan
Website ini adalah portal akses ujian, **bukan secure exam browser**. Website biasa tidak dapat menjamin pemblokiran screenshot, perpindahan aplikasi, panel notifikasi, atau penggunaan perangkat lain. Pengawasan guru dan tata tertib ujian tetap diperlukan.

## APK prototype (arsip)
Repositori ini juga menyimpan prototipe Android berbasis Python + Kivy pada `main.py` dan `buildozer.spec`. APK tersebut bukan jalur utama untuk siswa pada Web Edition.

## Privasi
Jangan menyimpan password, token, kredensial guru, atau data pribadi siswa di dalam kode atau commit.
