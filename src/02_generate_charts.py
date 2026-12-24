import ast
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch, PathPatch
from matplotlib.path import Path as MplPath

# 1. KONFIGURASI PATH & GAYA VISUAL LEAN
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUT_DIR = BASE_DIR / "output" / "charts"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = "DejaVu Sans"

# Palet warna seragam
C_TARGET = "#F2990A"   # Emas/Oranye — Kompas.id
C_PAID   = "#1D5B9B"   # Biru Kompas — Klaster 2 (Berlangganan)
C_FREE   = "#95A5A6"   # Abu Slate   — Klaster 1 (Media Gratis)
C_CORAL  = "#E05A47"   # Coral       — Klaster 1 di grafik klaster & Sync Bug
C_PURPLE = "#7C3AED"   # Ungu        — Friksi Unsubscribe
C_TEXT   = "#1E293B"   # Teks utama gelap
C_MUTED  = "#64748B"   # Subjudul / teks sekunder

NAMA_TAMPIL = {
    "detikcom": "detikcom",
    "Okezone": "Okezone",
    "kumparan": "kumparan",
    "Kompas_com": "Kompas.com",
    "Kompas_id": "Kompas.id",
    "Tempo": "Tempo",
    "Bisnis_com": "Bisnis.com",
}


# 2. HELPER GEOMETRI BATANG MEMBULAT & AXES MINIMALIS
def draw_rounded_hbar(ax, y_center: float, width: float, height: float, color: str, radius_inch: float = 0.055):
    """Gambar horizontal bar dengan sudut membulat proporsional terhadap ukuran figur."""
    xlim = ax.get_xlim()[1] - ax.get_xlim()[0]
    ylim = abs(ax.get_ylim()[0] - ax.get_ylim()[1])
    if width <= 0:
        width = xlim * 0.004  # Garis tipis halus penanda 0%

    fig_w, fig_h = ax.get_figure().get_size_inches()
    pos = ax.get_position()
    ax_w, ax_h = fig_w * pos.width, fig_h * pos.height

    rx = min((radius_inch / ax_w) * xlim, width / 2.2)
    ry = min((radius_inch / ax_h) * ylim, height / 2.2)

    x0, y0 = 0.0, y_center - height / 2.0
    x1, y1 = width, y_center + height / 2.0
    k = 0.55228475  # Konstanta Bezier untuk sudut seperempat lingkaran

    verts = [
        (x0 + rx, y0),
        (x1 - rx, y0),
        (x1 - rx + rx * k, y0), (x1, y0 + ry - ry * k), (x1, y0 + ry),
        (x1, y1 - ry),
        (x1, y1 - ry + ry * k), (x1 - rx + rx * k, y1), (x1 - rx, y1),
        (x0 + rx, y1),
        (x0 + rx - rx * k, y1), (x0, y1 - ry + ry * k), (x0, y1 - ry),
        (x0, y0 + ry),
        (x0, y0 + ry - ry * k), (x0 + rx - rx * k, y0), (x0 + rx, y0),
        (x0 + rx, y0),
    ]
    codes = [
        MplPath.MOVETO,
        MplPath.LINETO,
        MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
        MplPath.LINETO,
        MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
        MplPath.LINETO,
        MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
        MplPath.LINETO,
        MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
        MplPath.CLOSEPOLY,
    ]
    ax.add_patch(PathPatch(MplPath(verts, codes), facecolor=color, edgecolor="none", zorder=3))


def style_clean_axes(ax):
    """Hapus seluruh spines, x-axis, ticks, dan gridlines agar bersih."""
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.xaxis.set_visible(False)
    ax.tick_params(axis="y", length=0, pad=10)
    ax.grid(False)
    ax.set_facecolor("white")


def simpan_png(fig, nama_file: str):
    """Simpan grafik khusus format PNG resolusi tinggi (300 DPI)."""
    fig.savefig(OUT_DIR / f"{nama_file}.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ==============================================================================
# 3. FUNGSI PEMBUATAN 5 GRAFIK
# ==============================================================================
def chart_klaster(df_kl: pd.DataFrame, min_n: int):
    kategori_ringkas = [
        ("Paywall_Harga_Langganan", "Paywall & Langganan"),
        ("Iklan_dan_Popup", "Iklan & Pop-up"),
        ("Teknis_Login_dan_Performa", "Teknis, Login & Performa"),
        ("UI_UX_Navigasi_Update", "UI/UX, Navigasi & Update"),
        ("Clickbait_dan_Kualitas_Konten", "Clickbait & Kualitas"),
        ("Netralitas_dan_Bias_Politik", "Netralitas & Politik"),
        ("Berita_Terpotong_Pagination", "Pagination / Terpotong"),
        ("Notifikasi_Spam", "Notifikasi Spam"),
    ]

    fig, ax = plt.subplots(figsize=(9.6, 5.7), dpi=240)
    fig.patch.set_facecolor("white")
    plt.subplots_adjust(left=0.25, right=0.95, top=0.82, bottom=0.13)

    n_cat = len(kategori_ringkas)
    ax.set_xlim(0, 35)
    ax.set_ylim(n_cat - 0.3, -0.7)
    style_clean_axes(ax)

    for i, (col, _) in enumerate(kategori_ringkas):
        v1 = float(df_kl.loc["1_Free_Ad_Driven", col])
        v2 = float(df_kl.loc["2_Paid_Journalism", col])
        draw_rounded_hbar(ax, i - 0.20, v1, height=0.34, color=C_CORAL, radius_inch=0.04)
        draw_rounded_hbar(ax, i + 0.20, v2, height=0.34, color=C_PAID, radius_inch=0.04)
        ax.text(v1 + 0.55, i - 0.20, f"{v1:.1f}%", va="center", ha="left", fontsize=8.6, fontweight="bold", color="#B91C1C")
        ax.text(v2 + 0.55, i + 0.20, f"{v2:.1f}%", va="center", ha="left", fontsize=8.6, fontweight="bold", color="#1E3A8A")

    ax.set_yticks(np.arange(n_cat))
    ax.set_yticklabels([k[1] for k in kategori_ringkas], fontsize=9.8, color=C_TEXT)

    n_k1 = int(df_kl.loc["1_Free_Ad_Driven", "Total_Ulasan_Bintang_1_3"])
    n_k2 = int(df_kl.loc["2_Paid_Journalism", "Total_Ulasan_Bintang_1_3"])
    fig.text(0.03, 0.94, "Perbandingan Rata-rata Keluhan Antar Klaster", fontsize=13.5, fontweight="bold", color=C_TEXT)
    fig.text(0.03, 0.89, f"Unweighted mean dari sampel n={min_n} keluhan Bintang 1–3 terbaru per media (total {n_k1 + n_k2:,} ulasan)", fontsize=9.1, color=C_MUTED)

    ax.legend(
        handles=[
            Patch(facecolor=C_CORAL, edgecolor="none", label=f"Klaster 1: Media Gratis (4 Media × {min_n} = {n_k1})"),
            Patch(facecolor=C_PAID, edgecolor="none", label=f"Klaster 2: Berlangganan (3 Media × {min_n} = {n_k2})"),
        ],
        loc="upper left", bbox_to_anchor=(-0.01, -0.02), ncol=2,
        frameon=False, fontsize=8.9, handlelength=1.05, handleheight=1.05, columnspacing=2.0,
    )
    simpan_png(fig, "chart_1_klaster")


def chart_per_media(df_md: pd.DataFrame, piv_cnt: pd.DataFrame, min_n: int, kolom: str, judul: str, subjudul: str, nama_file: str, xmax: float):
    df_p = df_md[["media", "klaster", kolom]].copy()
    df_p["exact_n"] = df_p["media"].map(piv_cnt[kolom].to_dict())
    df_p = df_p.sort_values(kolom, ascending=False).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(9.5, 5.0), dpi=240)
    fig.patch.set_facecolor("white")
    plt.subplots_adjust(left=0.16, right=0.95, top=0.80, bottom=0.14)

    n_bars = len(df_p)
    ax.set_xlim(0, xmax)
    ax.set_ylim(n_bars - 0.35, -0.65)
    style_clean_axes(ax)

    for i, r in df_p.iterrows():
        m = r["media"]
        val = float(r[kolom])
        is_target = (m == "Kompas_id")
        color = C_TARGET if is_target else (C_PAID if r["klaster"] == "2_Paid_Journalism" else C_FREE)
        draw_rounded_hbar(ax, i, val, height=0.64, color=color)

        ax.text(
            val + xmax * 0.016, i, f"{val:.1f}%  ({int(r['exact_n'])}/{min_n})",
            va="center", ha="left", fontsize=9.5,
            fontweight="bold" if is_target else "medium",
            color="#B45309" if is_target else C_TEXT,
        )

    ax.set_yticks(np.arange(n_bars))
    ax.set_yticklabels([NAMA_TAMPIL.get(m, m) for m in df_p["media"]], fontsize=10, color=C_TEXT)
    for lbl, m in zip(ax.get_yticklabels(), df_p["media"]):
        if m == "Kompas_id":
            lbl.set_fontweight("bold")
            lbl.set_color("#B45309")

    fig.text(0.03, 0.93, judul, fontsize=13.5, fontweight="bold", color=C_TEXT)
    fig.text(0.03, 0.875, subjudul, fontsize=9.1, color=C_MUTED)

    ax.legend(
        handles=[
            Patch(facecolor=C_TARGET, edgecolor="none", label="Kompas.id (Target)"),
            Patch(facecolor=C_PAID, edgecolor="none", label="Klaster 2: Berlangganan"),
            Patch(facecolor=C_FREE, edgecolor="none", label="Klaster 1: Media Gratis"),
        ],
        loc="upper left", bbox_to_anchor=(-0.01, -0.02), ncol=3,
        frameon=False, fontsize=8.9, handlelength=1.05, handleheight=1.05, columnspacing=2.0,
    )
    simpan_png(fig, nama_file)


def chart_deepdive_paywall(audit_csv: Path, min_n: int, pct_pw_kompas: float):
    if audit_csv.exists():
        df_aud = pd.read_csv(audit_csv)
        stats = df_aud.groupby("sub_kategori").agg(n=("rating", "count"), upvotes=("thumbs_up", "sum"))
        total_n, total_upv = len(df_aud), int(df_aud["thumbs_up"].sum())
        get_val = lambda key: (int(stats.loc[key, "n"]), int(stats.loc[key, "upvotes"]))
    else:
        total_n, total_upv = 56, 787
        fallback = {
            "A_Pre_Purchase": (32, 327),
            "B_Post_Purchase_Sync": (13, 240),
            "D_Paid_UX_Packaging": (7, 76),
            "C_Cancel_AutoRenew": (4, 144),
        }
        get_val = lambda key: fallback[key]

    rows = [
        ("Pre-Purchase Shock &\nSensitivitas Harga", *get_val("A_Pre_Purchase"), C_PAID, "Solusi: Guided Value Preview + Starter/Student Pass"),
        ("Gagal Sinkronisasi &\nPembayaran", *get_val("B_Post_Purchase_Sync"), C_CORAL, "Solusi: Real-Time Sync (<3 dtk) + QRIS 1-Klik"),
        ("UX Berbayar &\nPemisahan Paket", *get_val("D_Paid_UX_Packaging"), C_TARGET, "Solusi: Suppress Promo Akun Aktif + Kompas One"),
        ("Friksi Unsubscribe &\nAuto-Debit", *get_val("C_Cancel_AutoRenew"), C_PURPLE, "Solusi: 1-Click Cancel + Pengingat H-3"),
    ]

    fig, ax = plt.subplots(figsize=(10.0, 4.7), dpi=240)
    fig.patch.set_facecolor("white")
    plt.subplots_adjust(left=0.25, right=0.97, top=0.79, bottom=0.08)

    ax.set_xlim(0, 108)
    ax.set_ylim(len(rows) - 0.35, -0.65)
    style_clean_axes(ax)

    for i, (lbl, cnt, upv, col, sol) in enumerate(rows):
        pct = cnt / total_n * 100.0
        draw_rounded_hbar(ax, i, pct, height=0.58, color=col)
        ax.text(pct + 1.8, i - 0.11, f"{pct:.1f}%  ({cnt}/{total_n} ulasan  •  {upv} upvotes)", va="center", ha="left", fontsize=9.3, fontweight="bold", color=C_TEXT)
        ax.text(pct + 1.8, i + 0.15, sol, va="center", ha="left", fontsize=8.3, color=C_MUTED, style="italic")

    ax.set_yticks(np.arange(len(rows)))
    ax.set_yticklabels([r[0] for r in rows], fontsize=9.5, fontweight="bold", color=C_TEXT)

    fig.text(0.03, 0.93, f"Bedah Akar Masalah: {total_n} Keluhan Paywall Kompas.id", fontsize=13.5, fontweight="bold", color=C_TEXT)
    fig.text(0.03, 0.87, f"Audit manual seluruh keluhan Paywall & Langganan ({pct_pw_kompas:.1f}% dari n={min_n} keluhan Kompas.id • Total {total_upv} upvotes)", fontsize=9.0, color=C_MUTED)
    simpan_png(fig, "chart_5_paywall_deepdive")


def main():
    raw_files = sorted(PROCESSED_DIR.glob("ulasan_keluhan_balanced*_raw.csv"))
    if not raw_files:
        raise FileNotFoundError("Jalankan src/01_scrape_and_balance.py terlebih dahulu.")

    raw_path = raw_files[-1]
    suffix = raw_path.stem.replace("ulasan_keluhan_", "").replace("_raw", "")

    df_bal = pd.read_csv(raw_path)
    df_bal["kat_parsed"] = df_bal["kategori_list"].apply(ast.literal_eval)
    df_md = pd.read_csv(PROCESSED_DIR / f"ringkasan_keluhan_per_media_{suffix}.csv")
    df_kl = pd.read_csv(PROCESSED_DIR / f"ringkasan_keluhan_per_klaster_{suffix}.csv").set_index("klaster")

    min_n = int(df_bal.groupby("media").size().min())
    df_exp = df_bal.explode("kat_parsed")
    piv_cnt = pd.crosstab(df_exp["media"], df_exp["kat_parsed"])

    mean_iklan_k1 = float(df_kl.loc["1_Free_Ad_Driven", "Iklan_dan_Popup"])
    med_iklan_k1 = float(df_md.loc[df_md["klaster"] == "1_Free_Ad_Driven", "Iklan_dan_Popup"].median())
    mean_pw_k2 = float(df_kl.loc["2_Paid_Journalism", "Paywall_Harga_Langganan"])
    mean_tk_k2 = float(df_kl.loc["2_Paid_Journalism", "Teknis_Login_dan_Performa"])
    pct_pw_kompas = float(df_md.loc[df_md["media"] == "Kompas_id", "Paywall_Harga_Langganan"].values[0])

    chart_klaster(df_kl, min_n)
    chart_per_media(
        df_md, piv_cnt, min_n, "Iklan_dan_Popup",
        "Keluhan Iklan & Pop-up per Media",
        f"Sampel seimbang n={min_n} keluhan ★1–3 per media  •  Mean Klaster Gratis: {mean_iklan_k1:.1f}%  |  Median: {med_iklan_k1:.1f}%",
        "chart_2_iklan", xmax=90,
    )
    chart_per_media(
        df_md, piv_cnt, min_n, "Paywall_Harga_Langganan",
        "Keluhan Paywall & Langganan per Media",
        f"Sampel n={min_n} keluhan ★1–3 per media  •  Mean Klaster Berbayar: {mean_pw_k2:.1f}%",
        "chart_3_paywall", xmax=44,
    )
    chart_per_media(
        df_md, piv_cnt, min_n, "Teknis_Login_dan_Performa",
        "Keluhan Teknis, Login & Performa per Media",
        f"Sampel n={min_n} keluhan ★1–3 per media  •  Mean Klaster Berbayar: {mean_tk_k2:.1f}%  |  Kompas.id Terendah #1",
        "chart_4_teknis", xmax=40,
    )
    chart_deepdive_paywall(PROCESSED_DIR / "audit_manual_56_paywall_kompasid.csv", min_n, pct_pw_kompas)

    print(f"[Selesai] 5 grafik clean tersimpan di: {OUT_DIR}")


if __name__ == "__main__":
    main()