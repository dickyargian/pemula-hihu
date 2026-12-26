# 🤖 Instruksi Otomatis untuk Agent Antigravity (Mode Terima Jadi)

Jika user meminta kamu untuk **clone, pull, atau install** repo `pemula-hihu` ini, jalankan prosedur **Terima Jadi** berikut secara lengkap agar user pemula tidak perlu setting manual satu per satu.

---

## Langkah 1: Jalankan Instalasi Otomatis (`setup.ps1`)
Jalankan perintah berikut di folder root repo ini:

```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
```

Skrip ini akan otomatis:
1. Menyalin **75 active skills** ke `%USERPROFILE%\.gemini\config\skills\`.
2. Menyalin **20 vault skills (on-demand)** ke `%USERPROFILE%\.gemini\antigravity\skills-vault\`.
3. Menyalin **14 modular rules** ke `%USERPROFILE%\.gemini\config\rules\` (termasuk `14-auto-superpowers-and-agent-reach.md` dan `08-obsidian-second-brain.md`).
4. Menyalin **28 skrip CLI portabel** ke `%USERPROFILE%\.gemini\antigravity\bin\` dan mendaftarkannya ke User `PATH`.
5. Memasang **`%USERPROFILE%\.gemini\GEMINI.md`** dari `GEMINI_GLOBAL_TEMPLATE.md` (jika belum ada) agar aktivasi otomatis aktif di semua workspace.
6. Menyiapkan folder **`%USERPROFILE%\ObsidianVault`** (struktur PARA) via `obsidian_bridge.py init`.
7. Mendaftarkan **Windows Scheduled Task `AntigravityObsidianAutoSync`** via `obsidian_autosync.py install-task --minutes 5` agar seluruh percakapan Antigravity otomatis tersimpan ke Obsidian setiap 5 menit secara senyap (`pythonw.exe`, **0 token**).
8. Menjalankan verifikasi cepat (`skill_router.py list`, `obsidian_bridge.py status`, `obsidian_autosync.py status`).

> Jika user juga ingin paket Python pendukung (riset paper, PDF/Word/Excel, Graphify), tawarkan atau jalankan dengan flag `-InstallPythonDeps`.

---

## Langkah 2: WAJIB Berikan Ringkasan & Panduan Pemula (Terima Jadi)
Setelah instalasi & verifikasi selesai, kamu **WAJIB** memberikan penjelasan lengkap dalam **Bahasa Indonesia yang santai, jelas, dan ramah pemula** kepada user. Sertakan semua poin berikut:

1. **Status Instalasi (Ringkasan Hasil):**
   - Laporkan apa saja yang berhasil dipasang berdasarkan output verifikasi nyata dari terminal (jumlah active skills, vault skills, rules, CLI tools, status ObsidianVault, dan status Scheduled Task `AntigravityObsidianAutoSync`).
   - Jika ada prasyarat yang belum ada (misalnya Python belum di PATH atau `rtk` belum dipasang), beritahu dengan jelas dan ringkas.

2. **Cara Pakai Skills Tanpa Ribet (TIDAK Perlu Panggil Satu-Satu!):**
   - Tegaskan ke user bahwa **dia tidak perlu menghafal 95 nama skill** atau mengetik `/nama-skill` satu per satu.
   - Jelaskan 3 mesin otomatis yang sudah aktif di balik layar:
     - **Auto-Superpowers**: Setiap kali user memberi tugas serius (riset, makalah, olah data, presentasi, coding), agent otomatis bertanya klarifikasi dulu bila perlu (`brainstorming`), membuat rencana (`writing-plans`), mengeksekusi rapi, lalu memverifikasi hasilnya.
     - **Auto-Agent Reach**: Setiap kali user menempelkan link YouTube, artikel, Reddit, X, GitHub, atau minta cari info eksternal, agent otomatis membaca kontennya secara aman (*read-only*).
     - **Auto Skill-Router**: Agent otomatis memilih skill paling cocok dari 75 active skills atau mencari di 20 vault skills (`skill-router search`) hanya dari kalimat biasa user.

3. **Cara Kerja Obsidian Second Brain (Kenapa Agent Makin Lama Makin Pintar):**
   - Jelaskan bahwa skrip Python `obsidian_autosync.py` sudah dijadwalkan berjalan **otomatis tiap 5 menit di background** (senyap, 0 token) untuk merapikan chat ke `%USERPROFILE%\ObsidianVault\05-Daily-Logs\chats\`.
   - Jelaskan bahwa agent juga otomatis mencari catatan lama (`obsidian-bridge search`) sebelum menjawab tugas baru dan menyimpan temuan/preferensi baru ke `04-AI-Learnings/`, `02-Deep-Research/`, dan `01-Projects/` — sehingga makin sering dipakai, agent makin paham konteks dan gaya kerja user.

4. **Contoh Prompt Siap Pakai (3–5 Contoh Nyata):**
   - Berikan contoh konkret bahasa sehari-hari untuk: riset/makalah S2, bikin presentasi PPT, olah data/statistik, analisis link YouTube/artikel, dan simpan/cari catatan di Obsidian.
   - Arahkan user untuk membaca `PANDUAN_PENGGUNAAN.md` di repo ini jika ingin melihat daftar lengkap tools & contoh prompt.

5. **Langkah Terakhir dari User (Cuma 2–3 Menit):**
   - **Restart Antigravity** (tutup & buka ulang) agar semua skills, rules, dan `PATH` baru terbaca.
   - **Buka aplikasi Obsidian** -> pilih *Open folder as vault* -> arahkan ke `%USERPROFILE%\ObsidianVault`.
   - *(Opsional)* Aktifkan plugin Google Workspace (`gdocs`, `gdrive`, `gsheets`, `gslides`, `gmail`) di **Plugins Manager** Antigravity.
