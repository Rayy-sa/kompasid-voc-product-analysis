# Mengubah Free-News Fatigue Menjadi Konversi Pelanggan Kompas.id

<aside>

• **Penulis:** Haidir Arraysach Saputra

• **Metode:** Balanced Voice-of-Customer (n = 1.253 keluhan) & Mini-PRD 

• **Repositori Kode & Data:** github.com/Rayy-sa

</aside>

## At a Glance

|  |  |
| --- | --- |
| **Masalah** | 31,3% keluhan Kompas.id ada di paywall & langganan, tertinggi dari 7 media |
| **Akar utama** | Price Shock (57,1%) dan gagal sinkronisasi bayar (23,2%) |
| **Solusi** | Konteks Utuh: coba dulu 2 artikel, paket lebih terjangkau, batal 1 klik |
| **Target (belum diuji)** | Konversi 14 hari naik +15% s.d. +25% lewat A/B test |
| **Yang saya kerjakan** | Scraping & visualisasi (Python) • Audit manual 56 keluhan • Mini-PRD • Desain A/B test |
- Daftar Isi

## Executive Summary

<aside>
💡

### Executive Summary

Analisis seimbang atas 1.253 keluhan pengguna (n = 179 terbaru per aplikasi) lintas 7 media berita lokal menunjukkan peluang konversi yang jelas sekaligus hambatan yang terukur. Pembaca media gratis mengalami kelelahan iklan (22,6% vs. 3,2% di media berbayar), sementara Kompas.id memiliki fondasi aplikasi paling stabil (8,4% keluhan teknis  #1 terendah dari 7 media). Namun, 31,3% keluhan Kompas.id terkonsentrasi di pintu paywall akibat pre-purchase shock (57,1%), kegagalan sinkronisasi bayar (23,2%), dan friksi berhenti langganan (144 upvotes).

Inisiatif **Konteks Utuh** (Guided Value Preview, Segmented ARPU Upgrade, dan Trust-First Billing) dirancang untuk mengonversi pembaca media gratis dan power readers Kompas.com menjadi pelanggan berbayar tanpa mengorbankan pendapatan iklan trafik kasual, dengan target lift konversi **+15% s.d. +25%** dalam A/B test 28 hari.

</aside>

<aside>
🔴

**22,6% vs. 3,2%**

Keluhan Iklan & Pop-up di klaster media gratis dibanding media berbayar (Median 10,3% vs. 4,5%).

</aside>

<aside>
🔵

**8,4% (#1 Terendah)**

Keluhan Teknis & Login Kompas.id dari seluruh 7 media (vs. Tempo 22,4% & Bisnis.com 27,9%).

</aside>

<aside>
🟠

**31,3% (56/179)**

Proporsi keluhan Kompas.id di pintu Paywall & Langganan (total 787 upvotes).

</aside>

<aside>
🟢

**+15% s.d. +25%**

Target lift relatif 14-Day Visitor-to-Paid Conversion melalui A/B test 28 hari.

</aside>

---

## 1. Business Context & Bias-Controlled Research Method

Pesaing terbesar Kompas.id bukan hanya media berbayar lain, melainkan kebiasaan membaca berita gratis di Indonesia. Riset ini memetakan celah pengalaman media gratis (Free-News Fatigue) sekaligus membedah akar masalah konversi di pintu langganan Kompas.id.

**Komposisi 2 Klaster Tanpa Bias Konglomerasi**

- **Klaster 1 : Media Gratis** (Ad-Driven, 4 grup berbeda, n = 716): detikcom (CT Corp), Okezone (MNC Group), kumparan (Independen), dan Kompas.com (sister-brand benchmark).
- **Klaster 2 : Jurnalisme Berbayar** (Paid, n = 537): Kompas.id (subjek utama), Tempo, dan Bisnis.com.

**3 Langkah Kontrol Bias**

1. **Balanced Sampling:** Seluruh aplikasi disetarakan tepat n = 179 keluhan ★1–3 terbaru (total 1.253) memakai Unweighted Mean agar volume ulasan besar (detikcom/Tempo) tidak mendistorsi rata-rata klaster.
2. **Regex Lexicon V2:** Klasifikasi 8 kategori keluhan berbasis word-boundary guna mencegah false positive.
3. **Audit Manual:** Verifikasi manual seluruh 56 keluhan Paywall Kompas.id beserta kutipan dengan upvotes tertinggi.

Kontras rata-rata keluhan antar klaster: friksi terbelah di dua kutub berlawanan

Kontras rata-rata keluhan antar klaster: friksi terbelah di dua kutub berlawanan

<aside>
🗺️

**Intisari Peta Makro:** Klaster Media Gratis didominasi gangguan Iklan & Pop-up (22,6%), sedangkan Klaster Berbayar menekan iklan ke 3,2% namun menghadapi lonjakan Paywall (27,8%) dan Teknis/Login (19,6%). Keluhan UI/UX & Navigasi relatif setara di kedua klaster (10,6% vs. 10,2%), menandakan kenyamanan baca adalah standar dasar di semua model bisnis.

</aside>

---

## 2. Three Key Findings from the Data

### Temuan 1: Free-News Fatigue & Peluang ARPU Upgrade

Keluhan iklan & pop-up per media

Keluhan iklan & pop-up per media

<aside>
📌

Meski detikcom menjadi outlier ekstrem (68,7%), baik Median (10,3%) maupun Mean (22,6%) klaster gratis tetap 2×–7× lipat di atas klaster berbayar (3,2%; Kompas.id 4,5%).

**Peluang ARPU Upgrade (Internal Funnel):** Kompas.com menempati posisi #2 keluhan iklan (14,5%). Tanpa menghapus iklan bagi pembaca kasual (menjaga ad revenue), power readers Kompas.com dapat dijembatani ke paid upgrade Kompas.id / Kompas One  memangkas biaya akuisisi (CAC) sekaligus menukar impresi iklan bernilai rendah menjadi recurring revenue yang lebih tinggi dan stabil.

</aside>

### Temuan 2: Stabilitas Kompas.id Unggul

Keluhan teknis & login per media

Keluhan teknis & login per media

<aside>
📌

Kompas.id mencatat keluhan Teknis & Login terendah dari seluruh 7 media (8,4%), mengungguli kumparan (28,5%), Bisnis.com (27,9%), dan Tempo (22,4%). Keluhan clickbait Kompas.id juga sangat minim (1,7%).

**Pelajaran Anti-Pattern kumparanPLUS (6,2% paywall):** Pengguna menolak free trial yang mewajibkan tautan e-wallet di awal, checkout yang melempar ke browser (52 upvotes), dan tombol unsubscribe yang tersembunyi.

</aside>

**Mengapa Internal Funnel Menguntungkan Kedua Pihak**

| Sudut Pandang | Strategi Segmented Funneling | Keuntungan Nyata (Win-Win) |
| --- | --- | --- |
| **Perusahaan** | Kompas.com tetap gratis & beriklan untuk ~80–90% trafik kasual (breaking news). Paid upgrade hanya ditawarkan kontekstual kepada power readers berulang. | 1. ARPU Arbitrage: Pendapatan langganan bulanan (Rp15rb–Rp49rb) jauh melampaui nilai impresi iklan programmatic per pengguna.
2. CAC Mendekati Rp0: Akuisisi dari pembaca internal jauh lebih murah dibanding iklan berbayar.
3. Independensi Trafik: Recurring revenue tidak rentan perubahan algoritma Google. |
| **Customer (Pembaca Aktif)** | Pembaca kasual tetap bebas baca gratis; pembaca serius diberi jembatan mulus menuju bacaan bebas iklan + jurnalisme mendalam via Kompas.id / Kompas One. | 1. Kendali Pengalaman: Memilih bebas iklan saat butuh baca serius.
2. Nilai Sebanding: Tidak sekadar bayar hapus iklan, tapi dapat riset Litbang & Audio Berita.
3. Ekosistem Menyatu: Menjawab keluhan pemisahan Kompas.com vs. Kompas.id (👍20). |

### Temuan 3: 31,3% Keluhan Paywall Kompas.id Terbagi Menjadi 4 Friksi

Keluhan paywall & langganan per media

Keluhan paywall & langganan per media

Empat akar masalah dari audit manual

Empat akar masalah dari audit manual

| Akar Masalah (56 Keluhan) | Proporsi | Total Upvotes | Bukti Utama (Voice of Customer) |
| --- | --- | --- | --- |
| 1. Pre-Purchase Shock & Harga | 57,1% (32) | 327 | "Gratis 3 kali belum cukup untuk pelajar/mahasiswa..." (👍159); "Kasih free trial 3 hari biar ngerasain suka atau enggak" (👍15); "50k/bln mahal, mending kuota 20k" (👍6). |
| 2. Gagal Sinkronisasi & Bayar | 23,2% (13) | 240 | "Sudah bayar, tapi tidak terbaca langganan" (👍48); "Sudah bayar ShopeePay tidak bisa akses ePaper" (👍46); "Klik notif berita premium malah diarahkan ke pembayaran" (👍37). |
| 3. UX Berbayar & Pemisahan Paket | 12,5% (7) | 76 | "Seharusnya Kompas biasa dan Kompas.id gak perlu dipisah aksesnya" (👍20); "Sudah langganan premium masih dapat iklan digital" (👍13); kualitas zoom ePaper buram (👍13). |
| 4. Friksi Unsubscribe & Auto-Debit | 7,1% (4) | 144 | Rata-rata rating ★1,00. "Bingung cara berhenti berlangganan... Ribet. Ga recommended buat yang cuma mau coba-coba" (👍134); potong saldo Rp360rb tanpa info (👍6). |

<aside>
⚠️

**Temuan Kunci:** Meski hanya 7,1% dari volume keluhan, isu Unsubscribe & Auto-Debit mengumpulkan 144 upvotes dengan rata-rata rating 1,00. Menawarkan uji coba tanpa jaminan 1-Click Cancel dan pengingat H-3 akan langsung mematahkan kepercayaan calon pengguna baru.

</aside>

---

## 3. Mini-PRD (Guided Value Preview & Trust-First Paywall)

<aside>
🎯

**Hipotesis:** Jika pengunjung baru non-pelanggan (dan power readers Kompas.com) diberi alur Guided Value Preview berupa akses 2 artikel analisis utuh bebas iklan + Poin Kunci 2 Menit + Audio Berita selama 7 hari tanpa syarat tautan pembayaran di awal, diikuti Value-Contrast Paywall dengan opsi Starter Pass 14 Hari (Rp15.000) / Paket Pelajar (Rp20.000/bln) via QRIS/e-wallet in-app, serta didukung Real-Time Sync (< 3 detik) dan 1-Click Cancel + Pengingat H-3, maka 14-Day Visitor-to-Paid Conversion Rate akan meningkat +15% s.d. +25% tanpa menggerus pendapatan iklan pembaca kasual maupun menaikkan churn.

</aside>

### Alur Pengguna 3 Layar HP

<aside>
📱

**Layar 1: Soft Registration Gate**

**Pemicu:** Klik artikel analisis dari Google/Medsos, atau contextual prompt bagi power readers Kompas.com (≥ 5 artikel/minggu atau kategori ekonomi/kebijakan).

**Tampilan:** 2 paragraf pembuka + kotak Poin Kunci 2 Menit (1 poin terbuka, 2 terkunci).

**Aksi:** Soft-gate 1-klik (Google/Apple Sign-In): "Buka 2 Laporan Mendalam Gratis Minggu Ini 100% Gratis, tanpa kartu/e-wallet di awal".

**Transisi:** Usai login, langsung kembali ke paragraf ke-2 artikel yang sama.

</aside>

<aside>
📱

**Layar 2: Aha! Moment Canvas**

**Pemicu:** Artikel terbuka penuh pada jatah preview ke-1 & ke-2.

**Tampilan:** Strip kuota tipis (Sisa 1 bacaan bebas iklan 7 hari), pemutar Audio Berita, kotak Poin Kunci 2 Menit terbuka penuh, tombol Aa (ukuran font & mode gelap), bacaan 1 halaman utuh nol iklan, dan Lini Masa Isu.

**Aturan Kuota:** Baru terpotong jika scroll ≥ 25% atau baca ≥ 20 detik.

</aside>

<aside>
📱

**Layar 3: Value-Contrast Paywall**

**Pemicu:** Scroll ≥ 80% di artikel ke-2 atau klik artikel ke-3.

**Copy Nilai:** "4 menit baca utuh • 0 iklan • 0 halaman terpotong."

**Paket & Bayar:** Pilihan Starter Pass 14 Hari (Rp15.000), Pelajar (Rp20.000/bln via .ac.id), & Bulanan (Rp49.000) + tautan Kompas One, bayar in-app 1-klik (QRIS/GoPay/OVO/Dana).

**Trust Strip (3 Centang Hijau):** Aktif < 3 detik • Batal 1-klik di aplikasi • Pengingat otomatis H-3.

</aside>

### Pemetaan Solusi ke 4 Akar Masalah

| Masalah Teridentifikasi | Fitur / Perbaikan Spesifik di MVP |
| --- | --- |
| Pre-Purchase Shock & Harga (57,1%) | Kuota one-time onboarding 2 artikel utuh (7 hari) + Starter Pass Rp15rb & Student Tier Rp20rb. |
| Gagal Sinkronisasi & Bayar (23,2%) | Real-Time Entitlement Sync (< 3 detik pasca-bayar), perbaikan deep-link notifikasi, dan in-app checkout QRIS/e-wallet. |
| UX & Pemisahan Paket (12,5%) | Flag `is_active_subscriber = true` mematikan seluruh banner promo + tautan edukasi bundling Kompas One. |
| Friksi Unsubscribe (7,1% | 144 👍) | Tombol 1-Click Cancel self-service di menu Profil + notifikasi otomatis H-3 sebelum auto-renewal. |
- 📋 Non-Goals & Penanganan Edge Cases
    
    **Non-Goals (Fase MVP):** Tidak menghapus iklan di Kompas.com bagi pembaca gratis; arsip ePaper dan eBook tetap eksklusif bagi pelanggan berbayar; kuota 2 artikel bersifat one-time onboarding (bukan jatah gratis bulanan).
    
    **Edge Cases:** Status langganan disimpan di server berdasarkan `user_id` agar tetap aktif usai instal ulang aplikasi; webhook payment gateway memperbarui token akses dalam < 3 detik tanpa re-login; kuota preview diikat ke akun terverifikasi + device cap untuk mencegah penyalahgunaan multi-akun.
    

---

## 4. A/B Test Plan, Metrics & Rollout Priorities

<aside>
🧪

**Populasi:** 100% pengunjung baru non-pelanggan (organic search, media sosial, dan segmen power readers Kompas.com) • **Alokasi:** Split acak 50% Control (hard paywall saat ini) vs. 50% Treatment (Konteks Utuh) • **Durasi:** 28 hari (14 hari akuisisi + 14 hari observasi; p-value < 0,05, power 80%).

</aside>

| Kategori | Metrik Evaluasi | Target / Ambang Aman |
| --- | --- | --- |
| 🟦 Primary | 14-Day Visitor-to-Paid Conversion Rate & Registration-to-Paid Rate | Naik +15% s.d. +25% relatif terhadap Control |
| 🟦 Primary (Business) | Net ARPU (Gabungan Ad Revenue + Subscription pada kohort internal funnel) | Positif bersih (incremental subscription revenue > lost ad impressions) |
| 🟨 Secondary | Soft-Gate Registration Rate, Preview Completion (≥80%), Audio Adoption | Completion Rate minimal 55% pada 2 artikel preview |
| 🟥 Guardrail | Payment-to-Access Sync Failure Rate | Di bawah 0,5% dari seluruh transaksi sukses |
| 🟥 Guardrail | Month-2 Churn, Existing Sub Cancellation, & Kompas.com Casual Ad Revenue | Churn ≤ +5 pp; nol kanibalisasi pelanggan lama maupun trafik iklan kasual |

### Urutan Rollout Berbasis Risiko

- **Fase 1 : Trust Foundation** (Minggu 1–2, 100% Pengguna): Rilis Real-Time Sync < 3 detik, suppress promo akun aktif, 1-Click Cancel, dan pengingat H-3 terlebih dahulu agar keran akuisisi tidak bocor.
- **Fase 2 : Growth A/B Test** (Minggu 3–6): Canary release 10% (Minggu 3) → A/B Test penuh 50/50 (Minggu 4–6) untuk Guided Value Preview, Contextual Kompas.com Upsell, & Starter/Student Pass.

### Mitigasi Risiko Utama

- **Anti-Kanibalisasi & Bypass:** Kuota 2 artikel bersifat one-time onboarding terikat akun terverifikasi + device cap; upsell Kompas.com dibatasi hanya untuk power readers; arsip ePaper tetap eksklusif berbayar.
- **Efisiensi Redaksi:** Pada fase MVP, Poin Kunci 2 Menit cukup diterapkan pada 5–10 artikel unggulan/hari berbantuan draf AI yang disunting cepat editor.

---

## 5. Research Limitations & Technical Appendix

- ⚠️ Research Limitations & Validasi Lanjutan
    
    **Perbedaan Rentang Waktu Sampel:** Penyetaraan n = 179 menghasilkan rentang tanggal berbeda antar aplikasi (Okezone & Bisnis.com sejak 2015 vs. detikcom 2025–2026) akibat perbedaan volume pengguna aktif aplikasi.
    
    **Cakupan Data Publik:** Analisis bersumber dari ulasan Android Google Play Store (belum mencakup data mobile web & funnel internal). Validasi lanjutan disiapkan melalui Side-by-Side Web Audit serta eksperimen A/B test 28 hari di atas.
    

<aside>
🔗

**Repositori GitHub & Bukti Eksekusi:** github.com/Rayy-sa

- Skrip Python Scraping, Auto-Balance & Visualisasi Matplotlib/Seaborn
- Dataset Seimbang: `ulasan_keluhan_balanced179_raw.csv` (1.253 keluhan)
- Tabel Audit Manual: `audit_manual_56_paywall_kompasid.csv` (56 keluhan Paywall Kompas.id)
</aside>

Bash
# 1. Pasang dependensi
pip install -r requirements.txt

# 2. Tarik data & auto-balance
python src/01_scrape_and_balance.py

# 3. Generate seluruh 5 grafik clean
python src/02_generate_charts.py