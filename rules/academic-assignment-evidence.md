# Kebijakan Tugas Kuliah, Bukti Sitasi Lokal & Struktur Folder per Tugas

Berlaku untuk **seluruh bidang mata kuliah** (Manajemen Keuangan, Akuntansi, Ekonomi, Riset Ilmiah, dan tugas akademik lainnya):

1. **Folder Khusus per Judul Tugas Langsung di Folder Dokumen Pengguna**:
   - Setiap tugas baru **wajib** ditempatkan langsung di folder Dokumen pengguna: `%USERPROFILE%\Documents\Tugas_Kuliah\<Judul_Tugas>\` (bukan di dalam folder internal `.gemini`), agar mudah dibuka langsung melalui File Explorer.
   - Dokumen utama (`Makalah_*.docx`, `Makalah_*.pdf`, `DAFTAR_SUMBER.md`, dan skrip perhitungan) diletakkan di root `<Judul_Tugas>/`.
   - Seluruh bukti sitasi ditempatkan di `<Judul_Tugas>/sumber/` dalam subfolder terstruktur bernomor urut (`01_laporan_resmi_dan_idx/`, `02_jurnal_dan_buku/`, `03_data_pasar_dan_komparasi/`, `04_berita_dan_makroekonomi/`).

2. **Unduh & Buktikan Semua Sitasi (Zero-Fabrication Mandate)**:
   - Prioritaskan sumber otoritatif beragam sesuai relevansi: **jurnal ilmiah (PDF + DOI)**, **literatur teori keuangan klasik (MM 1958, Jensen-Meckling 1976, Myers-Majluf 1984, Altman 2005)**, **dataset Damodaran NYU Stern (`.xls`/`.xlsx` WACC, Beta, ERP, Margin)**, **data historis pasar `yfinance` (`.csv` saham, IHSG, *peers*, komoditas, kurs, UST)**, **regulasi resmi (POJK/UU/Kemenhub/BI/BPS dalam PDF)**, **laporan keuangan/IDX & *peers* (PDF)**, **data saham StockAnalysis / Yahoo Finance (`.png`)**, dan **berita valid (`.png` + `.txt`)**.
   - **Jurnal, buku, regulasi, & laporan resmi** disimpan sebagai file **PDF asli** (atau `.xls`/`.csv` untuk dataset). **Berita, siaran pers, & data saham web** wajib ditangkap dalam bentuk **potret layar penuh (`full-page screenshot` `.png`)** secara *headless* di latar belakang.
   - **Verifikasi sebelum mengutip**: Baca/periksa isi file PDF dan lihat screenshot PNG terlebih dahulu. Hapus dan dilarang keras mengutip file yang gagal unduh (403/404) atau angka yang tidak terverifikasi langsung dari file unduhan.
   - Rujuk prosedur teknis lengkap di skill `academic-assignment-evidence`.

3. **Standar Pengiriman ke Discord & Google Drive**:
   - Untuk pengiriman lintas perangkat ke Mac lewat Discord (`#file-tugas`), **kirim makalah dalam bentuk Word mentah (`.docx`) saja**, lalu unggah seluruh folder `sumber/` utuh ke Google Drive (`Tugas_Kuliah_Workspace/<Judul_Tugas>/sumber/`) dan sertakan **link Google Drive-nya** di pesan Discord.

4. **Standar Penyaji Lanjutan (Makalah 5 Bab, PPTX Canva-Editable, & Defense Pack)**:
   - **Makalah Penyaji (Maks. 15 Halaman):** Gunakan cover resmi MMT ITS (logo ITS kiri atas, pita biru `#0066B2`, `MANAJEMEN KEUANGAN (A)`, `KELOMPOK A4` dengan 4 nama & NIM anggota, `Pengajar: Dr. Wisudanto, SE, MM, CFP`), serta struktur **5 Bab** (`BAB I Pendahuluan` + konteks makro & tabel ringkasan, `BAB II Landasan Teori` + simulasi Monte Carlo 10.000 iterasi, `BAB III Profil & Benchmarking Damodaran/Peers`, `BAB IV Pembahasan` + uji silang multi-model, `BAB V Kesimpulan` + Matriks 5 Dimensi) + `DAFTAR PUSTAKA` + `LAMPIRAN`.
   - **PPTX (10 Slide *Canva-Editable*) & Bahan Bacaan:** Pertahankan 4 nama & NIM Kelompok A4 di Slide 1, gunakan palet *Royal Indigo/Deep Navy*, bilah navigasi 5 tab bawah, grafik multi-panel 300 DPI, serta siapkan dokumen Word **Bahan Bacaan per Slide & *Defense Playbook*** (Q&A antisipasi sanggahan) bila diperlukan.
   - **Manajemen Versi Google Drive:** Saat mengunggah revisi, unggah ke folder ID yang sama dan **pindahkan file versi lama ke *Trash*** agar tidak ada file duplikat.

5. **Orkestrasi Default (1 Kanal = 1 Agen, Tanpa Digabung) & Pembagian Model**:
   - Setiap tugas baru otomatis dijalankan dengan pola **Orchestrator + subagent paralel spesialis** sejak langkah pertama. **Dilarang menggabungkan dua jenis pencarian ke dalam satu agen.**
   - **Lapisan 1 (Python, 0 token):** Inisialisasi folder & `evidence_collector.py batch-collect` / `stock-chart`.
   - **Lapisan 2 (6 Agen Pencarian Spesialis Paralel via `invoke_subagent`, masing-masing `Model: flash`):**
     - **Agen 1 â€” Laporan Keuangan & *Peers* (`01_`):** Khusus laporan keuangan emiten, keterbukaan informasi, & *annual report peers* regional/global.
     - **Agen 2 â€” Regulasi & Kebijakan (`01_`):** Khusus PDF regulasi resmi (UU, POJK, Kemenhub/ESDM, Laporan BI, & BRS BPS).
     - **Agen 3 â€” Jurnal & Literatur Klasik (`02_`):** Khusus jurnal ber-DOI, paper teori klasik, & buku teks terbuka.
     - **Agen 4 â€” Dataset Damodaran (`02_`):** Khusus unduh & ekstrak metrik industri/CRP/ERP/WACC/Beta dari Damodaran NYU Stern.
     - **Agen 5 â€” Data Pasar & *Time-Series* (`03_`):** Khusus *screenshot* StockAnalysis/Yahoo Finance & CSV `yfinance` (emiten, IHSG, *peers*, komoditas, kurs, UST).
     - **Agen 6 â€” Berita & Rilis Resmi (`04_`):** Khusus *full-page screenshot* + teks berita ekonomi valid & *press release* resmi.
   - **Lapisan 3 (2 Agen Analitis & Audit Presisi Tinggi â€” wajib pakai `Argon` / `gemini-4-argon-medium` via `swarm`, atau `Model: pro` bila via `invoke_subagent`):**
     - **Agen 7 â€” Kuantitatif & Simulasi (`gemini-4-argon-medium`):** `hitung.py`, uji silang multi-model, simulasi Monte Carlo 10.000 iterasi, & grafik multi-panel 300 DPI.
     - **Agen 8 â€” Verifikator (`gemini-4-argon-medium`):** Audit silang 100% angka, sitasi, & batas halaman terhadap isi file `sumber/`.
   - **Orchestrator (Model Utama pilihan pengguna):** Memecah brief tiap agen, menyusun Makalah `.docx`/`.pdf`, PPTX, & Bahan Bacaan, lalu mengunggah ke Google Drive (hapus versi lama) dan mengirim ke Discord `#file-tugas`.

6. **Sinkronisasi Otomatis ke Obsidian Second Brain (Wajib Tiap Update SOP)**:
   - Setiap kali tata cara, struktur, pembagian agen, atau standar pengerjaan tugas ini diperbarui atau ditambah aturannya, agent **wajib** langsung menyinkronkan perubahan tersebut ke:
     1. Catatan SOP hidup di Obsidian Vault: `%USERPROFILE%\ObsidianVault\04-AI-Learnings\SOP-Tugas-Kuliah-Multi-Agent-Argon.md` (perbarui isi & tambahkan entri di bagian *Changelog* beserta tanggal `updated`).
     2. Log harian di `%USERPROFILE%\ObsidianVault\05-Daily-Logs\YYYY-MM-DD.md` dengan tautan `[[04-AI-Learnings/SOP-Tugas-Kuliah-Multi-Agent-Argon]]`.
     3. File rule & skill (`~/.gemini/config/rules/academic-assignment-evidence.md` dan salinan di `antigravity-setup-gacor`) agar memori lokal Obsidian dan rule sistem selalu 100% sinkron.
