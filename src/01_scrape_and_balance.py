import re
import time
from datetime import datetime
from pathlib import Path

import pandas as pd
from google_play_scraper import Sort, reviews

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

APPS_CONFIG = {
    # Klaster 1: Media Gratis Berbasis Trafik & Iklan (4 Grup Berbeda)
    "detikcom":   {"app_id": "org.detikcom.rss",            "klaster": "1_Free_Ad_Driven"},
    "Okezone":    {"app_id": "linktone.okezone.android",    "klaster": "1_Free_Ad_Driven"},
    "kumparan":   {"app_id": "com.kumparan",                "klaster": "1_Free_Ad_Driven"},
    "Kompas_com": {"app_id": "com.ertanto.kompas.official", "klaster": "1_Free_Ad_Driven"},
    # Klaster 2: Media Jurnalisme Berlangganan
    "Kompas_id":  {"app_id": "id.kompas.app",               "klaster": "2_Paid_Journalism"},
    "Tempo":      {"app_id": "co.tempo.media",              "klaster": "2_Paid_Journalism"},
    "Bisnis_com": {"app_id": "bisnis.com.official",         "klaster": "2_Paid_Journalism"},
}

TARGET_MAX_PER_APP = 500  # Batas tarik maks per skor sebelum digabung & di-auto-balance

KATEGORI_KELUHAN = {
    "Iklan_dan_Popup": [
        "iklan", "ads", "popup", "pop up", "pop-up", "nutupin", "ganggu",
        "mengganggu", "terganggu", "kebanyakan iklan", "banner", "video iklan",
    ],
    "Berita_Terpotong_Pagination": [
        "halaman", "terpotong", "kepotong", "potong", "dipotong", "lanjut",
        "selanjutnya", "next page", "klik terus", "pendek", "sepotong",
        "bertele", "pecah", "dipecah",
    ],
    "Clickbait_dan_Kualitas_Konten": [
        "clickbait", "klikbait", "judul", "hoax", "hoaks", "tidak sesuai",
        "sampah", "kurang lengkap", "kurang dalam", "kurang jelas",
        "sama aja", "diulang", "copas", "tidak berbobot", "ga mutu", "gak mutu",
        "ngga mutu", "basi", "menjebak",
    ],
    "Netralitas_dan_Bias_Politik": [
        "netral", "berpihak", "independen", "bias", "buzzer", "framing",
        "corong", "tendensius", "berimbang", "tidak adil", "politik",
        "pemerintah", "rezim", "oposisi", "paslon", "pemilu",
    ],
    "Paywall_Harga_Langganan": [
        "bayar", "berbayar", "langganan", "berlangganan", "subscribe",
        "subscription", "mahal", "gratis", "premium", "dikunci", "terkunci",
        "paywall", "voucher", "paket", "trial", "saldo", "terpotong", "plus",
    ],
    "Notifikasi_Spam": [
        "notif", "notifikasi", "spam", "berisik", "kebanyakan berita", "muncul terus",
    ],
    "UI_UX_Navigasi_Update": [
        "update", "apdate", "tampilan", "menu", "fitur", "filter", "tombol",
        "kembali", "navigasi", "mode gelap", "dark mode", "landscape",
        "komentar", "pilihan teks", "font", "ukuran huruf", "e-paper", "epaper",
    ],
    "Teknis_Login_dan_Performa": [
        "error", "eror", "lemot", "lama", "loading", "crash", "force close",
        "login", "masuk", "akun", "bug", "blank", "putih", "gagal", "berat",
        "tidak bisa dibuka", "ga bisa dibuka", "gak bisa dibuka", "nggak bisa dibuka",
        "tidak bisa diakses", "ga bisa diakses", "gak bisa diakses", "sulit dibuka",
        "susah dibuka", "keluar terus", "kosong", "hilang", "aktivasi",
    ],
}

POLA_KATEGORI = {
    kategori: re.compile(
        r"\b(?:" + "|".join(re.escape(kw) for kw in kata_kunci) + r")(?:nya)?\b"
    )
    for kategori, kata_kunci in KATEGORI_KELUHAN.items()
}


def bersihkan_teks(teks: str) -> str:
    if not isinstance(teks, str):
        return ""
    teks = teks.lower()
    teks = re.sub(r"[^a-z0-9\s\-]", " ", teks)
    return re.sub(r"\s+", " ", teks).strip()


def klasifikasi_keluhan(teks_bersih: str) -> list[str]:
    ditemukan = [kat for kat, pola in POLA_KATEGORI.items() if pola.search(teks_bersih)]
    return ditemukan if ditemukan else ["Lainnya_atau_Umum"]


def ambil_keluhan_per_media() -> pd.DataFrame:
    semua_data = []

    for nama_media, meta in APPS_CONFIG.items():
        app_id, klaster = meta["app_id"], meta["klaster"]
        print(f"[Scraping] {nama_media} ({app_id})...")

        kandidat = {}
        for skor in (1, 2, 3):
            try:
                hasil, _ = reviews(
                    app_id,
                    lang="id",
                    country="id",
                    sort=Sort.NEWEST,
                    count=TARGET_MAX_PER_APP,
                    filter_score_with=skor,
                )
                for item in hasil:
                    rid = item.get("reviewId") or f"{item.get('at')}_{item.get('content', '')[:30]}"
                    kandidat[rid] = {
                        "review_id": rid,
                        "media": nama_media,
                        "klaster": klaster,
                        "tanggal": item.get("at"),
                        "rating": item.get("score"),
                        "ulasan_asli": item.get("content", ""),
                        "thumbs_up": item.get("thumbsUpCount", 0),
                    }
                time.sleep(0.4)
            except Exception as err:
                print(f"  [Warning] Gagal ambil ★{skor} untuk {nama_media}: {err}")

        terpilih = sorted(
            kandidat.values(),
            key=lambda x: x["tanggal"] if x["tanggal"] is not None else datetime.min,
            reverse=True,
        )[:TARGET_MAX_PER_APP]

        if terpilih:
            tgl_min = min(x["tanggal"] for x in terpilih if x["tanggal"])
            tgl_max = max(x["tanggal"] for x in terpilih if x["tanggal"])
            print(f"  -> Terkumpul {len(terpilih)} keluhan ({tgl_min:%Y-%m-%d} s.d. {tgl_max:%Y-%m-%d})")
            semua_data.extend(terpilih)

    return pd.DataFrame(semua_data)


def simpan_ringkasan(df: pd.DataFrame, suffix: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    df_exp = df.explode("kategori_list")
    jumlah_media = df.groupby("media").size()
    pivot_pct = pd.crosstab(df_exp["media"], df_exp["kategori_list"]).div(jumlah_media, axis=0).mul(100).round(2)

    klaster_map = df.drop_duplicates("media").set_index("media")["klaster"]
    pivot_pct.insert(0, "Total_Ulasan_Bintang_1_3", jumlah_media)
    pivot_pct.insert(0, "klaster", klaster_map)

    kolom_kat = [c for c in pivot_pct.columns if c not in ("klaster", "Total_Ulasan_Bintang_1_3")]
    ringkasan_klaster = pivot_pct.groupby("klaster")[kolom_kat].mean().round(2)
    ringkasan_klaster.insert(0, "Total_Ulasan_Bintang_1_3", df.groupby("klaster").size())
    ringkasan_klaster.insert(0, "Jumlah_Media", pivot_pct.groupby("klaster").size())

    df.to_csv(PROCESSED_DIR / f"ulasan_keluhan_{suffix}_raw.csv", index=False, encoding="utf-8-sig")
    pivot_pct.to_csv(PROCESSED_DIR / f"ringkasan_keluhan_per_media_{suffix}.csv", encoding="utf-8-sig")
    ringkasan_klaster.to_csv(PROCESSED_DIR / f"ringkasan_keluhan_per_klaster_{suffix}.csv", encoding="utf-8-sig")

    top_kutipan = (
        df.sort_values(["media", "thumbs_up"], ascending=[True, False])
        .groupby("media")
        .head(15)[["klaster", "media", "tanggal", "rating", "thumbs_up", "ulasan_asli", "kategori_list"]]
    )
    top_kutipan.to_csv(PROCESSED_DIR / f"top_kutipan_keluhan_{suffix}.csv", index=False, encoding="utf-8-sig")
    return pivot_pct, ringkasan_klaster


def main():
    df_raw = ambil_keluhan_per_media()
    if df_raw.empty:
        raise RuntimeError("Tidak ada data yang berhasil diambil.")

    df_raw["ulasan_bersih"] = df_raw["ulasan_asli"].apply(bersihkan_teks)
    df_raw["kategori_list"] = df_raw["ulasan_bersih"].apply(klasifikasi_keluhan)
    df_raw.to_csv(RAW_DIR / "ulasan_keluhan_raw.csv", index=False, encoding="utf-8-sig")

    # Auto-balance ke jumlah sampel minimum terbaru antar media (anti-bias volume)
    df_raw["tanggal_dt"] = pd.to_datetime(df_raw["tanggal"], errors="coerce")
    min_n = int(df_raw.groupby("media").size().min())

    df_bal = (
        df_raw.sort_values("tanggal_dt", ascending=False)
        .groupby("media", group_keys=False)
        .head(min_n)
        .drop(columns=["tanggal_dt"])
        .reset_index(drop=True)
    )

    ringkasan_media, ringkasan_klaster = simpan_ringkasan(df_bal, f"balanced{min_n}")
    print(f"\n[Selesai] Auto-balanced ke n={min_n} keluhan/media (total {len(df_bal)} keluhan).")
    print("\n--- Ringkasan per Klaster (Unweighted Mean, %) ---")
    print(ringkasan_klaster.to_string())


if __name__ == "__main__":
    main()