# Pemula Hihu — Antigravity S2 Starter Pack

Paket kurasi **skills, rules, dan CLI tools** untuk akun Antigravity baru (khususnya mahasiswa S2 / pascasarjana untuk riset, penulisan akademik, olah data, dan coding) yang berfokus pada **memori jangka panjang (Obsidian + AgentMemory)** dan **efisiensi token (RTK + Graphify)**.

---

## Isi Paket

1. **`skills/` (75 skill aktif):**
   * **Core & Meta:** `superpowers`, `using-superpowers`, `using-agent-skills`, `context-engineering`, `graphify`, `caveman`, `continuous-alignment`, `catalog`
   * **Riset & Akademik S2:** `deep-research`, `research`, `academic-research-skills`, `citation-management`, `peer-review`, `academic-paper-reviewer`, `academic-assignment-evidence`, `indonesian-academic-writing`, `scientific-writing`, `unslop`, `antislop-copywriting`, `human-voice`, `extract-human-voice`, `scientific-visualization`, `scientific-slides`, `markdown-mermaid-writing`, `anti-slop-presentation`, `html-ppt`, `ppt-master`, `infographics`, `officecli`, `docx`, `pdf`, `xlsx`, `agent-reach`, `last30days`
   * **Olah Data:** `knime-master`
   * **Coding & Engineering:** `brainstorming`, `plan`, `writing-plans`, `executing-plans`, `spec`, `subagent-driven-development`, `incremental-implementation`, `ponytail*`, `karpathy-guidelines`, `code-review-and-quality`, `code-simplification`, `codebase-design`, `api-and-interface-design`, `tdd`, `diagnose`, `systematic-debugging`, `verify`, `git-workflow-and-versioning`, `using-git-worktrees`, `setup-pre-commit`, `doc-lookup`, `commit-security-scan`, `security-review`
2. **`skills-vault/` (20 skill on-demand via `skill-router`):**
   * `statistical-analysis`, `statistical-power`, `exploratory-data-analysis`, `experimental-design`, `literature-review`, `pyzotero`, `polars`, `dask`, `statsmodels`, `matplotlib`, `seaborn`, `networkx`, `geopandas`, `scikit-learn`, `shap`, `umap-learn`, `pytorch-lightning`, `transformers`, `timesfm-forecasting`, `pymc`
3. **`rules/` (14 modular rules):**
   * Aturan PRAR, `skill-router`, token hygiene (`rtk`), Obsidian Second Brain, anti-slop, dan academic evidence.
4. **`bin/` (28 skrip portabel `.py` & `.bat`):**
   * Wrapper untuk `obsidian-bridge`, `obsidian-search`, `obsidian-autosync`, `agentmemory-daemon`, `skill-router`, `code-index`, `ast-skeleton`, `paper-search`, `ldr`, `graphify`, `gitingest`, `repomix`, `officecli`, `agent-reach`, `ref-radar`, dll.
5. **`obsidian-template/`:**
   * Struktur folder PARA siap pakai untuk `ObsidianVault`.

---

## Prasyarat (Install Terlebih Dahulu)

Pastikan aplikasi berikut sudah terpasang di Windows:

1. **Git** — https://git-scm.com/downloads
2. **Python 3.11+** (centang *Add Python to PATH* saat install) — https://www.python.org/downloads/
3. **Node.js LTS (termasuk `npm` / `npx`)** — https://nodejs.org/
4. **Obsidian** — https://obsidian.md/ (untuk Second Brain)
5. **Antigravity** (sudah login dengan akun Google baru)

---

## Langkah 1: Clone & Jalankan `setup.ps1`

Buka **PowerShell** dan jalankan:

```powershell
git clone https://github.com/dickyargian/pemula-hihu.git
cd pemula-hihu
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

Skrip `setup.ps1` akan otomatis:
* Menyalin `skills/`, `skills-vault/`, `rules/`, dan `bin/` ke `%USERPROFILE%\.gemini\...`
* Membuat struktur folder `ObsidianVault` di `%USERPROFILE%\ObsidianVault` (tanpa menimpa catatan yang sudah ada)
* Menambahkan `%USERPROFILE%\.gemini\antigravity\bin` ke User `PATH`

> **Penting:** Tutup dan buka ulang terminal setelah langkah ini agar `PATH` baru terbaca.

---

## Langkah 2: Install CLI Tools Pendukung (Hemat Token, Riset, & Kualitas)

File `.exe` besar dan package eksternal tidak dimasukkan ke repo GitHub. Install sesuai kebutuhan melalui PowerShell:

### A. Hemat Token & Knowledge Graph (Sangat Disarankan)
```powershell
# 1. RTK (Rust Token Killer) - unduh binary rtk.exe dari release resmi RTK dan taruh di:
#    %USERPROFILE%\.gemini\antigravity\bin\rtk.exe
#    lalu jalankan:
rtk init --agent antigravity
rtk gain

# 2. Graphify & Gitingest & Repomix
pip install graphify gitingest
npm install -g repomix
```

### B. Memori, Riset Akademik & Penulisan
```powershell
# AgentMemory & Paper Search / Local Deep Research
pip install agentmemory arxiv requests

# Vale (Prose anti-slop checker) - via winget atau scoop
winget install errata-ai.Vale
```

### C. Coding, Security & Dokumen
```powershell
# Semgrep (SAST security scan) & Office CLI dependencies
pip install semgrep python-docx pypdf openpyxl
```

---

## Langkah 3: Hubungkan Obsidian Vault

1. Buka aplikasi **Obsidian**.
2. Pilih **Open folder as vault**.
3. Arahkan ke `%USERPROFILE%\ObsidianVault`.
4. Uji koneksi bridge dari terminal:
   ```powershell
   obsidian-bridge status
   obsidian-bridge daily "Inisialisasi Second Brain S2 dengan Antigravity"
   ```

---

## Langkah 4: Aktifkan Plugin Marketplace di Antigravity

Di dalam Antigravity, buka **Plugins Manager** lalu aktifkan & login dengan akun Google/Canva masing-masing untuk plugin berikut:
* **Google Workspace:** `gdocs`, `gdrive`, `gsheets`, `gslides`, `gmail`
* **Browser & Web Debugging:** `chrome-devtools`
* **Desain & Presentasi (opsional):** `canva`

---

## Langkah 5: Verifikasi Cepat

Jalankan perintah berikut di terminal baru untuk memastikan semua komponen siap:

```powershell
rtk --version
skill-router list
obsidian-bridge status
```

Untuk memuat skill tambahan dari `skills-vault` saat dibutuhkan (misal untuk olah data):
```powershell
skill-router load polars
skill-router load statistical-analysis
```
