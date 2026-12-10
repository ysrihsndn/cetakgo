"""Tes alur end-to-end purwarupa CetakGo (tanpa browser).

Jalankan:  python tests/test_flow.py     atau     pytest -q
"""
import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

SCRIPT = f"""
import sys
sys.path.insert(0, r"{ROOT}")
import streamlit as st
from cetakgo.store import get_store
from views import layanan, proyek
st.session_state.setdefault("_pages", {{}})
v = st.session_state.get("_view", "beranda")
if st.session_state.get("_reset"):
    get_store().reset(); st.session_state["_reset"] = False
if st.session_state.get("_seed"):
    get_store().isi_contoh(); st.session_state["_seed"] = False
getattr(layanan if hasattr(layanan, v) else proyek, v)()
st.session_state["_probe"] = [(o["id"], o["status"], o["mitra"], o.get("file_bytes") is not None)
                              for o in get_store().orders]
"""


def jalankan(at, view):
    at.session_state["_view"] = view
    return at.run()


def test_semua_halaman_tanpa_error():
    at = AppTest.from_string(SCRIPT, default_timeout=60)
    at.session_state["_reset"] = True
    for v in ["beranda", "buat_pesanan", "lacak", "panel_mitra", "panel_admin", "masalah_bukti",
              "model_keuangan", "risiko_mitigasi", "rancangan_mvp", "skenario_demo",
              "tim_kontribusi", "rencana_pilot"]:
        jalankan(at, v)
        assert not at.exception, (v, [e.value for e in at.exception])


def test_alur_lengkap():
    at = AppTest.from_string(SCRIPT, default_timeout=60)
    at.session_state["_reset"] = True
    jalankan(at, "buat_pesanan")

    # validasi: kolom wajib kosong -> ditolak
    at.button[0].click().run()
    assert any("belum bisa dikirim" in e.value for e in at.error)

    # isi form
    at.text_input(key="f_nama").input("Tester").run()
    at.text_input(key="f_kontak").input("tester@example.com").run()
    at.radio(key="f_sumber").set_value("Pakai PDF contoh sintetis").run()
    at.selectbox(key="f_warna").select("Hitam putih").run()
    at.selectbox(key="f_ukuran").select("A4").run()
    at.selectbox(key="f_jilid").select("Jilid spiral").run()
    at.checkbox(key="f_ack").check().run()
    next(b for b in at.button if b.label == "Lanjut ke ringkasan").click().run()
    assert at.session_state["ord_step"] == "ringkasan", [e.value for e in at.error]
    # 12 hal x Rp500 + spiral 8000 = 14.000
    assert at.session_state["draft"]["halaman"] == 12

    next(b for b in at.button if b.label == "Konfirmasi pesanan").click().run()
    assert at.session_state["ord_step"] == "sukses"
    oid, pin = at.session_state["last_order"], at.session_state["last_pin"]
    assert oid == "CG-0001" and len(pin) == 4

    # lacak: kode salah ditolak, kode benar diterima
    at.session_state["l_id"], at.session_state["l_pin"] = oid, "xxxx"
    jalankan(at, "lacak")
    assert any("tidak cocok" in e.value for e in at.error)
    at.session_state["l_pin"] = pin
    jalankan(at, "lacak")
    assert not at.error and not at.exception

    # admin: kode salah ditolak
    jalankan(at, "panel_admin")
    at.text_input[0].input("salah").run()
    at.button[0].click().run()
    assert any("tidak cocok" in e.value for e in at.error)
    at.session_state["admin"] = True
    jalankan(at, "panel_admin")
    assert not at.exception


def test_hak_akses_mitra_dan_penghapusan_dokumen():
    at = AppTest.from_string(SCRIPT, default_timeout=60)
    at.session_state["_reset"] = True
    at.session_state["_seed"] = True
    at.session_state["mitra"] = "mitra-b"
    jalankan(at, "panel_mitra")
    assert not at.exception
    labels_b = [e.label for e in at.expander]
    assert any("CG-0003" in l for l in labels_b)
    assert not any("CG-0001" in l or "CG-0002" in l for l in labels_b), labels_b

    # mitra A menyelesaikan CG-0002 (siap): dokumen harus terhapus
    at.session_state["mitra"] = "mitra-a"
    at.run()
    labels_a = [e.label for e in at.expander]
    assert any("CG-0002" in l for l in labels_a) and not any("CG-0003" in l for l in labels_a)
    probe = {p[0]: p for p in at.session_state["_probe"]}
    assert probe["CG-0002"][3] is True
    next(b for b in at.button if b.key == "aksi_CG-0002").click().run()
    probe = {p[0]: p for p in at.session_state["_probe"]}
    assert probe["CG-0002"][1] == "selesai" and probe["CG-0002"][3] is False

    # CG-0003 (diterima) tidak bisa diproses tanpa centang pemeriksaan spesifikasi
    at.session_state["mitra"] = "mitra-b"
    at.run()
    tombol = next(b for b in at.button if b.key == "aksi_CG-0003")
    assert tombol.disabled
    at.checkbox(key="cek_CG-0003").check().run()
    next(b for b in at.button if b.key == "aksi_CG-0003").click().run()
    probe = {p[0]: p for p in at.session_state["_probe"]}
    assert probe["CG-0003"][1] == "diproses"


if __name__ == "__main__":
    test_semua_halaman_tanpa_error()
    test_alur_lengkap()
    test_hak_akses_mitra_dan_penghapusan_dokumen()
    print("OK: semua tes lulus")
