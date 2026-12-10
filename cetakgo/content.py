"""Konten proyek CetakGo.

Semua isi di sini bersumber dari berkas Kelompok 7: Pitch Deck, Naskah
Storytelling, Bukti Validasi, Dokumentasi Rancangan MVP, Skenario Demo, Log
Kontribusi, serta panduan P15 dan UAS. Edit file ini bila data berubah, bukan
kode halamannya.
"""

NAMA = "CetakGo"
TAGLINE = "Pesan cetak dan jilid dokumen secara terencana."
KELOMPOK = "Kelompok 7"
MATKUL = "Kewirausahaan (FSK4104)"
KAMPUS = "S1 Sistem Komputer, Fakultas Ilmu Komputer, Universitas Sriwijaya"

# ------------------------------------------------------------------ tim
TIM = [
    {"nama": "Aditya Pasha", "nim": "09011282429063",
     "peran": "Koordinator dan pengelola operasional",
     "kontribusi": "Mengkoordinasikan pitch; menyusun alur operasional, model biaya, "
                   "BEP simulasi, risiko keterlambatan, dan keputusan pilot; "
                   "membawakan bagian keuangan dan operasi.",
     "porsi": 25},
    {"nama": "Bagas Perdhana Putra", "nim": "09011382429157",
     "peran": "Pengelola sistem",
     "kontribusi": "Menyusun spesifikasi rancangan MVP, alur data, hak akses, kontrol "
                   "privasi dan keamanan, storyboard layar, serta narasi demo konseptual.",
     "porsi": 25},
    {"nama": "Muhammad Rizki", "nim": "09011382429174",
     "peran": "Kerja sama dan komunikasi mitra",
     "kontribusi": "Menyusun SOP penerimaan pesanan, pemeriksaan spesifikasi, komunikasi "
                   "mitra, prosedur cetak ulang, status pesanan, dan skenario demo sisi mitra.",
     "porsi": 25},
    {"nama": "Ahmad Yusra Ihsanuddin", "nim": "09011382429150",
     "peran": "Pemasaran dan pelayanan pelanggan",
     "kontribusi": "Menyusun masalah pelanggan, ringkasan data wawancara, target pasar, "
                   "register bukti validasi, funnel pilot, dan narasi pembuka dan penutup pitch.",
     "porsi": 25},
]

# --------------------------------------------------------------- masalah
MASALAH = [
    ("Waktu menunggu",
     "Mahasiswa perlu mencetak laporan, tugas, dan dokumen sidang. Antrean bisa menyita waktu."),
    ("Spesifikasi",
     "Instruksi warna, ukuran, jumlah halaman, dan jilid berisiko tidak tercatat konsisten."),
    ("Status pesanan",
     "Pelanggan belum tentu tahu apakah dokumennya sedang diproses atau sudah siap diambil."),
]

# Data lapangan: wawancara 30 responden (Tugas 11, dirujuk di Tugas 14)
VALIDASI = [
    {"label": "Pernah antre lebih dari 10 menit", "n": 20, "total": 30,
     "catatan": "Tidak mengukur durasi rata-rata maupun transaksi."},
    {"label": "Bersedia mencoba layanan pemesanan web", "n": 13, "total": 30,
     "catatan": "Niat mencoba bukan bukti penggunaan atau kesediaan membayar."},
    {"label": "Tingkat akhir: pernah antre", "n": 9, "total": 10,
     "catatan": "Subkelompok kecil; tidak boleh digeneralisasi ke semua mahasiswa."},
    {"label": "Tingkat akhir: bersedia mencoba", "n": 7, "total": 10,
     "catatan": "Subkelompok kecil; tidak boleh digeneralisasi ke semua mahasiswa."},
]

BUKTI = [
    ("B01", "Antrean lebih dari 10 menit dialami sebagian responden",
     "Wawancara 30 responden (data Tugas 11, dirujuk di Tugas 14)",
     "20 dari 30 responden (66,7%) pernah antre lebih dari 10 menit. "
     "Tidak mengukur durasi rata-rata atau transaksi.", "Fakta lapangan"),
    ("B02", "Ada minat awal mencoba layanan web",
     "Wawancara 30 responden (data Tugas 11)",
     "13 dari 30 responden (43,3%) bersedia mencoba. Niat mencoba bukan bukti "
     "penggunaan atau kesediaan membayar.", "Fakta lapangan"),
    ("B03", "Kebutuhan lebih kuat pada mahasiswa tingkat akhir",
     "Subkelompok mahasiswa tingkat akhir dalam wawancara Tugas 11",
     "9 dari 10 pernah antre; 7 dari 10 bersedia mencoba. Subkelompok kecil, "
     "tidak boleh digeneralisasi.", "Fakta lapangan"),
    ("B04", "Harga dan biaya menghasilkan margin kontribusi Rp6.000",
     "Asumsi simulasi di Tugas 14",
     "Harga rata-rata Rp20.000 dikurangi biaya variabel Rp14.000. Belum "
     "merupakan penawaran final dari mitra.", "Simulasi"),
    ("B05", "BEP simulasi 25 transaksi per bulan",
     "Perhitungan Tugas 14",
     "Biaya tetap Rp150.000 dibagi margin kontribusi Rp6.000. Perlu diperbarui "
     "dengan biaya riil.", "Simulasi"),
    ("B06", "Alur unggah, bayar, teruskan, cetak, ambil dapat dijalankan",
     "Rancangan proses CetakGo di Tugas 14",
     "Purwarupa Streamlit mendemonstrasikan alurnya dengan data sintetis. "
     "Belum ada uji pengguna yang mencatat waktu, kesalahan, atau keberhasilan tugas.",
     "Belum diuji"),
    ("B07", "Kontrol privasi dan penghapusan dokumen dapat diterapkan",
     "Rancangan kontrol Tugas 14",
     "Tautan sementara, hak akses minimum, MFA, penghapusan dokumen 7 hari, dan "
     "retensi metadata 90 hari masih rancangan. Purwarupa hanya meniru sebagian "
     "perilakunya; belum diuji secara keamanan.", "Rencana uji"),
]

INTERPRETASI = (
    "Hasil wawancara mendukung adanya masalah antrean dan minat awal terhadap "
    "pemesanan berbasis web. Data belum membuktikan bahwa responden akan benar-benar "
    "memakai layanan, bersedia membayar harga tertentu, atau bahwa mitra fotokopi siap "
    "menjalankan proses CetakGo."
)

RENCANA_VALIDASI = [
    ("Uji kegunaan MVP",
     "10-12 mahasiswa mencoba alur dengan dokumen sintetis",
     "Minimal 85% peserta menyelesaikan tugas inti tanpa bantuan kritis",
     "Catatan tugas, waktu, kesalahan, umpan balik"),
    ("Wawancara mitra",
     "Minimal 1 mitra fotokopi; validasi harga dan SOP",
     "Mitra memahami alur, kapasitas, pembagian biaya, dan prosedur privasi",
     "Notulen dan persetujuan tertulis bila tercapai"),
    ("Uji operasional terbatas",
     "Pilot 2 minggu dengan satu mitra setelah gerbang 1 dan 2 terpenuhi",
     "Median waktu pesanan sederhana 15 menit atau kurang; kesalahan cetak 5% atau kurang",
     "Log status, waktu, keluhan, catatan cetak ulang"),
    ("Validasi pasar",
     "Catat pengunjung, unggah, pembayaran, pengambilan, pesanan ulang",
     "Bandingkan transaksi aktual dengan BEP simulasi dan target pilot",
     "Rekap funnel dan transaksi"),
]

ETIKA_DATA = (
    "Jangan mengunggah dokumen pelanggan nyata untuk demonstrasi. Gunakan PDF sintetis "
    "tanpa data pribadi. Kontak pelanggan hanya dipakai untuk kebutuhan transaksi; "
    "promosi memerlukan dasar pemrosesan dan persetujuan yang sesuai. Data dokumen "
    "dibatasi aksesnya dan dihapus sesuai kebijakan yang disepakati."
)

SUMBER_T14 = (
    "Tim Kelompok 7. (2026). Laporan Tugas Kelompok Pertemuan 14: Analisis Risiko dan "
    "Keberlanjutan CetakGo. Data wawancara mengacu pada Laporan Tugas Kelompok "
    "Pertemuan 11 sebagaimana dirujuk dalam Tugas 14."
)

# ------------------------------------------------------------ keuangan (T14)
ASUMSI = {
    "harga": 20_000,       # Rp per pesanan (rata-rata)
    "variabel": 14_000,    # Rp per pesanan
    "tetap": 150_000,      # Rp per bulan
    "target": 90,          # transaksi per bulan
}

# ---------------------------------------------------------------- risiko
RISIKO = [
    ("R-01", "Keterlambatan",
     "Kuota pesanan, antrean berdasarkan konfirmasi, estimasi dan notifikasi.",
     "Kuota pesanan aktif di panel admin"),
    ("R-02", "Salah cetak atau status",
     "Pemeriksaan spesifikasi; status hanya diperbarui setelah pemeriksaan.",
     "Mitra wajib mencentang pemeriksaan spesifikasi sebelum memproses"),
    ("R-03", "Privasi dokumen",
     "Akses minimum, tautan sementara, MFA, penghapusan dokumen 7 hari.",
     "Isi dokumen dihapus saat pesanan selesai; mitra hanya melihat pesanan miliknya"),
    ("R-04", "Gangguan web atau pembayaran",
     "Backup, uji pemulihan, prosedur manual sementara.",
     "Belum ada: purwarupa memakai penyimpanan memori"),
    ("R-05", "Volume di bawah BEP",
     "Ukur funnel dan transaksi; revisi harga dan biaya sebelum ekspansi.",
     "Simulator BEP dan rekap pesanan (CSV) di panel admin"),
    ("R-06", "Limbah kertas",
     "Pratinjau, pemeriksaan sebelum cetak, catat cetak ulang dan halaman terbuang.",
     "Mitra mencatat halaman cetak ulang per pesanan"),
]

# ------------------------------------------------------------------- MVP
TUJUAN_MVP = (
    "Menguji apakah mahasiswa dapat mengirim pesanan cetak atau jilid dengan spesifikasi "
    "yang jelas, dan apakah mitra dapat menerima, memproses, serta memperbarui status "
    "pesanan secara konsisten."
)

PERAN = [
    ("Pelanggan / mahasiswa",
     "Mengunggah PDF, memilih spesifikasi, memantau status, mengambil hasil",
     "Membuat pesanan dan melihat pesanan miliknya",
     ["Unggah PDF", "Pilih spesifikasi", "Periksa ringkasan", "Pantau status", "Ambil hasil"]),
    ("Admin CetakGo",
     "Memeriksa metadata, meneruskan pesanan, membantu kendala",
     "Melihat metadata pesanan; akses isi dokumen dibatasi",
     ["Periksa metadata", "Teruskan pesanan", "Pantau antrean", "Bantu kendala"]),
    ("Mitra fotokopi",
     "Mengakses dokumen pesanan aktif, mencetak, menjilid, memperbarui status",
     "Hanya pesanan yang ditugaskan dan masih aktif",
     ["Akses pesanan aktif", "Periksa spesifikasi", "Cetak dan jilid", "Perbarui status"]),
]

FITUR = [
    ("Formulir pesanan",
     "Nama dan kontak seperlunya, unggah PDF, warna, ukuran, jumlah halaman, jenis jilid, salinan",
     "Pesanan tidak dapat dikirim jika spesifikasi wajib belum lengkap",
     "Tersedia di purwarupa"),
    ("Ringkasan pesanan",
     "Menampilkan file, spesifikasi, estimasi biaya sebelum konfirmasi",
     "Pelanggan dapat memeriksa ulang sebelum mengirim",
     "Tersedia di purwarupa"),
    ("Status pesanan",
     "Diterima, diproses, dicetak/dijilid, siap diambil, selesai",
     "Diperbarui oleh pihak berwenang dan tercatat",
     "Tersedia di purwarupa"),
    ("Panel admin dan mitra",
     "Daftar pesanan dan detail yang diperlukan untuk pemrosesan",
     "Akses berbasis peran; mitra tidak melihat pesanan mitra lain",
     "Tersedia di purwarupa (kode akses demo)"),
    ("Pengamanan dokumen",
     "Tautan sementara, akses minimum, MFA admin/mitra, hapus dokumen 7 hari setelah selesai",
     "Harus diuji dengan dokumen sintetis sebelum menerima dokumen pelanggan",
     "Sebagian ditiru; belum diuji"),
    ("Retensi metadata",
     "Data pesanan tanpa isi dokumen disimpan 90 hari",
     "Penghapusan dan akses dapat diaudit",
     "Belum diimplementasikan"),
]

ALUR = [
    "Mahasiswa membuka halaman CetakGo dan memilih layanan cetak atau jilid.",
    "Mahasiswa mengunggah PDF dan mengisi spesifikasi dokumen.",
    "Sistem menampilkan ringkasan pesanan dan estimasi biaya untuk diperiksa.",
    "Mahasiswa mengonfirmasi pesanan dan membayar lewat mekanisme yang akan dipilih.",
    "Admin meneruskan pesanan ke mitra fotokopi yang ditentukan.",
    "Mitra memeriksa spesifikasi, mencetak, menjilid, dan memperbarui status.",
    "Mahasiswa menerima pemberitahuan bahwa pesanan siap diambil.",
    "Mahasiswa mengambil hasil; pesanan selesai dan dokumen dihapus sesuai kebijakan retensi.",
]

LAYAR = [
    ("Beranda", "Deskripsi layanan, tombol buat pesanan, informasi alur",
     "Tidak menampilkan klaim layanan aktif sebelum sistem tersedia"),
    ("Form pesanan", "Unggah PDF, warna, ukuran, jumlah halaman, jenis jilid, jumlah salinan",
     "Peringatan agar pengguna hanya mengunggah dokumen yang diperlukan"),
    ("Konfirmasi", "Ringkasan file dan spesifikasi, estimasi harga, tombol konfirmasi",
     "Pelanggan memeriksa ulang untuk mengurangi salah spesifikasi"),
    ("Pelacakan", "Nomor pesanan dan status proses",
     "Tidak menampilkan isi dokumen pada halaman status"),
    ("Panel mitra", "Daftar pesanan aktif, detail spesifikasi, tombol ubah status",
     "Akses terbatas untuk mitra terkait"),
]

PENGUJIAN = [
    ("Kelengkapan formulir", "Coba kirim pesanan dengan kolom wajib kosong",
     "Sistem menolak dan menunjukkan kolom yang harus dilengkapi"),
    ("Akurasi spesifikasi", "Bandingkan ringkasan pesanan dengan instruksi cetak sintetis",
     "Spesifikasi tampil konsisten di sisi admin dan mitra"),
    ("Sinkronisasi status", "Ubah status dari akun mitra dan periksa tampilan pelanggan",
     "Status sesuai dan perubahan tercatat"),
    ("Hak akses", "Coba akses pesanan dari akun yang tidak berwenang", "Akses ditolak"),
    ("Penghapusan dokumen", "Uji kebijakan retensi menggunakan file sintetis",
     "Dokumen dihapus sesuai jadwal; log tersedia"),
    ("Pemulihan layanan", "Simulasikan gangguan dan lakukan pemulihan",
     "Target pemulihan 30 menit atau kurang; tidak ada duplikasi pesanan"),
]

STATUS_PEKERJAAN = [
    ("Website / front-end", "Purwarupa Streamlit tersedia (demo, data sintetis)", "purwarupa"),
    ("Database dan autentikasi", "Belum dibangun. Purwarupa memakai penyimpanan memori dan kode akses demo", "belum"),
    ("Integrasi pembayaran", "Belum dipilih. Langkah bayar di purwarupa hanya simulasi", "belum"),
    ("Panel admin dan mitra", "Purwarupa tersedia (kode akses demo)", "purwarupa"),
    ("Pengujian MVP dengan pengguna", "Belum dilakukan", "belum"),
    ("Pilot dengan mitra", "Belum dilakukan", "belum"),
]

# ------------------------------------------------------------------ demo
DEMO_PERAN = [
    ("Narator / pelanggan", "Ahmad Yusra Ihsanuddin",
     "Menjelaskan kebutuhan mahasiswa dan mengisi contoh pesanan sintetis"),
    ("Admin / sistem", "Bagas Perdhana Putra",
     "Menjelaskan ringkasan pesanan dan proses penerusan"),
    ("Mitra fotokopi", "Muhammad Rizki",
     "Menjelaskan pemeriksaan spesifikasi, proses cetak, dan perubahan status"),
    ("Pengarah demo", "Aditya Pasha",
     "Menjaga waktu, menjelaskan asumsi operasional, menjawab pertanyaan bisnis"),
]

DEMO_ALUR = [
    ("0:00-0:30", "Beranda dan Buat pesanan: pilih PDF contoh sintetis",
     "Misalnya mahasiswa perlu mencetak laporan dan menjilidnya. Ia ingin spesifikasi "
     "tercatat sebelum datang ke tempat fotokopi."),
    ("0:30-1:10", "Buat pesanan: pilih warna, ukuran, jumlah halaman, jilid",
     "Pelanggan memilih spesifikasi. Kolom wajib dirancang agar tidak ada detail penting "
     "yang terlewat."),
    ("1:10-1:40", "Ringkasan: periksa spesifikasi dan estimasi, lalu konfirmasi",
     "Sebelum dikirim, pelanggan memeriksa ulang ringkasan dan estimasi biaya."),
    ("1:40-2:20", "Panel admin teruskan ke mitra; Panel mitra periksa, proses, cetak, jilid",
     "Admin meneruskan pesanan. Mitra memeriksa kecocokan spesifikasi sebelum mencetak."),
    ("2:20-3:00", "Panel mitra tandai siap; Lacak pesanan; tandai selesai",
     "Pelanggan menerima status siap diambil. Dokumen hanya diakses untuk memenuhi "
     "pesanan dan dihapus sesuai kebijakan yang direncanakan."),
]

DEMO_PERALATAN = [
    "Laptop dan proyektor (atau dua perangkat: satu untuk pelanggan, satu untuk mitra).",
    "Purwarupa CetakGo berjalan lokal atau di Streamlit Community Cloud.",
    "PDF sintetis tanpa data pribadi (tersedia tombol PDF contoh di form pesanan).",
    "Rekaman layar atau tangkapan layar sebagai cadangan bila demo langsung gagal.",
    "Timer presentasi dan salinan slide dalam format PDF.",
]

DEMO_CHECKLIST = [
    "Semua contoh dokumen bersifat sintetis.",
    "Tidak ada data pribadi atau file pelanggan nyata di layar.",
    "Seluruh anggota memahami batas antara rancangan dan fitur yang benar-benar dibuat.",
    "Asumsi harga dan biaya disebut sebagai simulasi T14.",
    "Status MVP disebut jelas: purwarupa (bukan layanan aktif, belum diuji pengguna).",
    "Durasi demo tidak melebihi tiga menit.",
]

# ------------------------------------------------------------------ pilot
LANGKAH = [
    ("Bangun MVP", "Formulir, ringkasan, status, panel admin dan mitra."),
    ("Uji aman", "Gunakan dokumen sintetis; uji akses, retensi, backup, dan pemulihan."),
    ("Pilot 2 minggu", "Satu mitra; ukur waktu, kesalahan, keluhan, transaksi, dan limbah."),
    ("Evaluasi", "Lanjut, ubah, atau tunda berdasarkan bukti dan gerbang keputusan."),
]

TARGET_AWAL = [
    ("Pengguna utama",
     "Mahasiswa yang mencetak laporan, skripsi, dan dokumen persyaratan sidang."),
    ("Mitra utama", "Satu tempat fotokopi sebagai mitra awal pilot terbatas."),
    ("Target transaksi", "90 transaksi per bulan dalam asumsi perencanaan T14."),
]
