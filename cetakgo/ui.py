"""Gaya visual dan komponen kecil CetakGo.

Konsep desain: bahasa visual percetakan. Warna tinta CMYK, dan satu elemen yang
diingat: tiket pesanan dengan bayangan bergeser seperti cetakan yang tidak
sejajar (misregistration). Sisanya sengaja tenang.
"""
from __future__ import annotations

from html import escape

import streamlit as st

from .store import STATUS, STATUS_KEYS, STATUS_LABEL, fmt_waktu, rupiah

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Poppins:wght@600;700&display=swap');

:root{
  --navy:#0E2A47; --cyan:#00AEEF; --magenta:#E6007E; --yellow:#FFD400;
  --ink2:#44607C; --line:#D3DEE9; --paper:#F2F6FA; --blue:#0A74B8;
}
.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea,
.stApp button, .stApp [data-testid="stMarkdownContainer"], .stApp [data-testid="stCaptionContainer"]{
  font-family:'DM Sans', system-ui, -apple-system, 'Segoe UI', sans-serif;
}
.stApp h1, .stApp h2, .stApp h3, .stApp h4{
  font-family:'Poppins','DM Sans',system-ui,sans-serif !important;
  color:var(--navy); letter-spacing:-0.01em;
}
.stApp h1{font-weight:700; font-size:2.1rem; line-height:1.2}
.stApp h2{font-weight:700; font-size:1.45rem}
.stApp h3{font-weight:600; font-size:1.15rem}
.block-container{padding-top:3.4rem; max-width:1120px}

[data-testid="stSidebar"]{background:var(--paper); border-right:1px solid var(--line)}
.stButton>button, .stDownloadButton>button, .stFormSubmitButton>button{
  border-radius:10px; font-weight:600; min-height:2.6rem;
}
[data-testid="stMetric"]{
  border:1px solid var(--line); border-radius:10px; padding:.7rem .9rem; background:#fff;
}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:12px}

/* ---------- callout ---------- */
.catatan{
  border-left:4px solid var(--cyan); background:var(--paper);
  padding:.75rem 1rem; border-radius:0 10px 10px 0; color:var(--navy);
  font-size:.95rem; margin:.4rem 0 1rem;
}
.catatan.peringatan{border-left-color:var(--yellow); background:#FFF9DB}
.catatan.bahaya{border-left-color:var(--magenta); background:#FFF0F7}
.catatan b{font-weight:700}

/* ---------- pill ---------- */
.pill{
  display:inline-block; padding:.12rem .65rem; border-radius:999px;
  font-size:.82rem; font-weight:700; border:1.5px solid var(--navy); color:var(--navy);
  background:#fff; white-space:nowrap;
}
.pill.fakta{background:#E3F6EA; border-color:#1B7F45; color:#145C33}
.pill.simulasi{background:#FFF4CC; border-color:#B58900; color:#6B5200}
.pill.belum{background:#FDE6F1; border-color:var(--magenta); color:#9A0055}
.pill.rencana{background:#E7EEF9; border-color:#3A5FA8; color:#25427D}
.pill.purwarupa{background:#E1F4FC; border-color:var(--blue); color:#075485}

/* ---------- tiket (elemen utama) ---------- */
.tiket{
  position:relative; background:#fff; border:2px solid var(--navy); border-radius:14px;
  padding:1.1rem 1.25rem 1rem; max-width:400px;
  box-shadow:7px 7px 0 var(--cyan), 12px 12px 0 var(--magenta);
  margin:0 12px 14px 0;
}
.tiket .no{font-family:'DM Mono',ui-monospace,monospace; font-size:2rem; font-weight:500;
  color:var(--navy); line-height:1.1}
.tiket .kecil{font-size:.82rem; color:var(--ink2)}
.tiket hr{border:0; border-top:2px dashed #9FB3C8; margin:.85rem 0}
.tiket dl{margin:0; display:grid; grid-template-columns:7.2rem 1fr; gap:.3rem .6rem;
  font-family:'DM Mono',ui-monospace,monospace; font-size:.85rem; color:var(--navy)}
.tiket dt{color:var(--ink2)} .tiket dd{margin:0; word-break:break-word}
.tiket .kode{font-family:'DM Mono',monospace; font-size:1.25rem; letter-spacing:.2em;
  background:var(--yellow); padding:.05rem .5rem; border-radius:6px; font-weight:500}

/* ---------- linimasa status ---------- */
.langkah-status{display:flex; gap:.4rem; flex-wrap:wrap; margin:.6rem 0 1.1rem; padding:0; list-style:none}
.langkah-status li{
  flex:1 1 120px; min-width:110px; border:2px solid var(--line); border-radius:10px;
  padding:.55rem .65rem; font-size:.88rem; color:var(--ink2); background:#fff;
}
.langkah-status li b{display:block; font-size:.78rem; color:var(--ink2); font-weight:500}
.langkah-status li.selesai{border-color:var(--navy); background:var(--navy); color:#fff}
.langkah-status li.selesai b{color:#B9CCE0}
.langkah-status li.sekarang{border-color:var(--magenta); color:var(--navy); font-weight:700;
  box-shadow:3px 3px 0 var(--magenta)}

/* ---------- alur 5 langkah (beranda) ---------- */
.alur{display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:.7rem;
  list-style:none; padding:0; margin:.5rem 0 1rem; counter-reset:n}
.alur li{counter-increment:n; border-top:4px solid var(--cyan); background:var(--paper);
  padding:.7rem .8rem .8rem; border-radius:0 0 10px 10px}
.alur li::before{content:counter(n); font-family:'Poppins',sans-serif; font-weight:700;
  color:var(--magenta); font-size:1.4rem; display:block; line-height:1}
.alur li b{display:block; color:var(--navy); margin:.2rem 0 .1rem}
.alur li span{font-size:.88rem; color:var(--ink2)}

/* ---------- bar statistik ---------- */
.stat{margin:.9rem 0}
.stat .baris{display:flex; justify-content:space-between; gap:1rem; font-size:.95rem; color:var(--navy)}
.stat .baris b{font-family:'Poppins',sans-serif}
.stat .trek{height:14px; background:#E6EDF4; border-radius:7px; overflow:hidden; margin:.3rem 0}
.stat .isi{height:100%; background:var(--blue); border-radius:7px}
.stat .cat{font-size:.82rem; color:var(--ink2)}

/* ---------- hero ---------- */
.hero-judul{font-family:'Poppins',sans-serif; font-weight:700; font-size:2.5rem; line-height:1.12;
  color:var(--navy); letter-spacing:-0.02em; margin:.3rem 0 .8rem}
.hero-teks{font-size:1.08rem; color:var(--ink2); max-width:34rem; line-height:1.55}

.kartu-peran h4{margin:.1rem 0 .3rem}
.kartu-peran ul{margin:.3rem 0 0 1.1rem; padding:0; color:var(--ink2); font-size:.93rem}
</style>
"""


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


# ----------------------------------------------------------------- helpers
def header(judul: str, sub: str = "") -> None:
    st.title(judul)
    if sub:
        st.markdown(f"<p class='hero-teks' style='margin-top:-.4rem'>{escape(sub)}</p>",
                    unsafe_allow_html=True)


def catatan(teks: str, jenis: str = "") -> None:
    """jenis: '', 'peringatan', 'bahaya'. Teks boleh memuat <b>."""
    st.markdown(f"<div class='catatan {jenis}'>{teks}</div>", unsafe_allow_html=True)


def pill(teks: str, jenis: str = "") -> str:
    return f"<span class='pill {jenis}'>{escape(teks)}</span>"


STATUS_PILL = {
    "Fakta lapangan": "fakta", "Simulasi": "simulasi", "Belum diuji": "belum",
    "Rencana uji": "rencana",
}


def bar_stat(label: str, n: int, total: int, cat: str = "") -> None:
    pct = n / total * 100
    pct_id = f"{pct:.1f}".replace(".", ",")
    st.markdown(
        f"<div class='stat'><div class='baris'><span>{escape(label)}</span>"
        f"<b>{n} dari {total} ({pct_id}%)</b></div>"
        f"<div class='trek'><div class='isi' style='width:{pct:.1f}%'></div></div>"
        f"<div class='cat'>{escape(cat)}</div></div>",
        unsafe_allow_html=True,
    )


def tiket_html(o: dict, mitra_nama: str = "Belum diteruskan") -> str:
    spesifikasi = (f"{o['halaman']} hlm x {o['salinan']}, {o['warna']}, {o['ukuran']}, "
                   f"{o['jilid']}")
    return f"""
<div class='tiket'>
  <div class='kecil'>Nomor pesanan</div>
  <div class='no'>{escape(o['id'])}</div>
  <hr>
  <dl>
    <dt>Dokumen</dt><dd>{escape(o['file_nama'])}</dd>
    <dt>Spesifikasi</dt><dd>{escape(spesifikasi)}</dd>
    <dt>Mitra</dt><dd>{escape(mitra_nama)}</dd>
    <dt>Estimasi</dt><dd>{rupiah(o['biaya']['total'])} (simulasi)</dd>
    <dt>Status</dt><dd>{escape(STATUS_LABEL[o['status']])}</dd>
  </dl>
  <hr>
  <div class='kecil'>Kode ambil</div>
  <span class='kode'>{escape(o['pin'])}</span>
</div>"""


def tiket_contoh() -> str:
    """Tiket statis untuk beranda. Jelas ditandai sebagai contoh tampilan."""
    contoh = {
        "id": "CG-0042", "file_nama": "contoh_laporan.pdf", "halaman": 60, "salinan": 2,
        "warna": "Hitam putih", "ukuran": "A4", "jilid": "Jilid spiral",
        "status": "siap", "pin": "0000", "biaya": {"total": 76000},
    }
    return tiket_html(contoh, "Fotokopi Mitra A (demo)")


def linimasa_html(status: str) -> str:
    idx = STATUS_KEYS.index(status)
    items = []
    for i, (_, label, _) in enumerate(STATUS):
        cls = "selesai" if i < idx or (i == idx and status == "selesai") else (
            "sekarang" if i == idx else "")
        ket = "Tercapai" if cls == "selesai" else ("Tahap sekarang" if cls == "sekarang" else "Menunggu")
        items.append(f"<li class='{cls}'><b>{ket}</b>{escape(label)}</li>")
    return f"<ol class='langkah-status'>{''.join(items)}</ol>"


def waktu(dt) -> str:
    return fmt_waktu(dt)
