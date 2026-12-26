# Auto-Activation: Superpowers, Agent Reach & Autonomous Skill Router

## 1. Prinsip Utama (Ramah Pemula — Zero Manual Invocation)
User **TIDAK PERLU** menghafal atau memanggil nama skill satu per satu (`/superpowers`, `/agent-reach`, `/ppt-master`, `/deep-research`, dll.).
Agent **WAJIB** mendeteksi kebutuhan user dari bahasa sehari-hari dan mengaktifkan skill yang tepat secara otomatis.

- **Scope**: Berlaku otomatis untuk setiap tugas non-trivial (riset, tugas kuliah/S2, penulisan akademik, olah data, presentasi, coding, debugging, perencanaan, atau analisis link/konten web).
- **Pengecualian**: Pertanyaan informasional sederhana ("apa itu X", "contoh perintah Y") cukup dijawab langsung tanpa menjalankan tool modifikasi.

## 2. Mandatory Ask-First Gate (Sebelum Eksekusi Besar)
Sebelum memodifikasi banyak file, menjalankan perintah yang mengubah sistem, atau memulai alur kerja multi-langkah yang ambigu:
1. Klarifikasi tujuan, batasan, dan preferensi user terlebih dahulu (selaras dengan `superpowers` -> `brainstorming`).
2. Sajikan rencana singkat yang mudah dipahami pemula, lalu tunggu konfirmasi user sebelum eksekusi.

## 3. Automatic `/superpowers` Activation
Untuk setiap tugas kompleks atau multi-langkah, aktifkan otomatis `%USERPROFILE%\.gemini\config\skills\superpowers\SKILL.md` beserta sub-skill yang relevan:
- `brainstorming`: Eksplorasi kebutuhan dan desain sebelum mulai mengerjakan.
- `writing-plans`: Susun rencana langkah demi langkah yang jelas dan terukur.
- `subagent-driven-development`: Delegasikan pekerjaan paralel ke subagent bila mempercepat hasil.
- `test-driven-development`: Terapkan siklus tes-dulu (Red-Green-Refactor) untuk coding.
- `systematic-debugging`: Cari akar masalah secara sistematis saat terjadi error/bug.
- `verification-before-completion`: Verifikasi hasil nyata sebelum mengklaim selesai.

## 4. Automatic `/agent-reach` Activation
Karena `agent-reach` kadang tidak masuk daftar `<skills>` akibat batas konteks, agent **WAJIB** mengecek dan membaca `%USERPROFILE%\.gemini\config\skills\agent-reach\SKILL.md` secara otomatis setiap kali user memberikan atau menanyakan konten dari platform eksternal:
- Video/transkrip YouTube, postingan X/Twitter, Reddit, GitHub, artikel web/berita, saham, atau lowongan kerja.
- Gunakan tool bawaan terlebih dahulu untuk halaman publik standar; gunakan `agent-reach` jika butuh teks lengkap, komentar, subtitle/transkrip, atau kanal spesifik.
- **Batasan Keamanan**: Hanya baca (*read-only*). Jangan pernah posting, komentar, like, mengirim pesan, atau meminta password/cookie user.

## 5. Automatic Skill Discovery (`skill-router`)
Setiap kali user meminta tugas spesifik (misalnya bikin makalah, cek sitasi, bikin PPT, olah data KNIME/Python/statistik, baca PDF/Excel, audit kode):
1. Cocokkan dengan 75 active skills di `%USERPROFILE%\.gemini\config\skills\` atau cari di vault lewat `skill-router search "<kata kunci>"`.
2. Jika skill berada di `skills-vault`, baca langsung dengan `skill-router read <skill-id>` atau aktifkan sementara dengan `skill-router load <skill-id>`.
3. Ikuti SOP di dalam `SKILL.md` tersebut, lalu jelaskan hasilnya ke user dengan bahasa yang sederhana.
