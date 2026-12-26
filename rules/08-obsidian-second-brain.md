# Obsidian Second Brain & Auto-Learning Protocol

## 1. Lokasi Vault & Struktur PARA
Basis pengetahuan bersama (Second Brain) antara user dan AI Agent berada di:
`%USERPROFILE%\ObsidianVault`

Struktur folder **PARA + LLM Wiki**:
- `00-Index/Home.md`: Peta utama (Map of Content) dan navigasi vault.
- `01-Projects/`: Catatan tugas kuliah, tesis, proyek aktif, dan roadmap.
- `02-Deep-Research/`: Sintesis literatur, ringkasan paper (arXiv/OpenAlex), dan hasil riset mendalam.
- `03-Architecture/`: Desain sistem, arsitektur kode, dan ADR.
- `04-AI-Learnings/`: Preferensi user, pola solusi bug, template berhasil, dan pembelajaran penting agar agent makin pintar.
- `05-Daily-Logs/`: Log aktivitas harian otomatis (`YYYY-MM-DD.md`) dan arsip chat otomatis (`05-Daily-Logs/chats/`).

---

## 2. Siklus Belajar Otomatis (Agar Agent Makin Lama Makin Pintar)
1. **Ingat Konteks Lama Sebelum Menjawab (Recall)**:
   - Sebelum memulai proyek, riset, atau tugas lanjutan, cari catatan terdahulu di vault:
     `obsidian-bridge search "<kata kunci>"`
   - Manfaatkan preferensi user, gaya penulisan, dan keputusan sebelumnya yang tersimpan di `04-AI-Learnings/` atau `01-Projects/`.
2. **Simpan Otomatis Tanpa Token (`obsidian-autosync`)**:
   - Skrip Python `obsidian_autosync.py` berjalan otomatis setiap 5 menit di background lewat Windows Task Scheduler (`AntigravityObsidianAutoSync`) menggunakan `pythonw.exe` (senyap, 0 token AI).
   - Setiap percakapan Antigravity otomatis dirapikan menjadi catatan Markdown di `05-Daily-Logs/chats/` dan ditautkan ke `05-Daily-Logs/YYYY-MM-DD.md` (dengan redaksi otomatis untuk API key/token sensitif).
3. **Catat Pembelajaran & Milestone Penting (`obsidian-bridge`)**:
   - Setiap kali menyelesaikan tugas penting, riset besar, atau menemukan preferensi/solusi baru yang berguna di masa depan, simpan secara proaktif:
     - Log harian: `obsidian-bridge log "<ringkasan singkat pencapaian>"`
     - Catatan terstruktur: `obsidian-bridge new 04-AI-Learnings "<Judul Pembelajaran>" "<Isi ringkas>"`
4. **Jaga Koneksi Knowledge Graph**:
   - Hubungkan catatan terkait dengan wikilink `[[Nama-Catatan]]`.
   - Cek kesehatan link secara berkala dengan `obsidian-bridge audit-graph`.
