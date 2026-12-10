# CetakGo (Kelompok 7, Kewirausahaan)

Purwarupa MVP dan portofolio proyek **CetakGo**, layanan pemesanan cetak dan jilid
dokumen berbasis web untuk mahasiswa. Dibangun dengan Streamlit dari berkas P15/UAS
(Pitch Deck, Naskah Storytelling, Bukti Validasi, Rancangan MVP, Skenario Demo, Kontribusi).

## Menjalankan
```bash
pip install -r requirements.txt
streamlit run app.py
```
Buka http://localhost:8501. Untuk demo dua perangkat (pelanggan di HP, mitra di laptop),
jalankan di satu komputer lalu buka alamat "Network URL" dari kedua perangkat.

## Isi aplikasi
**Layanan (purwarupa):** Beranda, Buat pesanan, Lacak pesanan, Panel mitra, Panel admin.
**Dokumentasi proyek:** Masalah dan bukti, Model bisnis dan BEP, Risiko, Rancangan MVP dan
status, Skenario demo, Tim dan kontribusi, Rencana pilot.

Kode akses demo: admin `admin-demo`, mitra A `mitra-a-demo`, mitra B `mitra-b-demo`.
Ganti lewat variabel lingkungan `CETAKGO_KODE_ADMIN`, `CETAKGO_KODE_MITRA_A`,
`CETAKGO_KODE_MITRA_B` (kode demo otomatis tersembunyi bila variabel ini diset).

Alur demo cepat: Panel admin, tab "Log audit dan data demo", "Isi 3 pesanan contoh".
Atau buat pesanan sendiri dengan "PDF contoh sintetis".

## STATUS (penting untuk presentasi)
- Ini **purwarupa**, bukan layanan aktif, dan **belum diuji dengan pengguna**.
- Data disimpan di memori server dan hilang saat aplikasi restart. Belum ada database,
  autentikasi sungguhan (MFA), atau integrasi pembayaran.
- Tarif di form pesanan adalah **tarif contoh**, bukan angka T14 dan bukan penawaran mitra.
  Angka T14 (Rp20.000, Rp14.000, Rp150.000, BEP 25, target 90) hanya ada di halaman
  Model bisnis dan BEP, dan tetap berstatus simulasi.
- Dokumen asli (`.docx`/`.pptx`) masih menulis "website belum dibangun". Perbarui menjadi
  "purwarupa Streamlit tersedia, belum diuji pengguna" supaya konsisten dengan aplikasi ini.

## Struktur
```
app.py              navigasi, tema, logo
cetakgo/content.py  semua konten dari dokumen proyek (edit di sini)
cetakgo/store.py    penyimpanan memori, tarif contoh, status, PDF sintetis
cetakgo/ui.py       CSS dan komponen (tiket, linimasa, bar statistik)
views/layanan.py    halaman layanan
views/proyek.py     halaman dokumentasi
assets/             logo (SVG + PNG)
tools/make_logo.py  pembuat logo
tests/test_flow.py  tes alur end-to-end (python tests/test_flow.py)
```

## Publikasi (Streamlit Community Cloud)
Unggah folder ke GitHub, lalu deploy `app.py` di share.streamlit.io. Sebelum publik:
ganti kode akses lewat Secrets/variabel lingkungan, dan biarkan tombol "Tampilkan NIM"
mati. Jangan unggah dokumen asli ke aplikasi demo.

## Logo
Ikon: lembar dokumen dengan bar warna CMYK (tinta cetak) dan lencana panah "go".
Warna: navy `#0E2A47`, cyan `#00AEEF`, magenta `#E6007E`, kuning `#FFD400`.
Font wordmark: Poppins Bold (teks sudah diubah menjadi path, aman dipakai di mana saja).
File: `cetakgo-logo.svg/png` (terang), `cetakgo-logo-dark.svg/png` (latar gelap),
`cetakgo-icon.svg`, `cetakgo-icon-512.png`, `cetakgo-favicon-64.png`.
