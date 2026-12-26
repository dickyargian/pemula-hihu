# 📖 Panduan Penggunaan Lengkap — Pemula Hihu (Antigravity S2 Starter Pack)

Selamat datang! Panduan ini dibuat khusus supaya kamu **langsung bisa memakai semua kemampuan Antigravity tanpa pusing menghafal perintah teknis**.

---

## 1. Kunci Utama: Kamu TIDAK Perlu Memanggil Skill Satu per Satu!

Banyak pemula mengira kalau punya 95 skill berarti harus hafal nama-nama seperti `/deep-research`, `/indonesian-academic-writing`, `/ppt-master`, atau `/knime-master`. **TIDAK PERLU!**

Di paket ini, sudah aktif **3 sistem otomatis** di balik layar:

### A. Auto-Superpowers (Otak Perencana & Penjaga Kualitas Otomatis)
Setiap kali kamu memberi tugas yang cukup besar (bikin makalah, riset, olah data, bikin aplikasi, debugging), agent otomatis menerapkan alur kerja profesional:
1. **Brainstorming (Klarifikasi Dulu):** Jika permintaanmu masih umum, agent akan bertanya singkat dulu agar hasilnya tepat sasaran.
2. **Writing Plans:** Agent menyusun langkah kerja sebelum mengubah file.
3. **Eksekusi Terstruktur:** Agent mengerjakan secara rapi, bahkan bisa memecah tugas besar ke beberapa sub-agent secara paralel.
4. **Verification Before Completion:** Agent tidak asal bilang "sudah selesai" — ia akan mengecek hasil nyatanya dulu.

### B. Auto-Agent Reach (Mata Otomatis untuk Link & Platform Eksternal)
Setiap kali kamu menempelkan link atau meminta informasi dari luar — misalnya **video YouTube (ambil transkrip/ringkasan), thread X/Twitter, diskusi Reddit, repo GitHub, berita, atau artikel web** — agent otomatis mengaktifkan `agent-reach` untuk membacanya.
- **100% Aman (*Read-Only*):** Agent hanya membaca, tidak pernah posting, like, komentar, atau meminta password/cookie akun kamu.

### C. Auto Skill-Router (Pemilih Skill Otomatis)
Paket ini punya **75 Active Skills** (langsung dikenal agent) dan **20 Vault Skills** (disimpan rapi agar hemat token, lalu dipanggil hanya saat dibutuhkan).
- Cukup tulis kebutuhanmu dalam bahasa Indonesia sehari-hari.
- Agent akan otomatis memilih skill aktif yang cocok, atau menjalankan `skill-router search "<topik>"` untuk memuat skill khusus dari vault (misalnya `statsmodels`, `polars`, `pyzotero`, `scikit-learn`) saat diperlukan.

> **Kapan boleh memanggil manual?** Kalau kamu ingin hasil dengan gaya spesifik, kamu tetap boleh menyebutnya, misalnya: *"pakai skill `ppt-master` untuk bikin slide ini"* atau *"cek dengan `skill-router search statistik`"*. Tapi untuk sehari-hari, cukup ngobrol biasa!

---

## 2. Obsidian Second Brain: Kenapa Agent Kamu Makin Lama Makin Pintar?

Salah satu fitur terkuat di paket ini adalah **memori jangka panjang otomatis** yang tersimpan rapi di komputer kamu sendiri (`%USERPROFILE%\ObsidianVault`) dalam format Markdown.

### Bagaimana Cara Kerjanya?
1. **Auto-Sync Python di Background (`obsidian_autosync.py`) — 0 Token & Otomatis!**
   - Saat `setup.ps1` dijalankan, Windows otomatis membuat jadwal senyap bernama **`AntigravityObsidianAutoSync`**.
   - Setiap **5 menit**, skrip Python berjalan diam-diam di background (`pythonw.exe`, tanpa pop-up jendela hitam, **tidak memakan token AI sama sekali**).
   - Semua percakapan pentingmu di Antigravity otomatis dirapikan menjadi catatan di:
     - `ObsidianVault\05-Daily-Logs\chats\` (arsip per sesi chat)
     - `ObsidianVault\05-Daily-Logs\YYYY-MM-DD.md` (indeks harian)
   - **Aman:** API key, token GitHub, atau webhook yang tidak sengaja muncul di chat otomatis disensor (`[REDACTED]`).

2. **Siklus Belajar Otomatis (`obsidian_bridge.py`):**
   - **Mengingat (Recall):** Sebelum mengerjakan tugas lanjutan, agent otomatis mencari catatan lama di vault kamu dengan `obsidian-bridge search "<topik>"`. Jadi ia ingat proyek tesis kamu, preferensi gaya tulisanmu, atau error yang pernah diselesaikan kemarin.
   - **Menyimpan Pembelajaran (Learn):** Setelah menyelesaikan riset besar, proyek, atau menemukan solusi penting, agent otomatis mencatatnya ke folder yang sesuai:
     - `01-Projects/` — Tugas kuliah, tesis, dan proyek aktif.
     - `02-Deep-Research/` — Ringkasan jurnal, literatur, dan riset mendalam.
     - `03-Architecture/` — Desain sistem dan arsitektur teknis.
     - `04-AI-Learnings/` — Preferensi gaya kerjamu, template berhasil, dan solusi bug.
     - `05-Daily-Logs/` — Log harian & arsip chat otomatis.

### Cara Melihatnya di Obsidian
1. Buka aplikasi **Obsidian**.
2. Pilih **Open folder as vault** -> pilih folder `C:\Users\<NamaUserKamu>\ObsidianVault`.
3. Buka `00-Index/Home.md` atau tekan **`Ctrl + G`** untuk melihat **Graph View** (jaringan pengetahuan kamu & AI yang makin hari makin kaya!).

---

## 3. Peta Lengkap Skills & Tools (Sesuai Kebutuhan Kamu)

Kamu tidak perlu menghafalnya — cukup lihat tabel ini untuk tahu apa saja yang bisa kamu minta ke Antigravity:

### A. Riset & Tugas Kuliah S2
- **Kemampuan:** Mencari paper (arXiv/OpenAlex), review jurnal, menyusun tinjauan pustaka, mengunduh bukti sitasi asli (PDF/screenshot), mengecek validitas sitasi & BibTeX, menulis makalah akademik Bahasa Indonesia atau Inggris yang bebas gaya bahasa "AI banget" (*anti-slop*).
- **Tools pendukung:** `paper-search`, `citation-management`, `academic-assignment-evidence`, `indonesian-academic-writing`, `deep-research`, `unslop`.

### B. Presentasi & Dokumen Office (Word, Excel, PowerPoint, PDF)
- **Kemampuan:** Membuat deck presentasi 16:9 yang rapi (bisa diedit di PowerPoint/Canva), membuat/mengedit file `.docx`, `.xlsx` (lengkap dengan rumus), mengekstrak atau menggabungkan `.pdf`, serta membuat diagram alur/arsitektur (Mermaid) dan infografis.
- **Tools pendukung:** `ppt-master`, `anti-slop-presentation`, `officecli`, `docx`, `xlsx`, `pdf`, `markdown-mermaid-writing`.

### C. Olah Data, Statistik & Machine Learning
- **Kemampuan:** Eksplorasi data (EDA), uji hipotesis, regresi/statistik (`statsmodels`), olah tabel besar (`polars`), visualisasi publikasi (`matplotlib`, `seaborn`), analisis jaringan (`networkx`), pemodelan ML (`scikit-learn`, `shap`), hingga workflow **KNIME** (`knime-master`).
- **Catatan:** Sebagian besar skill statistik/ML berada di `skills-vault` dan akan dimuat otomatis oleh `skill-router` saat kamu memintanya!

### D. Coding, Debugging & Review Kode
- **Kemampuan:** Merancang arsitektur, membuat rencana implementasi, menulis kode rapi + tes otomatis (TDD), melacak akar bug secara sistematis, dan audit keamanan kode.
- **Tools pendukung:** `superpowers`, `code-index`, `ast-skeleton`, `graphify`, `gitingest`, `semgrep`.

### E. Memori, Hemat Token & Riset Web
- **Kemampuan:** Menghemat pemakaian token terminal (`rtk`), memetakan folder/proyek besar jadi knowledge graph (`graphify`), menganalisis konten YouTube/Reddit/X/web (`agent-reach`), dan sinkronisasi catatan otomatis (`obsidian-bridge`, `obsidian-autosync`).

---

## 4. Contoh Prompt Siap Pakai (Tinggal Tiru & Ubah Topiknya!)

Cukup ketik dengan bahasa sehari-hari seperti contoh berikut:

### Riset & Makalah S2
1. *"Carikan 10 paper terbaru (2023–2026) tentang adopsi AI di UMKM Indonesia, buatkan tabel matriks literaturnya, dan simpan ringkasannya ke Obsidian di folder Deep Research."*
2. *"Bantu aku menyusun makalah S2 bahasa Indonesia tentang [topik], pastikan sitasinya valid, ada bukti sumber aslinya, dan bahasanya natural akademik (tidak kaku seperti AI)."*
3. *"Tolong review draft Bab 2 tesis aku di file `bab2.docx`, cek alur argumennya, konsistensi sitasi, dan perbaiki kalimat yang terlalu bertele-tele."*

### Presentasi & Dokumen
4. *"Buatkan presentasi PowerPoint 10 slide yang rapi dan bisa diedit dari file `laporan.pdf` ini, fokus ke temuan utama dan rekomendasi."*
5. *"Rapikan data di `data_kuesioner.xlsx`, buatkan sheet ringkasan deskriptif pakai rumus Excel asli, lalu tampilkan grafik perbandingannya."*

### Olah Data & KNIME
6. *"Aku punya dataset `survei.csv`. Tolong bantu eksplorasi data (EDA), cek outlier & missing values, lalu sarankan uji statistik yang paling tepat."*
7. *"Bantu aku merancang workflow KNIME untuk membersihkan data transaksi dan memprediksi churn pelanggan."*

### Link Eksternal (Auto-Agent Reach)
8. *"Tolong rangkum poin penting dari video YouTube ini: [tempel link YouTube], lalu simpan catatannya ke Obsidian."*
9. *"Cek tren diskusi terbaru di Reddit dan GitHub tentang [topik] dalam 30 hari terakhir."*

### Memori Obsidian & Kebiasaan Pintar
10. *"Cari di Obsidian catatan kita sebelumnya tentang [topik/mata kuliah], lalu lanjutkan dari poin terakhir."*
11. *"Ingat ya untuk ke depannya: setiap aku minta bikin laporan kuliah, pakai gaya sitasi APA 7 dan simpan file hasilnya di folder `Tugas` — tolong catat preferensi ini ke Obsidian."*

### Coding
12. *"Aku mau bikin skrip Python untuk [tujuan]. Jangan langsung koding dulu — tanyakan detail yang kurang jelas dan buatkan rencananya dulu ya."*

---

## 5. Perintah Terminal Berguna (Opsional — Bisa Juga Minta Agent yang Jalankan)

Kamu jarang perlu mengetik ini sendiri karena agent bisa menjalankannya untukmu, tapi bagus untuk diketahui:

| Perintah | Fungsi |
| :--- | :--- |
| `skill-router list` | Melihat ringkasan jumlah active skills & vault skills |
| `skill-router search <kata>` | Mencari skill berdasarkan topik (mis. `skill-router search statistik`) |
| `obsidian-bridge status` | Mengecek status vault & jumlah catatan per folder PARA |
| `obsidian-bridge search <kata>` | Mencari catatan di ObsidianVault |
| `obsidian-bridge log "<pesan>"` | Mencatat log harian manual ke `05-Daily-Logs/` |
| `obsidian-bridge audit-graph` | Mengecek apakah ada wikilink `[[...]]` yang rusak |
| `obsidian-autosync status` | Mengecek status jadwal auto-sync 5 menit & jumlah chat tersinkron |
| `obsidian-autosync sync` | Memaksa sinkronisasi chat ke Obsidian sekarang juga |
| `rtk gain` | Melihat berapa banyak token yang berhasil dihemat (jika `rtk` terpasang) |

---

## 6. Troubleshooting Singkat

- **Perintah `skill-router` / `obsidian-bridge` tidak dikenali di terminal?**
  -> Tutup dan buka ulang terminal/Antigravity setelah menjalankan `setup.ps1` agar `PATH` baru aktif.
- **`obsidian-autosync` tidak jalan saat setup?**
  -> Pastikan Python 3.11+ sudah terpasang dan tercentang *Add Python to PATH*. Setelah itu jalankan ulang:
  ```powershell
  obsidian-bridge init
  obsidian-autosync install-task --minutes 5
  ```
- **Ingin menonaktifkan sementara auto-sync Obsidian?**
  -> Buka *Task Scheduler* di Windows -> cari tugas **`AntigravityObsidianAutoSync`** -> klik kanan *Disable*.
- **Ingin memperbarui paket ini di masa depan?**
  -> Cukup bilang ke Antigravity: *"Tolong `git pull` repo `pemula-hihu` dan jalankan ulang `setup.ps1`."*
