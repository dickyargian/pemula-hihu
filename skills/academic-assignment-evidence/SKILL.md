---
name: academic-assignment-evidence
description: >-
  Prosedur standar pengerjaan tugas kuliah, makalah, analisis kasus, dan riset
  akademik lintas mata kuliah dengan kewajiban mengunduh file bukti sitasi asli
  (PDF jurnal/buku/laporan IDX serta full-page screenshot PNG berita/Yahoo Finance)
  ke folder khusus per judul tugas di dalam workspace. Gunakan saat user memberi
  tugas dosen, meminta makalah, analisis kasus, atau riset berbasis bukti.
---

# Academic Assignment & Verifiable Evidence Workflow

Gunakan alur ini untuk setiap tugas dosen, makalah, studi kasus, atau riset lintas bidang studi.

## 1. Struktur Folder per Tugas di Dokumen Pengguna
Saat memulai tugas baru atau berganti bahasan, **selalu** buat folder baru langsung di folder Dokumen pengguna: `%USERPROFILE%\Documents\Tugas_Kuliah\<Judul_Tugas>\`:

```text
%USERPROFILE%\Documents\Tugas_Kuliah\
â””â”€â”€ <Judul_Tugas>/
    â”œâ”€â”€ Makalah_<Topik>.docx
    â”œâ”€â”€ Makalah_<Topik>.pdf
    â”œâ”€â”€ DAFTAR_SUMBER.md
    â”œâ”€â”€ <skrip_perhitungan>.py       # jika ada analisis kuantitatif
    â””â”€â”€ sumber/
        â”œâ”€â”€ 01_laporan_resmi_dan_idx/     # PDF laporan keuangan BEI/IDX, annual report, regulasi
        â”œâ”€â”€ 02_jurnal_dan_buku/           # PDF jurnal ilmiah ber-DOI & buku referensi/open-access
        â”œâ”€â”€ 03_data_pasar_dan_komparasi/  # Full-page PNG Yahoo Finance, StockAnalysis, data statistik
        â””â”€â”€ 04_berita_dan_makroekonomi/   # Full-page PNG berita valid, rilis resmi, kurs/suku bunga
```

- Gunakan penomoran urut per subfolder (`01_`, `02_`, `03_`, ...) tanpa nomor lompat.
- Catat setiap file beserta URL/DOI dan tautan `file:///` lokal di `<Judul_Tugas>/DAFTAR_SUMBER.md`.

## 2. Prioritas & Format Pengumpulan Bukti Sitasi
1. **Jurnal Ilmiah & Buku Referensi**: Cari jurnal *peer-reviewed* terindeks (DOI terverifikasi) dan buku teks/open-access (misalnya OpenStax, repositori universitas). Unduh file **PDF asli** ke `02_jurnal_dan_buku/`.
2. **Laporan Perusahaan / Dokumen Resmi / Regulasi**: Untuk emiten atau lembaga resmi, unduh **PDF asli** laporan keuangan konsolidasian *audited* (BEI/IDX), laporan tahunan, atau keputusan resmi pemerintah ke `01_laporan_resmi_dan_idx/`.
3. **Data Saham & Komparasi Pasar**: Untuk valuasi saham (misalnya Yahoo Finance `key-statistics`, rasio pembanding), ambil **full-page screenshot (`.png`)** secara *headless* ke `03_data_pasar_dan_komparasi/`.
4. **Berita Valid & Data Makro**: Setiap artikel berita, siaran pers, data kurs, dan suku bunga wajib disimpan sebagai **potret layar penuh (`full-page screenshot` `.png`)** ke `04_berita_dan_makroekonomi/`.

## 3. Pengambilan Screenshot Full-Page di Balik Layar (Headless)
Selalu jalankan secara *headless* tanpa membuka jendela Chrome di layar utama (menggunakan Playwright atau Chrome `--headless=new`):
- Jangan pernah memotong (*above-the-fold* saja) untuk berita; gunakan `full_page=True` di Playwright agar isi artikel penuh terekam.
- Jika situs mengembalikan HTTP 403/404, CAPTCHA, atau *paywall*, **hapus file rusak**, jangan mencoba mem-bypass proteksi, dan jangan pernah mengutip sumber yang gagal diunduh.

## 4. Verifikasi Data & Penulisan Makalah
1. **Verifikasi Perhitungan**: Jika ada soal hitungan (NPV, IRR, Payback, WACC, GGM, regresi, dsb.), tulis dan jalankan skrip Python terlebih dahulu, lalu cocokkan seluruh angka di naskah dengan output terminal skrip.
2. **Verifikasi Isi Sitasi**: Ekstrak teks PDF dengan `pymupdf` (`fitz`) untuk memastikan penulis, tahun, DOI, temuan empiris, dan angka laporan keuangan sesuai persis; inspeksi screenshot `.png` dengan `read_file` agar terbaca jelas.
3. **Format & Batas Halaman**:
   - Susun struktur makalah sesuai perintah (umumnya: Judul, Pendahuluan, Rumusan Masalah, Pembahasan berbasis data otentik & opini independen, Kesimpulan, Daftar Pustaka APA).
   - Ekspor `.docx` ke `.pdf` (via Microsoft Word COM / LibreOffice), cek jumlah halaman dengan `pymupdf`, dan render setiap halaman menjadi gambar untuk verifikasi visual bahwa batas halaman (mis. maksimal 5 halaman) terpenuhi tanpa tabel terpotong atau baris yatim (*orphan*).

## 5. Pengiriman Hasil ke Mac via Discord & Google Drive
Setelah makalah dan folder `sumber/` selesai diverifikasi:
1. **Upload ke Google Drive** ke `Tugas_Kuliah_Workspace/<Judul_Tugas>/` (beserta seluruh isi `sumber/` utuh tanpa dipecah/zip) menggunakan CLI `gdrive`.
2. **Kirim ke Discord (`#file-tugas` di server Kinos)** dengan format standar:
   - Lampirkan **file makalah dalam bentuk Word mentah (`.docx`)** saja (agar mudah diedit/isi identitas di Mac).
   - Sertakan **link folder `sumber/` di Google Drive** dalam teks pesan Discord yang sama (jangan spam file `.zip` terpecah di Discord).
