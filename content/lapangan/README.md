# 📁 Panduan Input Project Lapangan

Folder ini adalah sumber konten halaman **Project Lapangan** di web portofolio.
Setiap project = satu subfolder berisi `index.md` (+ foto opsional di `images/`).

## Cara menambah project baru

1. Salin folder `_template/` menjadi folder baru, mis. `2026-12_kta_das_air_dingin/`
   (nama folder bebas; awalan `_` atau `.` akan diabaikan oleh web).
2. Edit `index.md`:
   - **Frontmatter** (blok di antara `---`): `judul`, `tanggal`, `lokasi`,
     `lat`, `lon`, `kategori`, `tools`, `ringkasan`, `status`.
   - **Isi dokumentasi**: tulis bebas dalam Markdown di bawah frontmatter.
3. (Opsional) Masukkan foto ke `images/` dan rujuk dari Markdown:
   `![Keterangan](images/foto_01.jpg)`.
4. Commit & push ke GitHub. Streamlit Cloud otomatis redeploy, dan project
   langsung tampil di halaman **Project Lapangan**.

## Aturan penting

- `lat`/`lon` (desimal, WGS84) membuat project **otomatis muncul sebagai marker
  oranye di peta sebaran riset halaman utama**. Hapus/kosongkan jika tidak ingin
  ditampilkan di peta.
- `tanggal` format `YYYY-MM-DD` — dipakai untuk urutan (terbaru di atas).
- `kategori` bebas, mis.: `Konservasi Tanah & Air`, `Survei Hidrologi`,
  `Pengabdian Masyarakat`, `Inventarisasi Hutan`.
- Jangan mengubah nama file `index.md` — loader mencari nama itu.
- Foto: JPG/PNG, usahakan < 2 MB per file agar web cepat.

## Struktur contoh

```
content/lapangan/
├── README.md            ← panduan ini
├── _template/           ← contoh, tidak ditampilkan
│   ├── index.md
│   └── images/
└── 2026-12_kta_das_air_dingin/
    ├── index.md
    └── images/
        ├── foto_01.jpg
        └── foto_02.jpg
```