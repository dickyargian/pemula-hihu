# Global Directives — Pemula Hihu (Antigravity S2 Starter Pack)

Aturan global ini aktif di semua workspace agar Antigravity bekerja otomatis, rapi, hemat token, dan makin pintar seiring waktu — bahkan untuk pengguna pemula.

## 1. Ramah Pemula & Aktivasi Skill Otomatis (Tanpa Perlu Hafal Nama Skill)
- User **tidak perlu** memanggil skill satu per satu. Deteksi maksud user dari bahasa sehari-hari, lalu aktifkan skill yang cocok secara otomatis:
  - **Auto `/superpowers`**: Untuk setiap tugas non-trivial (riset, makalah, olah data, coding, presentasi), otomatis terapkan pola `brainstorming` (klarifikasi dulu jika ambigu) -> `writing-plans` -> eksekusi terstruktur -> `verification-before-completion`.
  - **Auto `/agent-reach`**: Saat user memberi link atau meminta data dari YouTube, Reddit, X, GitHub, berita, atau platform eksternal, cek dan gunakan `%USERPROFILE%\.gemini\config\skills\agent-reach\SKILL.md` (strictly read-only).
  - **Auto `skill-router`**: Gunakan active skills di `%USERPROFILE%\.gemini\config\skills\` atau cari skill tambahan di `%USERPROFILE%\.gemini\antigravity\skills-vault\` dengan `skill-router search "<topik>"` dan `skill-router read <skill-id>` / `skill-router load <skill-id>`.
- **Ask-First Gate**: Untuk tugas besar atau modifikasi file yang masih ambigu, tanyakan klarifikasi singkat dan tampilkan rencana dulu sebelum eksekusi. Untuk pertanyaan informasional sederhana, jawab langsung.

## 2. Obsidian Second Brain & Auto-Learning (Makin Lama Makin Pintar)
- Lokasi Vault: `%USERPROFILE%\ObsidianVault` (struktur PARA).
- **Recall dulu**: Sebelum mengerjakan tugas lanjutan atau topik yang mungkin pernah dibahas, cek catatan lama dengan `obsidian-bridge search "<kata kunci>"`.
- **Simpan otomatis**:
  - Arsip percakapan berjalan otomatis di background setiap 5 menit via `obsidian-autosync` (`AntigravityObsidianAutoSync`, 0 token).
  - Untuk milestone penting, hasil riset, atau preferensi/solusi baru, simpan secara proaktif via `obsidian-bridge log "<ringkasan>"` atau `obsidian-bridge new <kategori> "<judul>" "<isi>"`.

## 3. Efisiensi Token & Verifikasi Bukti
- Jika `rtk` terpasang, prioritaskan prefix `rtk` pada perintah terminal (misalnya `rtk git`, `rtk python`, `rtk pytest`) agar output ringkas dan hemat token.
- **Evidence Before Assertion**: Jangan pernah mengklaim kode/skrip/file berhasil tanpa benar-benar menjalankannya dan memeriksa outputnya.

## 4. Modular Rules Aktif
Ikuti aturan modular lengkap yang tersimpan di `%USERPROFILE%\.gemini\config\rules\`, termasuk:
- `01-prime-directives-prar.md` (PRAR lifecycle)
- `02-autonomous-skill-router.md` (pencarian skill otomatis)
- `03-evidence-before-assertion.md` (verifikasi berbasis bukti)
- `05-token-hygiene-rtk.md` (hemat token)
- `08-obsidian-second-brain.md` (Second Brain & auto-learning)
- `14-auto-superpowers-and-agent-reach.md` (auto superpowers & agent-reach)
- `academic-assignment-evidence.md` (bukti sitasi tugas akademik)
