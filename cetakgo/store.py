"""Penyimpanan data purwarupa CetakGo.

Data disimpan di MEMORI server (bukan database). Artinya semua pesanan hilang saat
aplikasi dimulai ulang. Ini disengaja: purwarupa hanya untuk demo dengan dokumen
sintetis. Database dan autentikasi sungguhan masih belum dibangun.
"""
from __future__ import annotations

import copy
import os
import secrets
import threading
from datetime import datetime, timedelta, timezone

import streamlit as st

WIB = timezone(timedelta(hours=7))

# ------------------------------------------------------------------ status
STATUS = [
    ("diterima", "Pesanan diterima", "Pesanan masuk dan menunggu pemeriksaan mitra."),
    ("diproses", "Sedang diproses", "Mitra sudah memeriksa spesifikasi dan menyiapkan cetak."),
    ("dicetak", "Dicetak / dijilid", "Dokumen sedang dicetak dan dijilid."),
    ("siap", "Siap diambil", "Pesanan siap. Tunjukkan nomor pesanan dan kode ambil."),
    ("selesai", "Selesai", "Pesanan sudah diambil."),
]
STATUS_KEYS = [s[0] for s in STATUS]
STATUS_LABEL = {k: label for k, label, _ in STATUS}
STATUS_DESC = {k: desc for k, _, desc in STATUS}

# aksi mitra: status sekarang -> (status berikutnya, teks tombol)
AKSI_MITRA = {
    "diterima": ("diproses", "Mulai proses"),
    "diproses": ("dicetak", "Tandai dicetak / dijilid"),
    "dicetak": ("siap", "Tandai siap diambil"),
    "siap": ("selesai", "Tandai selesai (sudah diambil)"),
}

# ----------------------------------------------------------- pilihan form
WARNA = ["Hitam putih", "Berwarna"]
UKURAN = ["A4", "F4 (Folio)", "A3"]
JILID = ["Tanpa jilid", "Jilid lakban", "Jilid spiral", "Soft cover"]

# TARIF CONTOH untuk purwarupa. BUKAN penawaran mitra dan bukan angka T14.
# (T14 hanya menyebut rata-rata Rp20.000 per pesanan.) Admin bisa mengubahnya.
TARIF_DEFAULT = {
    "halaman": {"Hitam putih": 500, "Berwarna": 1500},        # Rp per lembar A4
    "ukuran": {"A4": 1.0, "F4 (Folio)": 1.0, "A3": 2.0},     # pengali harga
    "jilid": {"Tanpa jilid": 0, "Jilid lakban": 3000,         # Rp per eksemplar
              "Jilid spiral": 8000, "Soft cover": 15000},
}

MITRA = {
    "mitra-a": "Fotokopi Mitra A (demo)",
    "mitra-b": "Fotokopi Mitra B (demo)",
}

# Kode akses DEMO. Ganti lewat variabel lingkungan bila aplikasi dipublikasikan.
# MFA yang direncanakan di T14 belum diimplementasikan.
KODE_ADMIN = os.getenv("CETAKGO_KODE_ADMIN", "admin-demo")
KODE_MITRA = {
    os.getenv("CETAKGO_KODE_MITRA_A", "mitra-a-demo"): "mitra-a",
    os.getenv("CETAKGO_KODE_MITRA_B", "mitra-b-demo"): "mitra-b",
}
TAMPIL_KODE_DEMO = not any(k.startswith("CETAKGO_KODE_") for k in os.environ)


def sekarang() -> datetime:
    return datetime.now(WIB)


def rupiah(n: float) -> str:
    return "Rp" + f"{int(round(n)):,}".replace(",", ".")


def fmt_waktu(dt: datetime) -> str:
    return dt.strftime("%d/%m/%Y %H:%M")


def hitung_biaya(tarif, warna, ukuran, halaman, salinan, jilid) -> dict:
    per_lembar = tarif["halaman"][warna] * tarif["ukuran"][ukuran]
    cetak = per_lembar * halaman * salinan
    jilid_total = tarif["jilid"][jilid] * salinan
    return {
        "per_lembar": per_lembar,
        "cetak": cetak,
        "jilid": jilid_total,
        "total": cetak + jilid_total,
    }


def buat_pdf_sintetis(halaman: int = 12, judul: str = "Contoh Laporan Sintetis") -> bytes:
    """PDF contoh tanpa data pribadi, untuk demo."""
    from fpdf import FPDF

    pdf = FPDF(format="A4")
    pdf.set_auto_page_break(False)
    for i in range(1, halaman + 1):
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 20)
        pdf.set_xy(20, 30)
        pdf.cell(0, 12, judul, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 11)
        pdf.set_x(20)
        pdf.multi_cell(
            170, 7,
            "DOKUMEN SINTETIS untuk demo CetakGo. Isi halaman ini tidak memuat nama, "
            "NIM, atau data pribadi apa pun.\n\n"
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod "
            "tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim "
            "veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea "
            "commodo consequat.",
        )
        pdf.set_font("Helvetica", "", 9)
        pdf.set_xy(20, 270)
        pdf.cell(0, 6, f"Halaman {i} dari {halaman}")
    return bytes(pdf.output())


# ------------------------------------------------------------------- store
class Store:
    def __init__(self):
        self.lock = threading.RLock()
        self.reset()

    def reset(self):
        with self.lock:
            self.orders: list[dict] = []
            self.audit: list[dict] = []
            self.counter = 0
            self.tarif = copy.deepcopy(TARIF_DEFAULT)
            self.kuota_aktif = 15

    # -- util
    def log(self, aktor: str, order_id: str, kejadian: str):
        self.audit.append({"waktu": sekarang(), "aktor": aktor,
                           "pesanan": order_id, "kejadian": kejadian})

    def aktif(self) -> list[dict]:
        return [o for o in self.orders if o["status"] != "selesai"]

    def kuota_penuh(self) -> bool:
        return len(self.aktif()) >= self.kuota_aktif

    def get(self, order_id: str) -> dict | None:
        for o in self.orders:
            if o["id"] == order_id:
                return o
        return None

    # -- pelanggan
    def buat(self, data: dict) -> dict | None:
        with self.lock:
            if self.kuota_penuh():
                return None
            self.counter += 1
            oid = f"CG-{self.counter:04d}"
            now = sekarang()
            order = {
                **data,
                "id": oid,
                "pin": f"{secrets.randbelow(10000):04d}",
                "status": "diterima",
                "mitra": None,
                "cetak_ulang": 0,
                "dibuat": now,
                "riwayat": [{"waktu": now, "status": "diterima",
                             "catatan": "Pesanan dikonfirmasi pelanggan"}],
            }
            self.orders.append(order)
            self.log("pelanggan", oid, "Pesanan dibuat")
            return order

    def cari(self, order_id: str, pin: str) -> dict | None:
        o = self.get(order_id.strip().upper())
        if o and secrets.compare_digest(o["pin"], pin.strip()):
            return o
        return None

    # -- admin
    def teruskan(self, order_id: str, mitra: str, aktor="admin"):
        with self.lock:
            o = self.get(order_id)
            if not o:
                return
            o["mitra"] = mitra
            o["riwayat"].append({"waktu": sekarang(), "status": o["status"],
                                 "catatan": "Diteruskan ke mitra"})
            self.log(aktor, order_id, f"Diteruskan ke {MITRA[mitra]}")

    # -- mitra
    def ubah_status(self, order_id: str, status_baru: str, aktor: str, catatan=""):
        with self.lock:
            o = self.get(order_id)
            if not o:
                return
            o["status"] = status_baru
            o["riwayat"].append({"waktu": sekarang(), "status": status_baru,
                                 "catatan": catatan or STATUS_LABEL[status_baru]})
            self.log(aktor, order_id, f"Status menjadi: {STATUS_LABEL[status_baru]}")
            if status_baru == "selesai" and o.get("file_bytes") is not None:
                o["file_bytes"] = None  # simulasi penghapusan isi dokumen
                self.log("sistem", order_id, "Isi dokumen dihapus (kebijakan retensi)")

    def catat_cetak_ulang(self, order_id: str, halaman: int, aktor: str):
        with self.lock:
            o = self.get(order_id)
            if o and halaman > 0:
                o["cetak_ulang"] += halaman
                self.log(aktor, order_id, f"Cetak ulang dicatat: {halaman} halaman")

    # -- data contoh
    def isi_contoh(self):
        with self.lock:
            contoh = [
                ("Contoh Pelanggan 1", "08xx-contoh-1", "laporan_kp_sintetis.pdf", 40,
                 "Hitam putih", "A4", 1, "Jilid spiral", "mitra-a", "diproses"),
                ("Contoh Pelanggan 2", "contoh2@example.com", "draft_skripsi_sintetis.pdf", 90,
                 "Hitam putih", "A4", 2, "Soft cover", "mitra-a", "siap"),
                ("Contoh Pelanggan 3", "08xx-contoh-3", "poster_sintetis.pdf", 2,
                 "Berwarna", "A3", 1, "Tanpa jilid", "mitra-b", "diterima"),
            ]
            for nama, kontak, f, hal, warna, ukr, sal, jld, mitra, status in contoh:
                data = {
                    "nama": nama, "kontak": kontak, "file_nama": f, "file_ukuran": 0,
                    "halaman_dokumen": hal, "halaman": hal, "warna": warna, "ukuran": ukr,
                    "salinan": sal, "jilid": jld, "catatan": "",
                    "bayar": "Simulasi (data contoh)", "sintetis": True,
                    "file_bytes": buat_pdf_sintetis(min(hal, 6), f),
                }
                data["biaya"] = hitung_biaya(self.tarif, warna, ukr, hal, sal, jld)
                o = self.buat(data)
                if not o:
                    break
                self.teruskan(o["id"], mitra, "admin")
                idx = STATUS_KEYS.index(status)
                for k in STATUS_KEYS[1:idx + 1]:
                    self.ubah_status(o["id"], k, mitra)


@st.cache_resource
def get_store() -> Store:
    """Satu Store dipakai bersama semua sesi browser (agar demo dua perangkat jalan)."""
    return Store()
