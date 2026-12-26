# Mengubah Free-News Fatigue Menjadi Konversi Pelanggan Kompas.id

> **Penulis:** Haidir Arraysach Saputra  
> **Metode:** Balanced Voice-of-Customer (*n* = 1.253 keluhan) & Mini-PRD  
> **Repositori Kode & Data:** [github.com/Rayy-sa/kompasid-voc-product-analysis](https://github.com/Rayy-sa/kompasid-voc-product-analysis)

---

## Daftar Isi

- [At a Glance](#at-a-glance)
- [Executive Summary](#executive-summary)
- [1. Business Context & Bias-Controlled Research Method](#1-business-context--bias-controlled-research-method)
- [2. Three Key Findings from the Data](#2-three-key-findings-from-the-data)
- [3. Mini-PRD: Guided Value Preview & Trust-First Paywall](#3-mini-prd-guided-value-preview--trust-first-paywall)
- [4. A/B Test Plan, Metrics & Rollout Priorities](#4-ab-test-plan-metrics--rollout-priorities)
- [5. Research Limitations & Technical Appendix](#5-research-limitations--technical-appendix)

---

## At a Glance

| Aspek | Ringkasan |
| :--- | :--- |
| **Masalah** | 31,3% keluhan Kompas.id ada di paywall & langganan, tertinggi dari 7 media |
| **Akar utama** | Price Shock (57,1%) dan gagal sinkronisasi bayar (23,2%) |
| **Solusi** | **Konteks Utuh**: coba dulu 2 artikel, paket lebih terjangkau, batal 1 klik |
| **Target (belum diuji)** | Konversi 14 hari naik **+15% s.d. +25%** lewat A/B test |
| **Yang saya kerjakan** | Scraping & visualisasi (Python) • Audit manual 56 keluhan • Mini-PRD • Desain A/B test |

---

## Executive Summary

> [!TIP]
> Analisis seimbang atas **1.253 keluhan pengguna** (*n* = 179 terbaru per aplikasi) lintas 7 media berita lokal menunjukkan peluang konversi yang jelas sekaligus hambatan yang terukur. Pembaca media gratis mengalami kelelahan iklan (**22,6% vs. 3,2%** di media berbayar), sementara Kompas.id memiliki fondasi aplikasi paling stabil (**8,4% keluhan teknis — #1 terendah** dari 7 media). Namun, **31,3% keluhan Kompas.id** terkonsentrasi di pintu paywall akibat *pre-purchase shock* (57,1%), kegagalan sinkronisasi bayar (23,2%), dan friksi berhenti langganan (144 upvotes).
>
> Inisiatif **Konteks Utuh** (*Guided Value Preview*, *Segmented ARPU Upgrade*, dan *Trust-First Billing*) dirancang untuk mengonversi pembaca media gratis dan *power readers* Kompas.com menjadi pelanggan berbayar tanpa mengorbankan pendapatan iklan trafik kasual, dengan target lift konversi **+15% s.d. +25%** dalam A/B test 28 hari.

| Metrik Utama | Angka Kunci | Keterangan |
| :--- | :--- | :--- |
| 🔴 **Keluhan Iklan & Pop-up** | **22,6% vs. 3,2%** | Klaster media gratis dibanding media berbayar (Median 10,3% vs. 4,5%) |
| 🔵 **Keluhan Teknis & Login** | **8,4% (#1 Terendah)** | Kompas.id terendah dari seluruh 7 media (vs. Tempo 22,4% & Bisnis.com 27,9%) |
| 🟠 **Keluhan Paywall & Langganan** | **31,3% (56/179)** | Proporsi keluhan Kompas.id di pintu paywall (total 787 upvotes) |
| 🟢 **Target Lift Konversi** | **+15% s.d. +25%** | Target lift relatif *14-Day Visitor-to-Paid Conversion* melalui A/B test 28 hari |

---

## 1. Business Context & Bias-Controlled Research Method

Pesaing terbesar Kompas.id bukan hanya media berbayar lain, melainkan kebiasaan membaca berita gratis di Indonesia. Riset ini memetakan celah pengalaman media gratis (*Free-News Fatigue*) sekaligus membedah akar masalah konversi di pintu langganan Kompas.id.

### Komposisi 2 Klaster Tanpa Bias Konglomerasi

- **Klaster 1: Media Gratis** (*Ad-Driven*, 4 grup berbeda, *n* = 716): detikcom (CT Corp), Okezone (MNC Group), kumparan (Independen), dan Kompas.com (*sister-brand benchmark*).
- **Klaster 2: Jurnalisme Berbayar** (*Paid*, *n* = 537): Kompas.id (subjek utama), Tempo, dan Bisnis.com.

### 3 Langkah Kontrol Bias

1. **Balanced Sampling:** Seluruh aplikasi disetarakan tepat *n* = 179 keluhan ★1–3 terbaru (total 1.253) memakai *Unweighted Mean* agar volume ulasan besar (detikcom/Tempo) tidak mendistorsi rata-rata klaster.
2. **Regex Lexicon V2:** Klasifikasi 8 kategori keluhan berbasis *word-boundary* guna mencegah *false positive*.
3. **Audit Manual:** Verifikasi manual seluruh 56 keluhan Paywall Kompas.id beserta kutipan dengan *upvotes* tertinggi.

![Kontras rata-rata keluhan antar klaster](output/charts/chart_1_klaster.png)
*Kontras rata-rata keluhan antar klaster: friksi terbelah di dua kutub berlawanan.*

> [!NOTE]
> **Intisari Peta Makro:** Klaster Media Gratis didominasi gangguan Iklan & Pop-up (22,6%), sedangkan Klaster Berbayar menekan iklan ke 3,2% namun menghadapi lonjakan Paywall (27,8%) dan Teknis/Login (19,6%). Keluhan UI/UX & Navigasi relatif setara di kedua klaster (10,6% vs. 10,2%), menandakan kenyamanan baca adalah standar dasar di semua model bisnis.

---

## 2. Three Key Findings from the Data

### Temuan 1: Free-News Fatigue & Peluang ARPU Upgrade

![Keluhan iklan & pop-up per media](output/charts/chart_2_iklan.png)
*Keluhan iklan & pop-up per media.*

> [!NOTE]
> Meski detikcom menjadi *outlier* ekstrem (68,7%), baik **Median (10,3%)** maupun **Mean (22,6%)** klaster gratis tetap 2×–7× lipat di atas klaster berbayar (3,2%; Kompas.id 4,5%).
>
> **Peluang ARPU Upgrade (Internal Funnel):** Kompas.com menempati posisi #2 keluhan iklan (14,5%). Tanpa menghapus iklan bagi pembaca kasual (menjaga *ad revenue*), *power readers* Kompas.com dapat dijembatani ke *paid upgrade* Kompas.id / Kompas One — memangkas biaya akuisisi (CAC) sekaligus menukar impresi iklan bernilai rendah menjadi *recurring revenue* yang lebih tinggi dan stabil.

### Temuan 2: Stabilitas Kompas.id Unggul

![Keluhan teknis & login per media](output/charts/chart_4_teknis.png)
*Keluhan teknis, login & performa per media.*

> [!NOTE]
> Kompas.id mencatat keluhan Teknis & Login terendah dari seluruh 7 media (**8,4%**), mengungguli kumparan (28,5%), Bisnis.com (27,9%), dan Tempo (22,4%). Keluhan *clickbait* Kompas.id juga sangat minim (1,7%).
>
> **Pelajaran Anti-Pattern kumparanPLUS (6,2% paywall):** Pengguna menolak *free trial* yang mewajibkan tautan *e-wallet* di awal, *checkout* yang melempar ke browser (52 upvotes), dan tombol *unsubscribe* yang tersembunyi.

#### Mengapa Internal Funnel Menguntungkan Kedua Pihak

| Sudut Pandang | Strategi Segmented Funneling | Keuntungan Nyata (Win-Win) |
| :--- | :--- | :--- |
| **Perusahaan** | Kompas.com tetap gratis & beriklan untuk ~80–90% trafik kasual (*breaking news*). *Paid upgrade* hanya ditawarkan kontekstual kepada *power readers* berulang. | 1. **ARPU Arbitrage:** Pendapatan langganan bulanan (Rp15rb–Rp49rb) jauh melampaui nilai impresi iklan *programmatic* per pengguna.<br>2. **CAC Mendekati Rp0:** Akuisisi dari pembaca internal jauh lebih murah dibanding iklan berbayar.<br>3. **Independensi Trafik:** *Recurring revenue* tidak rentan perubahan algoritma Google. |
| **Customer (Pembaca Aktif)** | Pembaca kasual tetap bebas baca gratis; pembaca serius diberi jembatan mulus menuju bacaan bebas iklan + jurnalisme mendalam via Kompas.id / Kompas One. | 1. **Kendali Pengalaman:** Memilih bebas iklan saat butuh baca serius.<br>2. **Nilai Sebanding:** Tidak sekadar bayar hapus iklan, tapi dapat riset Litbang & Audio Berita.<br>3. **Ekosistem Menyatu:** Menjawab keluhan pemisahan Kompas.com vs. Kompas.id (👍 20). |

### Temuan 3: 31,3% Keluhan Paywall Kompas.id Terbagi Menjadi 4 Friksi

![Keluhan paywall & langganan per media](output/charts/chart_3_paywall.png)
*Keluhan paywall & langganan per media.*

![Empat akar masalah dari audit manual](output/charts/chart_5_paywall_deepdive.png)
*Empat akar masalah dari audit manual (56 keluhan Paywall Kompas.id).*

| Akar Masalah (56 Keluhan) | Proporsi | Total Upvotes | Bukti Utama (Voice of Customer) |
| :--- | :---: | :---: | :--- |
| **1. Pre-Purchase Shock & Harga** | 57,1% (32) | 327 | *"Gratis 3 kali belum cukup untuk pelajar/mahasiswa..."* (👍 159); *"Kasih free trial 3 hari biar ngerasain suka atau enggak"* (👍 15); *"50k/bln mahal, mending kuota 20k"* (👍 6). |
| **2. Gagal Sinkronisasi & Bayar** | 23,2% (13) | 240 | *"Sudah bayar, tapi tidak terbaca langganan"* (👍 48); *"Sudah bayar ShopeePay tidak bisa akses ePaper"* (👍 46); *"Klik notif berita premium malah diarahkan ke pembayaran"* (👍 37). |
| **3. UX Berbayar & Pemisahan Paket** | 12,5% (7) | 76 | *"Seharusnya Kompas biasa dan Kompas.id gak perlu dipisah aksesnya"* (👍 20); *"Sudah langganan premium masih dapat iklan digital"* (👍 13); kualitas zoom ePaper buram (👍 13). |
| **4. Friksi Unsubscribe & Auto-Debit** | 7,1% (4) | 144 | Rata-rata rating ★1,00. *"Bingung cara berhenti berlangganan... Ribet. Ga recommended buat yang cuma mau coba-coba"* (👍 134); potong saldo Rp360rb tanpa info (👍 6). |

> [!WARNING]
> **Temuan Kunci:** Meski hanya 7,1% dari volume keluhan, isu *Unsubscribe & Auto-Debit* mengumpulkan **144 upvotes** dengan rata-rata rating **★1,00**. Menawarkan uji coba tanpa jaminan *1-Click Cancel* dan pengingat H-3 akan langsung mematahkan kepercayaan calon pengguna baru.

---

## 3. Mini-PRD: Guided Value Preview & Trust-First Paywall

> [!IMPORTANT]
> **Hipotesis:** Jika pengunjung baru non-pelanggan (dan *power readers* Kompas.com) diberi alur **Guided Value Preview** berupa akses 2 artikel analisis utuh bebas iklan + Poin Kunci 2 Menit + Audio Berita selama 7 hari tanpa syarat tautan pembayaran di awal, diikuti **Value-Contrast Paywall** dengan opsi Starter Pass 14 Hari (Rp15.000) / Paket Pelajar (Rp20.000/bln) via QRIS/*e-wallet in-app*, serta didukung **Real-Time Sync (< 3 detik)** dan **1-Click Cancel + Pengingat H-3**, maka *14-Day Visitor-to-Paid Conversion Rate* akan meningkat **+15% s.d. +25%** tanpa menggerus pendapatan iklan pembaca kasual maupun menaikkan *churn*.

### Alur Pengguna 3 Layar HP

#### 📱 Layar 1: Soft Registration Gate
- **Pemicu:** Klik artikel analisis dari Google/Medsos, atau *contextual prompt* bagi *power readers* Kompas.com (≥ 5 artikel/minggu atau kategori ekonomi/kebijakan).
- **Tampilan:** 2 paragraf pembuka + kotak *Poin Kunci 2 Menit* (1 poin terbuka, 2 terkunci).
- **Aksi:** *Soft-gate* 1-klik (Google/Apple Sign-In): *"Buka 2 Laporan Mendalam Gratis Minggu Ini — 100% Gratis, tanpa kartu/e-wallet di awal"*.
- **Transisi:** Usai login, langsung kembali ke paragraf ke-2 artikel yang sama.

#### 📱 Layar 2: Aha! Moment Canvas
- **Pemicu:** Artikel terbuka penuh pada jatah *preview* ke-1 & ke-2.
- **Tampilan:** Strip kuota tipis (*Sisa 1 bacaan bebas iklan • 7 hari*), pemutar Audio Berita, kotak *Poin Kunci 2 Menit* terbuka penuh, tombol `Aa` (ukuran font & mode gelap), bacaan 1 halaman utuh nol iklan, dan Lini Masa Isu.
- **Aturan Kuota:** Baru terpotong jika *scroll* ≥ 25% atau baca ≥ 20 detik.

#### 📱 Layar 3: Value-Contrast Paywall
- **Pemicu:** *Scroll* ≥ 80% di artikel ke-2 atau klik artikel ke-3.
- **Copy Nilai:** *"4 menit baca utuh • 0 iklan • 0 halaman terpotong."*
- **Paket & Bayar:** Pilihan Starter Pass 14 Hari (Rp15.000), Pelajar (Rp20.000/bln via `.ac.id`), & Bulanan (Rp49.000) + tautan Kompas One, bayar *in-app* 1-klik (QRIS/GoPay/OVO/Dana).
- **Trust Strip (3 Centang Hijau):** Aktif < 3 detik • Batal 1-klik di aplikasi • Pengingat otomatis H-3.

### Pemetaan Solusi ke 4 Akar Masalah

| Masalah Teridentifikasi | Fitur / Perbaikan Spesifik di MVP |
| :--- | :--- |
| **Pre-Purchase Shock & Harga** (57,1%) | Kuota *one-time onboarding* 2 artikel utuh (7 hari) + Starter Pass Rp15rb & Student Tier Rp20rb. |
| **Gagal Sinkronisasi & Bayar** (23,2%) | *Real-Time Entitlement Sync* (< 3 detik pasca-bayar), perbaikan *deep-link* notifikasi, dan *in-app checkout* QRIS/*e-wallet*. |
| **UX & Pemisahan Paket** (12,5%) | Flag `is_active_subscriber = true` mematikan seluruh banner promo + tautan edukasi *bundling* Kompas One. |
| **Friksi Unsubscribe** (7,1% \| 144 👍) | Tombol *1-Click Cancel self-service* di menu Profil + notifikasi otomatis H-3 sebelum *auto-renewal*. |

### Non-Goals & Penanganan Edge Cases

- **Non-Goals (Fase MVP):** Tidak menghapus iklan di Kompas.com bagi pembaca gratis; arsip ePaper dan eBook tetap eksklusif bagi pelanggan berbayar; kuota 2 artikel bersifat *one-time onboarding* (bukan jatah gratis bulanan).
- **Edge Cases:** Status langganan disimpan di server berdasarkan `user_id` agar tetap aktif usai instal ulang aplikasi; *webhook payment gateway* memperbarui token akses dalam < 3 detik tanpa *re-login*; kuota *preview* diikat ke akun terverifikasi + *device cap* untuk mencegah penyalahgunaan multi-akun.

---

## 4. A/B Test Plan, Metrics & Rollout Priorities

> [!NOTE]
> **Desain Eksperimen:**
> - **Populasi:** 100% pengunjung baru non-pelanggan (*organic search*, media sosial, dan segmen *power readers* Kompas.com)
> - **Alokasi:** Split acak **50% Control** (*hard paywall* saat ini) vs. **50% Treatment** (*Konteks Utuh*)
> - **Durasi:** 28 hari (14 hari akuisisi + 14 hari observasi; *p-value* < 0,05, *power* 80%)

| Kategori | Metrik Evaluasi | Target / Ambang Aman |
| :--- | :--- | :--- |
| 🟦 **Primary** | 14-Day Visitor-to-Paid Conversion Rate & Registration-to-Paid Rate | Naik **+15% s.d. +25%** relatif terhadap Control |
| 🟦 **Primary (Business)** | Net ARPU (Gabungan *Ad Revenue* + *Subscription* pada kohort *internal funnel*) | Positif bersih (*incremental subscription revenue* > *lost ad impressions*) |
| 🟨 **Secondary** | Soft-Gate Registration Rate, Preview Completion (≥ 80%), Audio Adoption | *Completion Rate* minimal **55%** pada 2 artikel *preview* |
| 🟥 **Guardrail** | Payment-to-Access Sync Failure Rate | Di bawah **0,5%** dari seluruh transaksi sukses |
| 🟥 **Guardrail** | Month-2 Churn, Existing Sub Cancellation, & Kompas.com Casual Ad Revenue | Churn ≤ +5 pp; nol kanibalisasi pelanggan lama maupun trafik iklan kasual |

### Urutan Rollout Berbasis Risiko

1. **Fase 1: Trust Foundation** *(Minggu 1–2, 100% Pengguna)* — Rilis *Real-Time Sync* < 3 detik, *suppress* promo akun aktif, *1-Click Cancel*, dan pengingat H-3 terlebih dahulu agar keran akuisisi tidak bocor.
2. **Fase 2: Growth A/B Test** *(Minggu 3–6)* — *Canary release* 10% (Minggu 3) → A/B Test penuh 50/50 (Minggu 4–6) untuk *Guided Value Preview*, *Contextual Kompas.com Upsell*, & *Starter/Student Pass*.

### Mitigasi Risiko Utama

- **Anti-Kanibalisasi & Bypass:** Kuota 2 artikel bersifat *one-time onboarding* terikat akun terverifikasi + *device cap*; *upsell* Kompas.com dibatasi hanya untuk *power readers*; arsip ePaper tetap eksklusif berbayar.
- **Efisiensi Redaksi:** Pada fase MVP, *Poin Kunci 2 Menit* cukup diterapkan pada 5–10 artikel unggulan/hari berbantuan draf AI yang disunting cepat oleh editor.

---

## 5. Research Limitations & Technical Appendix

### Research Limitations & Validasi Lanjutan

- **Perbedaan Rentang Waktu Sampel:** Penyetaraan *n* = 179 menghasilkan rentang tanggal berbeda antar aplikasi (Okezone & Bisnis.com sejak 2015 vs. detikcom 2025–2026) akibat perbedaan volume pengguna aktif aplikasi.
- **Cakupan Data Publik:** Analisis bersumber dari ulasan Android Google Play Store (belum mencakup data *mobile web* & *funnel* internal). Validasi lanjutan disiapkan melalui *Side-by-Side Web Audit* serta eksperimen A/B test 28 hari di atas.

### Struktur Repositori & Bukti Eksekusi

- **Skrip Python:** Scraping, auto-balance & visualisasi Matplotlib ([src/01_scrape_and_balance.py](src/01_scrape_and_balance.py), [src/02_generate_charts.py](src/02_generate_charts.py))
- **Dataset Seimbang:** [data/processed/ulasan_keluhan_balanced179_raw.csv](data/processed/ulasan_keluhan_balanced179_raw.csv) (1.253 keluhan)
- **Tabel Audit Manual:** [data/processed/audit_manual_56_paywall_kompasid.csv](data/processed/audit_manual_56_paywall_kompasid.csv) (56 keluhan Paywall Kompas.id)
- **Grafik Output:** 5 grafik resolusi tinggi (300 DPI) di folder `output/charts/`

```text
.
├── data/
│   ├── raw/
│   │   └── ulasan_keluhan_raw.csv
│   └── processed/
│       ├── audit_manual_56_paywall_kompasid.csv
│       ├── ringkasan_keluhan_per_klaster_balanced179.csv
│       ├── ringkasan_keluhan_per_media_balanced179.csv
│       ├── top_kutipan_keluhan_balanced179.csv
│       └── ulasan_keluhan_balanced179_raw.csv
├── output/
│   └── charts/
│       ├── chart_1_klaster.png
│       ├── chart_2_iklan.png
│       ├── chart_3_paywall.png
│       ├── chart_4_teknis.png
│       └── chart_5_paywall_deepdive.png
├── src/
│   ├── 01_scrape_and_balance.py
│   └── 02_generate_charts.py
├── requirements.txt
└── README.md
```

### Cara Menjalankan

```bash
# 1. Pasang dependensi
pip install -r requirements.txt

# 2. Tarik data & auto-balance
python src/01_scrape_and_balance.py

# 3. Generate seluruh 5 grafik clean
python src/02_generate_charts.py
```
