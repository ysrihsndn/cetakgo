"""Halaman layanan (purwarupa MVP): pelanggan, mitra, dan admin."""
from __future__ import annotations

import io

import pandas as pd
import streamlit as st

from cetakgo import content as C
from cetakgo.store import (AKSI_MITRA, JILID, KODE_ADMIN, KODE_MITRA, MITRA, STATUS_DESC,
                           STATUS_LABEL, TAMPIL_KODE_DEMO, UKURAN, WARNA, buat_pdf_sintetis,
                           fmt_waktu, get_store, hitung_biaya, rupiah)
from cetakgo.ui import (catatan, header, linimasa_html, pill, tiket_contoh,
                        tiket_html)

S = st.session_state


def _pindah(nama: str):
    st.switch_page(S["_pages"][nama])


def _mitra_nama(o: dict) -> str:
    return MITRA.get(o["mitra"], "Belum diteruskan") if o["mitra"] else "Belum diteruskan"


@st.cache_data(show_spinner=False)
def _pdf_contoh() -> bytes:
    return buat_pdf_sintetis(12, "Contoh Laporan Sintetis")


def _baca_pdf(data: bytes):
    """Kembalikan (jumlah_halaman | None, pesan_masalah | None)."""
    try:
        from pypdf import PdfReader

        r = PdfReader(io.BytesIO(data))
        if r.is_encrypted:
            return None, "PDF terkunci kata sandi, jumlah halaman tidak terbaca. Isi manual."
        return len(r.pages), None
    except Exception:
        return None, "Jumlah halaman tidak terbaca dari file ini. Isi manual."


# =================================================================== BERANDA
def beranda():
    kiri, kanan = st.columns([1.15, 1], gap="large")
    with kiri:
        st.markdown(pill("Purwarupa demo: data sintetis, bukan layanan aktif", "purwarupa"),
                    unsafe_allow_html=True)
        st.markdown("<div class='hero-judul'>Pesan cetak dan jilid dulu. "
                    "Ambil saat sudah siap.</div>", unsafe_allow_html=True)
        st.markdown(
            "<p class='hero-teks'>Unggah PDF, pilih spesifikasi, konfirmasi pesanan, lalu "
            "ambil hasilnya di fotokopi mitra. CetakGo dirancang untuk mengurangi antrean "
            "saat memesan dan salah spesifikasi. Dampaknya baru akan diukur pada pilot.</p>",
            unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        if c1.button("Buat pesanan", type="primary", width="stretch"):
            _pindah("buat")
        if c2.button("Lacak pesanan", width="stretch"):
            _pindah("lacak")
    with kanan:
        st.markdown(tiket_contoh(), unsafe_allow_html=True)
        st.caption("Contoh tampilan tiket pesanan di purwarupa.")

    st.subheader("Cara kerjanya")
    st.markdown(
        "<ol class='alur'>"
        "<li><b>Unggah</b><span>Pelanggan mengunggah PDF.</span></li>"
        "<li><b>Atur</b><span>Pilih warna, ukuran, halaman, jilid.</span></li>"
        "<li><b>Konfirmasi</b><span>Periksa ringkasan dan pembayaran.</span></li>"
        "<li><b>Cetak</b><span>Admin meneruskan ke mitra, mitra mencetak.</span></li>"
        "<li><b>Ambil</b><span>Status siap, pelanggan mengambil.</span></li>"
        "</ol>", unsafe_allow_html=True)

    st.subheader("Masalah yang ingin diselesaikan")
    cols = st.columns(3)
    for col, (judul, isi) in zip(cols, C.MASALAH):
        with col, st.container(border=True):
            st.markdown(f"**{judul}**")
            st.write(isi)

    st.subheader("Apa kata data wawancara")
    m1, m2, m3 = st.columns(3)
    m1.metric("Pernah antre lebih dari 10 menit", "20 dari 30", "66,7%", delta_color="off")
    m2.metric("Bersedia mencoba layanan web", "13 dari 30", "43,3%", delta_color="off")
    m3.metric("Tingkat akhir: pernah antre", "9 dari 10", "7 dari 10 bersedia mencoba",
              delta_color="off")
    st.caption("Sumber: wawancara 30 responden (Tugas 11, dirujuk di Tugas 14). Data ini "
               "menunjukkan kebutuhan dan minat awal, bukan transaksi atau kesediaan membayar.")

    st.subheader("Tiga peran di dalam sistem")
    cols = st.columns(3)
    for col, (peran, _, akses, fitur) in zip(cols, C.PERAN):
        with col, st.container(border=True):
            li = "".join(f"<li>{f}</li>" for f in fitur)
            st.markdown(f"<div class='kartu-peran'><h4>{peran}</h4>"
                        f"<span style='color:#44607C;font-size:.9rem'>{akses}</span>"
                        f"<ul>{li}</ul></div>", unsafe_allow_html=True)


# ============================================================== BUAT PESANAN
def _reset_form():
    for k in [k for k in S.keys() if k.startswith("f_")]:
        del S[k]
    S.pop("draft", None)
    S["ord_step"] = "form"


def buat_pesanan():
    store = get_store()
    header("Buat pesanan", "Isi spesifikasi dokumen. Semua kolom bertanda wajib harus terisi "
                           "sebelum pesanan bisa dikirim.")
    step = S.get("ord_step", "form")

    if step == "sukses":
        return _sukses(store)
    if step == "ringkasan" and S.get("draft"):
        return _ringkasan(store)

    catatan("<b>Hanya untuk demo.</b> Unggah dokumen sintetis tanpa nama, NIM, atau data "
            "pribadi lain. Isi dokumen disimpan di memori server dan dihapus saat pesanan "
            "ditandai selesai.", "peringatan")

    if store.kuota_penuh():
        st.error(f"Kuota pesanan aktif hari ini penuh ({store.kuota_aktif} pesanan). "
                 "Coba lagi setelah ada pesanan yang selesai.")
        return

    kiri, kanan = st.columns([1.5, 1], gap="large")
    with kiri:
        st.markdown("**Data pemesan**")
        st.text_input("Nama (wajib)", key="f_nama", placeholder="Nama panggilan sudah cukup")
        st.text_input("Kontak untuk pemberitahuan (wajib)", key="f_kontak",
                      placeholder="Nomor WhatsApp atau email",
                      help="Hanya dipakai untuk kebutuhan pesanan ini.")

        st.markdown("**Dokumen**")
        sumber = st.radio("Sumber dokumen", ["Unggah PDF", "Pakai PDF contoh sintetis"],
                          key="f_sumber", horizontal=True)
        file_bytes, file_nama, n_doc, masalah = None, None, None, None
        if sumber == "Unggah PDF":
            up = st.file_uploader("File PDF (wajib, maksimal 15 MB)", type=["pdf"], key="f_file")
            if up is not None:
                file_bytes, file_nama = up.getvalue(), up.name
        else:
            file_bytes, file_nama = _pdf_contoh(), "contoh_laporan_sintetis.pdf"
            st.caption("PDF contoh 12 halaman tanpa data pribadi, dibuat otomatis.")
        if file_bytes:
            n_doc, masalah = _baca_pdf(file_bytes)
            if n_doc:
                st.success(f"Terbaca {n_doc} halaman dari {file_nama}.")
            elif masalah:
                st.warning(masalah)

        st.markdown("**Spesifikasi cetak**")
        c1, c2 = st.columns(2)
        warna = c1.selectbox("Warna (wajib)", WARNA, index=None, key="f_warna",
                             placeholder="Pilih warna")
        ukuran = c2.selectbox("Ukuran kertas (wajib)", UKURAN, index=None, key="f_ukuran",
                              placeholder="Pilih ukuran")
        c3, c4 = st.columns(2)
        fkey = f"{file_nama}_{n_doc}"
        halaman = c3.number_input("Jumlah halaman yang dicetak", min_value=1,
                                  max_value=n_doc or 1000, value=n_doc or 1, step=1,
                                  key=f"f_halaman_{fkey}")
        salinan = c4.number_input("Jumlah salinan", min_value=1, max_value=50, value=1,
                                  step=1, key="f_salinan")
        jilid = st.selectbox("Jenis jilid (wajib)", JILID, index=None, key="f_jilid",
                             placeholder="Pilih jenis jilid")
        cat = st.text_area("Catatan untuk mitra (opsional)", key="f_catatan", max_chars=300,
                           placeholder="Contoh: halaman 3 dicetak berwarna")
        ack = st.checkbox("Saya menyatakan dokumen ini sintetis dan tidak memuat data pribadi.",
                          key="f_ack")

    with kanan, st.container(border=True):
        st.markdown("**Estimasi biaya**")
        if warna and ukuran and jilid:
            b = hitung_biaya(store.tarif, warna, ukuran, int(halaman), int(salinan), jilid)
            st.metric("Total estimasi", rupiah(b["total"]))
            st.write(f"Cetak: {rupiah(b['cetak'])}")
            st.write(f"Jilid: {rupiah(b['jilid'])}")
        else:
            st.write("Pilih warna, ukuran, dan jilid untuk melihat estimasi.")
        st.caption("Tarif contoh untuk purwarupa. Bukan penawaran mitra dan bukan harga final.")

    if st.button("Lanjut ke ringkasan", type="primary"):
        hilang = []
        if not S.get("f_nama", "").strip():
            hilang.append("Nama")
        if not S.get("f_kontak", "").strip():
            hilang.append("Kontak untuk pemberitahuan")
        if not file_bytes:
            hilang.append("File PDF")
        if not warna:
            hilang.append("Warna")
        if not ukuran:
            hilang.append("Ukuran kertas")
        if not jilid:
            hilang.append("Jenis jilid")
        if not ack:
            hilang.append("Pernyataan dokumen sintetis")
        if hilang:
            st.error("Pesanan belum bisa dikirim. Lengkapi dulu: " + ", ".join(hilang) + ".")
            return
        S["draft"] = {
            "nama": S["f_nama"].strip(), "kontak": S["f_kontak"].strip(),
            "file_nama": file_nama, "file_ukuran": len(file_bytes), "file_bytes": file_bytes,
            "halaman_dokumen": n_doc, "halaman": int(halaman), "warna": warna,
            "ukuran": ukuran, "salinan": int(salinan), "jilid": jilid,
            "catatan": (cat or "").strip(), "sintetis": True,
        }
        S["ord_step"] = "ringkasan"
        st.rerun()


def _ringkasan(store):
    d = S["draft"]
    b = hitung_biaya(store.tarif, d["warna"], d["ukuran"], d["halaman"], d["salinan"], d["jilid"])
    st.subheader("Periksa ringkasan pesanan")
    baris = [
        ("Nama", d["nama"]), ("Kontak", d["kontak"]),
        ("Dokumen", f"{d['file_nama']} ({d['file_ukuran'] / 1024:.0f} KB)"),
        ("Halaman dicetak", f"{d['halaman']}"
         + (f" dari {d['halaman_dokumen']}" if d["halaman_dokumen"] else "")),
        ("Salinan", d["salinan"]), ("Warna", d["warna"]), ("Ukuran", d["ukuran"]),
        ("Jilid", d["jilid"]), ("Catatan", d["catatan"] or "-"),
    ]
    kiri, kanan = st.columns([1.4, 1], gap="large")
    with kiri:
        st.table(pd.DataFrame([(k, str(v)) for k, v in baris], columns=["Item", "Isi"]).set_index("Item"))
    with kanan, st.container(border=True):
        st.metric("Total estimasi", rupiah(b["total"]))
        st.write(f"Cetak: {rupiah(b['cetak'])}")
        st.write(f"Jilid: {rupiah(b['jilid'])}")
        bayar = st.selectbox("Metode pembayaran (simulasi)",
                             ["QRIS (simulasi)", "Transfer bank (simulasi)",
                              "Bayar di tempat saat ambil (simulasi)"], key="f_bayar")
        st.caption("Integrasi pembayaran belum dipilih. Langkah ini hanya simulasi dan "
                   "tidak memproses uang.")
    c1, c2, _ = st.columns([1, 1, 2])
    if c1.button("Ubah pesanan", width="stretch"):
        S["ord_step"] = "form"
        st.rerun()
    if c2.button("Konfirmasi pesanan", type="primary", width="stretch"):
        data = {**d, "biaya": b, "bayar": bayar}
        order = store.buat(data)
        if order is None:
            st.error("Kuota pesanan aktif penuh. Pesanan belum dibuat.")
            return
        S["last_order"], S["last_pin"] = order["id"], order["pin"]
        S["ord_step"] = "sukses"
        st.rerun()


def _sukses(store):
    o = store.get(S.get("last_order", ""))
    if not o:
        st.info("Data pesanan tidak ditemukan. Mungkin data demo sudah direset.")
    else:
        st.success("Pesanan dikonfirmasi. Catat nomor pesanan dan kode ambil di bawah.")
        st.markdown(tiket_html(o, _mitra_nama(o)), unsafe_allow_html=True)
        st.write("Admin akan meneruskan pesanan ke mitra. Gunakan nomor pesanan dan kode "
                 "ambil untuk memantau status.")
    c1, c2, _ = st.columns([1, 1, 2])
    if c1.button("Lacak pesanan", type="primary", width="stretch"):
        _pindah("lacak")
    if c2.button("Buat pesanan lain", width="stretch"):
        _reset_form()
        st.rerun()


# ===================================================================== LACAK
def lacak():
    store = get_store()
    header("Lacak pesanan", "Masukkan nomor pesanan dan kode ambil dari tiket Anda.")
    S.setdefault("l_id", S.get("last_order", ""))
    S.setdefault("l_pin", S.get("last_pin", ""))
    c1, c2, c3 = st.columns([1.2, 1, 1])
    oid = c1.text_input("Nomor pesanan", key="l_id", placeholder="Contoh: CG-0001")
    pin = c2.text_input("Kode ambil (4 angka)", key="l_pin", max_chars=4, type="password")
    c3.markdown("<div style='height:1.9rem'></div>", unsafe_allow_html=True)
    if c3.button("Perbarui status", width="stretch"):
        st.rerun()

    if not (oid and pin):
        st.info("Isi nomor pesanan dan kode ambil untuk melihat status.")
        return
    o = store.cari(oid, pin)
    if o is None:
        st.error("Nomor pesanan atau kode ambil tidak cocok. Periksa penulisannya, "
                 "contoh nomor: CG-0001.")
        return

    kiri, kanan = st.columns([1, 1.3], gap="large")
    with kiri:
        st.markdown(tiket_html(o, _mitra_nama(o)), unsafe_allow_html=True)
    with kanan:
        st.markdown("**Status saat ini**")
        st.markdown(linimasa_html(o["status"]), unsafe_allow_html=True)
        st.write(f"**{STATUS_LABEL[o['status']]}.** {STATUS_DESC[o['status']]}")
        st.markdown("**Riwayat**")
        riwayat = pd.DataFrame([{"Waktu": fmt_waktu(r["waktu"]), "Catatan": r["catatan"]}
                                for r in o["riwayat"]])
        st.dataframe(riwayat, hide_index=True, width="stretch")
        st.caption("Halaman ini tidak menampilkan isi dokumen.")


# ================================================================ PANEL MITRA
def panel_mitra():
    store = get_store()
    header("Panel mitra", "Periksa spesifikasi, cetak, jilid, lalu perbarui status pesanan.")

    if not S.get("mitra"):
        catatan("Mitra hanya melihat pesanan yang diteruskan kepadanya. Autentikasi dua "
                "langkah (MFA) di rancangan belum diimplementasikan; purwarupa memakai "
                "kode akses sederhana.", "peringatan")
        with st.form("login_mitra"):
            kode = st.text_input("Kode akses mitra", type="password")
            masuk = st.form_submit_button("Masuk", type="primary")
        if masuk:
            if kode in KODE_MITRA:
                S["mitra"] = KODE_MITRA[kode]
                st.rerun()
            else:
                st.error("Kode akses tidak cocok. Periksa kembali kode dari admin.")
        if TAMPIL_KODE_DEMO:
            with st.expander("Kode akses untuk demo"):
                st.code("Mitra A: mitra-a-demo\nMitra B: mitra-b-demo")
        return

    kunci = S["mitra"]
    c1, c2 = st.columns([3, 1])
    c1.markdown(f"Masuk sebagai **{MITRA[kunci]}**")
    if c2.button("Keluar", width="stretch"):
        S.pop("mitra")
        st.rerun()

    milik = [o for o in store.orders if o["mitra"] == kunci]
    aktif = [o for o in milik if o["status"] != "selesai"]
    selesai = [o for o in milik if o["status"] == "selesai"]
    cols = st.columns(4)
    cols[0].metric("Pesanan aktif", len(aktif))
    cols[1].metric("Menunggu diproses", sum(o["status"] == "diterima" for o in aktif))
    cols[2].metric("Siap diambil", sum(o["status"] == "siap" for o in aktif))
    cols[3].metric("Selesai", len(selesai))

    if not aktif:
        st.info("Belum ada pesanan aktif untuk mitra ini. Admin perlu meneruskan pesanan "
                "lebih dulu.")
    for o in sorted(aktif, key=lambda x: x["dibuat"]):
        judul = f"{o['id']} - {STATUS_LABEL[o['status']]} - {o['halaman']} hlm x {o['salinan']}"
        with st.expander(judul, expanded=o["status"] == "diterima"):
            spes = pd.DataFrame([
                ("Dokumen", o["file_nama"]), ("Halaman", str(o["halaman"])),
                ("Salinan", str(o["salinan"])), ("Warna", o["warna"]), ("Ukuran", o["ukuran"]),
                ("Jilid", o["jilid"]), ("Catatan pelanggan", o["catatan"] or "-"),
                ("Pembayaran", o["bayar"]),
            ], columns=["Item", "Isi"]).set_index("Item")
            st.table(spes)
            if o.get("file_bytes") is not None:
                st.download_button("Unduh dokumen untuk dicetak", o["file_bytes"],
                                   file_name=o["file_nama"], mime="application/pdf",
                                   key=f"dl_{o['id']}")
            else:
                st.caption("Isi dokumen sudah dihapus atau tidak tersimpan.")

            sudah_periksa = True
            if o["status"] == "diterima":
                sudah_periksa = st.checkbox(
                    "Spesifikasi sudah saya periksa dan cocok dengan dokumen.",
                    key=f"cek_{o['id']}")
            if o["status"] in AKSI_MITRA:
                baru, teks = AKSI_MITRA[o["status"]]
                if st.button(teks, type="primary", key=f"aksi_{o['id']}",
                             disabled=not sudah_periksa):
                    store.ubah_status(o["id"], baru, MITRA[kunci])
                    st.rerun()
                if not sudah_periksa:
                    st.caption("Centang pemeriksaan spesifikasi sebelum memulai proses.")

            st.divider()
            a, b = st.columns([2, 1])
            n = a.number_input("Halaman cetak ulang atau terbuang", min_value=0, max_value=500,
                               value=0, key=f"ulang_{o['id']}")
            b.markdown("<div style='height:1.9rem'></div>", unsafe_allow_html=True)
            if b.button("Catat", key=f"catat_{o['id']}", width="stretch") and n > 0:
                store.catat_cetak_ulang(o["id"], int(n), MITRA[kunci])
                st.rerun()
            if o["cetak_ulang"]:
                st.caption(f"Tercatat {o['cetak_ulang']} halaman cetak ulang.")

    if selesai:
        with st.expander(f"Pesanan selesai ({len(selesai)})"):
            st.dataframe(pd.DataFrame([
                {"Nomor": o["id"], "Halaman": o["halaman"], "Salinan": o["salinan"],
                 "Jilid": o["jilid"], "Cetak ulang": o["cetak_ulang"]} for o in selesai
            ]), hide_index=True, width="stretch")


# ================================================================ PANEL ADMIN
def panel_admin():
    store = get_store()
    header("Panel admin", "Pantau antrean, teruskan pesanan ke mitra, dan lihat rekap.")

    if not S.get("admin"):
        catatan("Admin melihat metadata pesanan, bukan isi dokumen. MFA di rancangan belum "
                "diimplementasikan; purwarupa memakai kode akses sederhana.", "peringatan")
        with st.form("login_admin"):
            kode = st.text_input("Kode akses admin", type="password")
            masuk = st.form_submit_button("Masuk", type="primary")
        if masuk:
            if kode == KODE_ADMIN:
                S["admin"] = True
                st.rerun()
            else:
                st.error("Kode akses tidak cocok. Periksa kembali kode admin.")
        if TAMPIL_KODE_DEMO:
            with st.expander("Kode akses untuk demo"):
                st.code("Admin: admin-demo")
        return

    if st.button("Keluar"):
        S.pop("admin")
        st.rerun()

    orders = store.orders
    aktif = store.aktif()
    selesai = [o for o in orders if o["status"] == "selesai"]
    total_rp = sum(o["biaya"]["total"] for o in orders)
    menit = []
    for o in orders:
        t = next((r["waktu"] for r in o["riwayat"] if r["status"] == "siap"), None)
        if t:
            menit.append((t - o["dibuat"]).total_seconds() / 60)
    cols = st.columns(4)
    cols[0].metric("Total pesanan", len(orders))
    cols[1].metric("Aktif / kuota", f"{len(aktif)} / {store.kuota_aktif}")
    cols[2].metric("Nilai pesanan (simulasi)", rupiah(total_rp))
    cols[3].metric("Rata-rata sampai siap", f"{sum(menit) / len(menit):.1f} menit" if menit else "-")
    st.caption("Angka di atas berasal dari data demo di memori, bukan data pilot atau penjualan.")

    t1, t2, t3, t4 = st.tabs(["Antrean", "Teruskan ke mitra", "Pengaturan", "Log audit dan data demo"])

    with t1:
        if not orders:
            st.info("Belum ada pesanan. Buat pesanan di halaman pelanggan, atau isi data "
                    "contoh di tab Log audit dan data demo.")
        else:
            df = pd.DataFrame([{
                "Nomor": o["id"], "Status": STATUS_LABEL[o["status"]], "Mitra": _mitra_nama(o),
                "Halaman": o["halaman"], "Salinan": o["salinan"], "Jilid": o["jilid"],
                "Estimasi": rupiah(o["biaya"]["total"]), "Cetak ulang": o["cetak_ulang"],
                "Dibuat": fmt_waktu(o["dibuat"]),
            } for o in orders])
            st.dataframe(df, hide_index=True, width="stretch")
            st.download_button("Unduh rekap (CSV)", df.to_csv(index=False).encode("utf-8"),
                               file_name="rekap_pesanan_cetakgo_demo.csv", mime="text/csv")
            with st.expander("Bantu kendala pelanggan"):
                pilih = st.selectbox("Pilih pesanan", [o["id"] for o in orders], key="a_bantu")
                o = store.get(pilih)
                if o:
                    st.write(f"Nama: {o['nama']}  \nKontak: {o['kontak']}  \n"
                             f"Catatan pelanggan: {o['catatan'] or '-'}")
                    st.caption("Isi dokumen tidak ditampilkan kepada admin.")

    with t2:
        belum = [o for o in orders if o["mitra"] is None and o["status"] != "selesai"]
        if not belum:
            st.info("Tidak ada pesanan yang menunggu diteruskan.")
        else:
            pilih = st.selectbox("Pesanan", [o["id"] for o in belum], key="a_pilih")
            mitra = st.selectbox("Mitra tujuan", list(MITRA), format_func=MITRA.get, key="a_mitra")
            if st.button("Teruskan pesanan", type="primary"):
                store.teruskan(pilih, mitra)
                st.success(f"{pilih} diteruskan ke {MITRA[mitra]}.")
                st.rerun()

    with t3:
        st.markdown("**Kuota pesanan aktif**")
        store.kuota_aktif = int(st.number_input("Maksimum pesanan aktif sekaligus", 1, 200,
                                                store.kuota_aktif, key="a_kuota"))
        st.markdown("**Tarif contoh**")
        st.caption("Dipakai untuk estimasi biaya di purwarupa. Ganti setelah ada penawaran mitra.")
        c = st.columns(2)
        for k in WARNA:
            store.tarif["halaman"][k] = c[0].number_input(
                f"Cetak {k.lower()} per lembar A4 (Rp)", 0, 100000,
                int(store.tarif["halaman"][k]), step=100, key=f"t_h_{k}")
        for k in JILID[1:]:
            store.tarif["jilid"][k] = c[1].number_input(
                f"{k} per eksemplar (Rp)", 0, 500000,
                int(store.tarif["jilid"][k]), step=500, key=f"t_j_{k}")
        store.tarif["ukuran"]["A3"] = st.number_input(
            "Pengali harga ukuran A3", 1.0, 10.0, float(store.tarif["ukuran"]["A3"]),
            step=0.5, key="t_a3")

    with t4:
        if store.audit:
            st.dataframe(pd.DataFrame([{
                "Waktu": fmt_waktu(a["waktu"]), "Aktor": a["aktor"], "Pesanan": a["pesanan"],
                "Kejadian": a["kejadian"]} for a in reversed(store.audit)]),
                hide_index=True, width="stretch")
        else:
            st.info("Log audit masih kosong.")
        c1, c2 = st.columns(2)
        if c1.button("Isi 3 pesanan contoh (sintetis)", width="stretch"):
            store.isi_contoh()
            st.rerun()
        if c2.button("Hapus semua data demo", width="stretch"):
            store.reset()
            for k in ("last_order", "last_pin", "l_id", "l_pin"):
                S.pop(k, None)
            st.rerun()
