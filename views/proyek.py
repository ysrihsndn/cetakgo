"""Halaman dokumentasi proyek (portofolio P15 / UAS)."""
from __future__ import annotations

import math
from datetime import date

import pandas as pd
import streamlit as st

from cetakgo import content as C
from cetakgo.store import rupiah
from cetakgo.ui import STATUS_PILL, bar_stat, catatan, header, pill

S = st.session_state


def _sumber(teks: str = C.SUMBER_T14):
    st.caption(f"Sumber: {teks}")


# ================================================================ BUKTI
def masalah_bukti():
    header("Masalah dan bukti validasi",
           "Register bukti yang memisahkan data lapangan dari asumsi dan hal yang belum diuji.")

    st.subheader("Data wawancara")
    for v in C.VALIDASI:
        bar_stat(v["label"], v["n"], v["total"], v["catatan"])
    _sumber("wawancara 30 responden, Tugas 11 (dirujuk di Tugas 14).")

    st.subheader("Cara membaca hasilnya")
    st.write(C.INTERPRETASI)

    st.subheader("Register bukti")
    jenis = {"Fakta lapangan", "Simulasi", "Belum diuji", "Rencana uji"}
    pilih = st.multiselect("Saring berdasarkan status", sorted(jenis), default=sorted(jenis))
    for id_, klaim, metode, hasil, status in C.BUKTI:
        if status not in pilih:
            continue
        with st.container(border=True):
            a, b = st.columns([5, 1.3])
            a.markdown(f"**{id_}. {klaim}**")
            b.markdown(pill(status, STATUS_PILL[status]), unsafe_allow_html=True)
            st.markdown(f"**Metode dan sumber:** {metode}")
            st.markdown(f"**Hasil dan batas:** {hasil}")

    st.subheader("Rencana validasi lanjutan")
    st.dataframe(pd.DataFrame(C.RENCANA_VALIDASI, columns=[
        "Uji", "Sasaran / metode", "Indikator keberhasilan", "Bukti yang dikumpulkan"]),
        hide_index=True, width="stretch")

    st.subheader("Batasan dan etika data")
    catatan(C.ETIKA_DATA, "peringatan")


# ============================================================ KEUANGAN
def model_keuangan():
    header("Model bisnis dan simulasi keuangan",
           "Angka bawaan berasal dari asumsi simulasi Tugas 14. Ubah slider untuk menguji skenario.")
    catatan("<b>Simulasi, bukan hasil transaksi.</b> Harga, biaya, BEP, dan target volume "
            "adalah asumsi pembelajaran. Perbarui setelah ada penawaran mitra, biaya hosting, "
            "dan data pilot.", "peringatan")

    A = C.ASUMSI
    st.markdown("**Model:** CetakGo bertindak sebagai operator jasa cetak. Pelanggan membayar "
                "harga pesanan kepada CetakGo; biaya cetak dan jilid yang dibayarkan kepada "
                "mitra menjadi biaya variabel.")

    kiri, kanan = st.columns([1, 1.5], gap="large")
    with kiri:
        harga = st.slider("Harga rata-rata per pesanan (Rp)", 5_000, 60_000, A["harga"], 500)
        var = st.slider("Biaya variabel per pesanan (Rp)", 1_000, 60_000, A["variabel"], 500)
        tetap = st.slider("Biaya tetap per bulan (Rp)", 0, 1_000_000, A["tetap"], 10_000)
        target = st.slider("Target transaksi per bulan", 1, 300, A["target"], 1)
        if (harga, var, tetap, target) != tuple(A.values()):
            st.caption("Nilai berbeda dari asumsi T14.")

    margin = harga - var
    with kanan:
        c1, c2 = st.columns(2)
        c1.metric("Margin kontribusi", rupiah(margin))
        if margin > 0:
            bep = math.ceil(tetap / margin)
            c2.metric("BEP (transaksi per bulan)", bep)
            laba = target * margin - tetap
            c3, c4 = st.columns(2)
            c3.metric(f"Laba bulanan di {target} transaksi", rupiah(laba))
            c4.metric("Target dibanding BEP", f"{target / bep:.1f}".replace(".", ",") + " kali" if bep else "-")
            if target < bep:
                st.warning("Target volume masih di bawah BEP. Naikkan harga, turunkan biaya, "
                           "atau tinjau ulang target.")
            st.latex(rf"\text{{BEP}} = \frac{{{tetap:,}}}{{{margin:,}}} = {bep}\ \text{{transaksi/bulan}}"
                     .replace(",", "."))
            maks = max(target, bep) * 2
            xs = list(range(0, int(maks) + 1, max(1, int(maks) // 60)))
            df = pd.DataFrame({"Transaksi per bulan": xs,
                               "Laba atau rugi (Rp)": [x * margin - tetap for x in xs]})
            st.line_chart(df, x="Transaksi per bulan", y="Laba atau rugi (Rp)")
            st.caption("Garis memotong nol di titik BEP.")
        else:
            c2.metric("BEP", "Tidak tercapai")
            st.error("Margin kontribusi nol atau negatif: setiap pesanan menambah rugi. "
                     "Harga harus lebih tinggi dari biaya variabel.")
    _sumber()


# ============================================================== RISIKO
def risiko_mitigasi():
    header("Risiko dan mitigasi",
           "Enam risiko utama dari Tugas 14, dengan mitigasi yang direncanakan dan "
           "bagian yang sudah ditiru di purwarupa.")
    catatan("Skor risiko dan frekuensi kejadian di Tugas 14 adalah simulasi pembelajaran.")
    for id_, nama, mitigasi, purwarupa in C.RISIKO:
        with st.container(border=True):
            st.markdown(f"**{id_}. {nama}**")
            a, b = st.columns(2)
            a.markdown(f"**Mitigasi yang direncanakan**  \n{mitigasi}")
            b.markdown(f"**Di purwarupa**  \n{purwarupa}")
    _sumber()


# ================================================================== MVP
def rancangan_mvp():
    header("Rancangan MVP dan status pekerjaan",
           "Spesifikasi yang menjadi acuan purwarupa, beserta status yang jujur.")
    catatan("<b>Status:</b> purwarupa (Streamlit) dengan data sintetis. Ini bukan layanan "
            "aktif dan belum diuji dengan pengguna. Kontrol keamanan masih rancangan dan "
            "belum diuji.", "peringatan")

    st.subheader("Tujuan MVP")
    st.write(C.TUJUAN_MVP)

    st.subheader("Status pekerjaan")
    for komp, ket, jenis in C.STATUS_PEKERJAAN:
        a, b, c = st.columns([2, 4, 1.4])
        a.markdown(f"**{komp}**")
        b.write(ket)
        c.markdown(pill("Purwarupa" if jenis == "purwarupa" else "Belum", jenis),
                   unsafe_allow_html=True)

    st.subheader("Pengguna dan hak akses")
    st.dataframe(pd.DataFrame([(p, k, a) for p, k, a, _ in C.PERAN],
                              columns=["Peran", "Kebutuhan", "Akses rancangan"]),
                 hide_index=True, width="stretch")

    st.subheader("Fitur minimum")
    st.dataframe(pd.DataFrame(C.FITUR, columns=[
        "Fitur", "Perilaku yang diharapkan", "Kriteria penerimaan", "Status di purwarupa"]),
        hide_index=True, width="stretch")

    st.subheader("Alur penggunaan")
    for i, langkah in enumerate(C.ALUR, 1):
        st.markdown(f"{i}. {langkah}")

    st.subheader("Layar")
    st.dataframe(pd.DataFrame(C.LAYAR, columns=["Layar", "Elemen utama", "Catatan rancangan"]),
                 hide_index=True, width="stretch")

    st.subheader("Keamanan, privasi, dan etika")
    st.write("Dokumen mahasiswa dapat memuat nama, NIM, atau informasi pribadi. Rancangan T14 "
             "menetapkan akses minimum, tautan sementara, MFA untuk akun admin dan mitra, "
             "larangan memakai dokumen di luar tujuan pesanan, penghapusan isi dokumen 7 hari "
             "setelah selesai, dan penyimpanan metadata pesanan 90 hari. Seluruh kontrol masih "
             "harus diimplementasikan dan diuji. Halaman ini tidak menyatakan CetakGo telah "
             "patuh atau aman secara operasional.")

    st.subheader("Rencana pengujian sebelum pilot")
    st.dataframe(pd.DataFrame(C.PENGUJIAN, columns=["Pengujian", "Cara uji", "Kriteria / keluaran"]),
                 hide_index=True, width="stretch")


# ================================================================= DEMO
def skenario_demo():
    header("Skenario demo 3 menit",
           "Menunjukkan bagaimana CetakGo direncanakan menyederhanakan pemesanan dan "
           "mengurangi miskomunikasi spesifikasi.")
    catatan("Sebut statusnya dengan jelas: <b>purwarupa (prototipe Streamlit), bukan layanan "
            "aktif, belum diuji pengguna.</b> Gunakan hanya dokumen sintetis.", "peringatan")

    st.subheader("Pembagian peran")
    st.dataframe(pd.DataFrame(C.DEMO_PERAN, columns=["Peran", "Penanggung jawab", "Tugas dalam demo"]),
                 hide_index=True, width="stretch")

    st.subheader("Alur demo")
    st.dataframe(pd.DataFrame(C.DEMO_ALUR, columns=["Waktu", "Aksi di purwarupa", "Narasi"]),
                 hide_index=True, width="stretch")

    st.subheader("Peralatan")
    for x in C.DEMO_PERALATAN:
        st.markdown(f"- {x}")

    st.subheader("Jika demo mengalami kendala")
    st.write("Jelaskan kendalanya secara terbuka lalu pakai cadangan: rekaman layar atau "
             "tangkapan layar. Jika semua gagal, narator menjelaskan alur memakai tabel "
             "skenario di atas. Jika memakai dua perangkat, uji lebih dulu bahwa keduanya "
             "terhubung ke server yang sama.")

    st.subheader("Checklist sebelum tampil")
    for i, x in enumerate(C.DEMO_CHECKLIST):
        st.checkbox(x, key=f"demo_cek_{i}")


# ================================================================== TIM
def tim_kontribusi():
    header("Tim dan kontribusi",
           f"{C.KELOMPOK}, {C.MATKUL}. {C.KAMPUS}.")
    tampil_nim = st.toggle("Tampilkan NIM", value=False,
                           help="Biarkan mati jika aplikasi ini dipublikasikan ke internet.")
    cols = st.columns(2)
    for i, m in enumerate(C.TIM):
        with cols[i % 2], st.container(border=True):
            st.markdown(f"**{m['nama']}**")
            if tampil_nim:
                st.caption(f"NIM {m['nim']}")
            st.markdown(f"*{m['peran']}*")
            st.write(m["kontribusi"])
            st.caption(f"Porsi usulan: {m['porsi']}%")
    catatan("Porsi di atas adalah rancangan awal. Porsi akhir ditetapkan bersama berdasarkan "
            "logbook dan artefak kerja, bukan berdasarkan usulan ini.")

    st.subheader("Logbook kegiatan")
    st.write("Isi dengan pekerjaan yang benar-benar dilakukan. Tabel ini hanya tersimpan "
             "selama sesi, jadi unduh CSV sebelum menutup halaman.")
    awal = pd.DataFrame({"Tanggal": pd.Series([None] * 3, dtype="object"),
                         "Anggota": [None] * 3, "Aktivitas aktual": [""] * 3,
                         "Bukti / tautan": [""] * 3})
    awal["Tanggal"] = pd.to_datetime(awal["Tanggal"])
    editor = st.data_editor(
        awal, num_rows="dynamic", width="stretch", hide_index=True, key="logbook",
        column_config={
            "Tanggal": st.column_config.DateColumn("Tanggal", format="DD/MM/YYYY",
                                                   max_value=date(2030, 12, 31)),
            "Anggota": st.column_config.SelectboxColumn(
                "Anggota", options=[m["nama"] for m in C.TIM] + ["Semua anggota"]),
        })
    isi = editor.dropna(how="all")
    isi = isi[(isi["Aktivitas aktual"].fillna("") != "")]
    st.download_button("Unduh logbook (CSV)", isi.to_csv(index=False).encode("utf-8"),
                       file_name="logbook_kontribusi_cetakgo.csv", mime="text/csv",
                       disabled=isi.empty)


# ================================================================ PILOT
def rencana_pilot():
    header("Rencana pilot dan langkah berikutnya",
           "Langkah berikutnya bukan memperluas layanan, tetapi membangun, menguji, lalu "
           "pilot terbatas.")
    cols = st.columns(4)
    for i, (col, (judul, isi)) in enumerate(zip(cols, C.LANGKAH), 1):
        with col, st.container(border=True):
            st.markdown(f"**{i}. {judul}**")
            st.write(isi)

    st.subheader("Target awal")
    cols = st.columns(3)
    for col, (judul, isi) in zip(cols, C.TARGET_AWAL):
        with col, st.container(border=True):
            st.markdown(f"**{judul}**")
            st.write(isi)
    st.caption("Target pengguna dan transaksi adalah asumsi operasional, belum capaian.")

    st.subheader("Syarat melanjutkan")
    st.write("Keputusan Tugas 14: lanjut terbatas hanya jika gerbang kritis terpenuhi, "
             "termasuk keandalan dan privasi. Rincian keempat gerbang ada di laporan Tugas 14. "
             "Pilot dua minggu dengan satu mitra baru dijalankan setelah gerbang 1 dan 2 "
             "terpenuhi.")
    st.subheader("Pembeda yang masih perlu diuji")
    st.markdown("- Formulir terarah: warna, ukuran, halaman, dan jilid dalam satu alur.\n"
                "- Ringkasan pesanan: pelanggan memeriksa detail sebelum diteruskan.\n"
                "- Pelacakan status: pelanggan tahu tahap pesanan sampai siap diambil.")
    st.caption("Alternatif saat ini: datang langsung atau berkomunikasi dengan fotokopi lewat "
               "pesan. Keunggulan di atas masih proposisi yang harus diuji lewat uji kegunaan "
               "dan pilot.")
