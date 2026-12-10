"""CetakGo: purwarupa MVP + portofolio proyek (Kelompok 7, Kewirausahaan).

Jalankan:  streamlit run app.py
"""
from pathlib import Path

import streamlit as st
from PIL import Image

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"

st.set_page_config(
    page_title="CetakGo",
    page_icon=Image.open(ASSETS / "cetakgo-favicon-64.png"),
    layout="wide",
)

from cetakgo.ui import catatan, inject_css  # noqa: E402
from views import layanan, proyek  # noqa: E402

inject_css()
st.logo(str(ASSETS / "cetakgo-logo.png"), icon_image=str(ASSETS / "cetakgo-icon-512.png"),
        size="large")

PAGES = {
    "beranda": st.Page(layanan.beranda, title="Beranda", icon=":material/home:",
                       url_path="beranda", default=True),
    "buat": st.Page(layanan.buat_pesanan, title="Buat pesanan", icon=":material/upload_file:",
                    url_path="buat-pesanan"),
    "lacak": st.Page(layanan.lacak, title="Lacak pesanan", icon=":material/pin_drop:",
                     url_path="lacak-pesanan"),
    "mitra": st.Page(layanan.panel_mitra, title="Panel mitra", icon=":material/storefront:",
                     url_path="panel-mitra"),
    "admin": st.Page(layanan.panel_admin, title="Panel admin",
                     icon=":material/admin_panel_settings:", url_path="panel-admin"),
    "bukti": st.Page(proyek.masalah_bukti, title="Masalah dan bukti", icon=":material/fact_check:",
                     url_path="masalah-bukti"),
    "keuangan": st.Page(proyek.model_keuangan, title="Model bisnis dan BEP",
                        icon=":material/calculate:", url_path="model-bisnis"),
    "risiko": st.Page(proyek.risiko_mitigasi, title="Risiko dan mitigasi",
                      icon=":material/shield:", url_path="risiko"),
    "mvp": st.Page(proyek.rancangan_mvp, title="Rancangan MVP dan status",
                   icon=":material/construction:", url_path="rancangan-mvp"),
    "demo": st.Page(proyek.skenario_demo, title="Skenario demo", icon=":material/slideshow:",
                    url_path="skenario-demo"),
    "tim": st.Page(proyek.tim_kontribusi, title="Tim dan kontribusi", icon=":material/groups:",
                   url_path="tim"),
    "pilot": st.Page(proyek.rencana_pilot, title="Rencana pilot", icon=":material/flag:",
                     url_path="rencana-pilot"),
}
st.session_state["_pages"] = PAGES

pg = st.navigation({
    "Layanan (purwarupa)": [PAGES[k] for k in ("beranda", "buat", "lacak", "mitra", "admin")],
    "Dokumentasi proyek": [PAGES[k] for k in ("bukti", "keuangan", "risiko", "mvp", "demo",
                                              "tim", "pilot")],
})

with st.sidebar:
    catatan("<b>Status: purwarupa.</b> Data sintetis, disimpan di memori. Bukan layanan "
            "aktif dan belum diuji pengguna. Angka keuangan adalah simulasi.", "peringatan")
    st.caption("Kelompok 7, Kewirausahaan. S1 Sistem Komputer, Universitas Sriwijaya.")

pg.run()
