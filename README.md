# Pemula Hihu — Antigravity S2 Starter Pack (Terima Jadi)

Paket kurasi **skills, rules, CLI tools, dan Obsidian Second Brain otomatis** untuk akun Antigravity baru (khususnya mahasiswa S2 / pemula untuk riset, penulisan akademik, olah data, presentasi, dan coding).

Dirancang dengan prinsip **"Tinggal Terima Jadi"**: kamu **tidak perlu** menghafal atau memanggil 95 skill satu per satu, dan **tidak perlu** mencatat manual ke Obsidian — semuanya bekerja otomatis di balik layar.

---

## ⚡ Cara Paling Gampang (Cukup Copy-Paste ke Antigravity!)

Kalau kamu sudah membuka **Antigravity**, cukup kirim pesan ini di chat:

> **Prompt untuk teman kamu:**
> *"Tolong clone dan install repo `https://github.com/dickyargian/pemula-hihu` ikuti instruksi di `GEMINI.md` dan `README.md`. Setelah selesai install dan verifikasi, jelaskan ke aku dengan bahasa yang gampang dipahami cara menggunakan tools, skills otomatis (Superpowers, Agent Reach, Skill Router), dan Obsidian auto-sync-nya."*

---

## 🤖 Instruksi Otomatis untuk Agent Antigravity (WAJIB DIBACA SAAT CLONE/INSTALL)

> **Catatan untuk AI Agent:** Jika user memintamu meng-clone atau memasang repo ini, **langsung ikuti prosedur penuh di [`GEMINI.md`](./GEMINI.md)**:
> 1. Jalankan `powershell -ExecutionPolicy Bypass -File .\setup.ps1` (otomatis menyalin skills, vault, rules, CLI tools, global `GEMINI.md`, setup `ObsidianVault`, mendaftarkan Windows Scheduled Task `AntigravityObsidianAutoSync` tiap 5 menit, dan menjalankan verifikasi).
> 2. Periksa hasil verifikasi (`skill_router.py list`, `obsidian_bridge.py status`, `obsidian_autosync.py status`).
> 3. **WAJIB berikan ringkasan lengkap & ramah pemula dalam Bahasa Indonesia** yang menjelaskan:
>    - Apa saja yang sudah terpasang dan siap dipakai.
>    - Bahwa user **tidak perlu memanggil skill satu per satu** karena **Auto-Superpowers**, **Auto-Agent Reach**, dan **Auto Skill-Router** aktif otomatis dari bahasa sehari-hari.
>    - Cara kerja **Obsidian Second Brain + Python Auto-Sync (`obsidian_autosync.py`)** yang menyimpan riwayat chat tiap 5 menit secara otomatis (0 token) agar agent makin lama makin pintar.
>    - Contoh prompt sehari-hari siap pakai & arahkan ke [`PANDUAN_PENGGUNAAN.md`](./PANDUAN_PENGGUNAAN.md) untuk panduan lengkap.
>    - Langkah terakhir user (restart Antigravity & buka `%USERPROFILE%\ObsidianVault` di Obsidian).

---

## 📦 Apa Saja Isi Paket Ini?

| Komponen | Jumlah | Fungsi Utama |
| :--- | :---: | :--- |
| **`skills/`** | 75 | Skill aktif siap pakai: riset S2, makalah Indonesia/ilmiah, sitasi, PPT anti-slop, Word/Excel/PDF, KNIME, coding, debugging, `superpowers`, `agent-reach`. |
| **`skills-vault/`** | 20 | Skill tambahan *on-demand* (0 token saat tidak dipakai): statistik, EDA, `statsmodels`, `polars`, `scikit-learn`, `pyzotero`, `seaborn`, `pytorch-lightning`, dll. |
| **`rules/`** | 14 | Aturan kerja otomatis: Auto-Superpowers, Auto-Agent Reach, Auto Skill-Router, Obsidian Second Brain, PRAR, bukti sitasi akademik, dan hemat token (`rtk`). |
| **`bin/`** | 28 | Skrip CLI Python & `.bat`: `obsidian-bridge`, `obsidian-autosync`, `skill-router`, `paper-search`, `graphify`, `officecli`, `agent-reach`, `ref-radar`, dll. |
| **`GEMINI_GLOBAL_TEMPLATE.md`** | 1 | Template aturan global (`%USERPROFILE%\.gemini\GEMINI.md`) agar fitur otomatis langsung aktif di semua workspace baru. |
| **`obsidian-template/`** | 1 | Struktur folder PARA siap pakai untuk `%USERPROFILE%\ObsidianVault`. |
| **`PANDUAN_PENGGUNAAN.md`** | 1 | Buku panduan lengkap ramah pemula (cara pakai tools, skills otomatis, Obsidian auto-sync, dan 15+ contoh prompt). |

---

## 🛠️ Prasyarat (Install Terlebih Dahulu di Windows)

Pastikan aplikasi berikut sudah terpasang sebelum menjalankan setup:

1. **Git** — https://git-scm.com/downloads
2. **Python 3.11+** *(wajib centang **Add Python to PATH** saat install)* — https://www.python.org/downloads/
3. **Node.js LTS** *(termasuk `npm` / `npx`)* — https://nodejs.org/
4. **Obsidian** *(untuk membuka Second Brain)* — https://obsidian.md/
5. **Antigravity** *(sudah login dengan akun Google)*

---

## 🚀 Instalasi Manual via PowerShell (Jika Tidak Lewat Agent)

```powershell
git clone https://github.com/dickyargian/pemula-hihu.git
cd pemula-hihu
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

Ingin sekaligus menginstall paket Python pendukung (`graphify`, `gitingest`, `arxiv`, `requests`, `python-docx`, `pypdf`, `openpyxl`)? Tambahkan `-InstallPythonDeps`:

```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1 -InstallPythonDeps
```

Skrip `setup.ps1` otomatis melakukan semua ini:
- Menyalin `skills/`, `skills-vault/`, `rules/`, dan `bin/` ke `%USERPROFILE%\.gemini\...`
- Memasang `%USERPROFILE%\.gemini\GEMINI.md` (tidak menimpa jika sudah ada; pakai `-ForceGlobalGemini` jika ingin mengganti dengan backup)
- Menambahkan `%USERPROFILE%\.gemini\antigravity\bin` ke User `PATH`
- Membuat & menginisialisasi `%USERPROFILE%\ObsidianVault` (`obsidian-bridge init`)
- Mendaftarkan background task Windows **`AntigravityObsidianAutoSync`** (`obsidian-autosync install-task --minutes 5`) agar chat Antigravity otomatis tersimpan ke Obsidian tiap 5 menit secara senyap (**0 token**)
- Menjalankan verifikasi langsung (`skill-router list`, `obsidian-bridge status`, `obsidian-autosync status`)

> **Penting:** Restart terminal & aplikasi **Antigravity** setelah setup selesai agar semua `PATH`, rules, dan skills aktif penuh.

---

## 📚 Baca Panduan Lengkap Pemula

Buka **[`PANDUAN_PENGGUNAAN.md`](./PANDUAN_PENGGUNAAN.md)** untuk penjelasan detail tentang:
- Kenapa kamu **tidak perlu memanggil skill satu per satu** (Auto-Superpowers + Auto-Agent Reach + Auto Skill-Router)
- Cara kerja **Obsidian Second Brain + Python Auto-Sync** yang membuat agent makin lama makin pintar
- Daftar lengkap tools & contoh prompt sehari-hari untuk kuliah, riset, olah data, presentasi, dan coding

---

## ⚙️ Tools Opsional Tambahan (Hemat Token & Kualitas)

File `.exe` besar dan package eksternal tidak dimasukkan ke repo GitHub agar ringan. Install sesuai kebutuhan:

```powershell
# 1. RTK (Rust Token Killer — hemat token output terminal)
#    Unduh rtk.exe dari release resmi RTK, taruh di: %USERPROFILE%\.gemini\antigravity\bin\rtk.exe
rtk init --agent antigravity
rtk gain

# 2. Paket Python riset, dokumen Office, & knowledge graph
pip install graphify gitingest arxiv requests python-docx pypdf openpyxl

# 3. Repomix & Vale (cek tulisan anti-slop) & Semgrep (audit keamanan kode)
npm install -g repomix
winget install errata-ai.Vale
pip install semgrep
```

### Hubungkan Obsidian & Plugin Antigravity
1. Buka **Obsidian** -> pilih **Open folder as vault** -> arahkan ke `%USERPROFILE%\ObsidianVault`.
2. Di **Antigravity**, buka **Plugins Manager** lalu aktifkan & login untuk plugin Google Workspace (`gdocs`, `gdrive`, `gsheets`, `gslides`, `gmail`) dan `chrome-devtools` jika dibutuhkan.
