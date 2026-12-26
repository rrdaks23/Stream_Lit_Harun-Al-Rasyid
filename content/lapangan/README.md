# 📁 Field Project Input Guide / Panduan Input Project Lapangan

This folder is the content source for the **Field Projects** page.
Each project = one subfolder with `index.md` (+ optional photos in `images/`).

Folder ini adalah sumber konten halaman **Project Lapangan**.
Setiap project = satu subfolder berisi `index.md` (+ foto opsional di `images/`).

## Adding a new project / Menambah project baru

1. Copy `_template/` to a new folder, e.g. `2026-12_kta_das_air_dingin/`
   (any name; folders starting with `_` or `.` are ignored).
   Salin `_template/` menjadi folder baru; awalan `_`/`.` diabaikan web.
2. Edit `index.md`:
   - **Frontmatter** (between `---`): `judul`, `tanggal` (YYYY-MM-DD), `lokasi`,
     `lat`, `lon`, `kategori`, `tools`, `ringkasan`, `status`.
   - **Body**: free-form Markdown documentation.
3. (Optional) Add photos to `images/` and reference them:
   `![Caption](images/foto_01.jpg)`.
4. Commit & push → Streamlit Cloud redeploys automatically and the project
   appears on the **Field Projects** page.
   Push ke GitHub → Streamlit Cloud redeploy otomatis → project langsung tampil.

## Bilingual / Dwibahasa

- `index.md` = default (write in **English**).
- Optional `index.id.md` = **Indonesian** version (same frontmatter structure).
  Visitors who select Bahasa Indonesia see `index.id.md`; otherwise `index.md`.
- Frontmatter may also be translated per file (judul, ringkasan, etc.).

## Important rules / Aturan penting

- `lat`/`lon` (decimal, WGS84) make the project appear as an **orange marker on
  the home-page research map**. Leave empty to hide from the map.
  Koordinat membuat project tampil sebagai marker oranye di peta halaman utama.
- `tanggal` format `YYYY-MM-DD` — newest first.
- Keep the filename `index.md` — the loader looks for it.
- Photos: JPG/PNG, ideally < 2 MB each for fast loading.

## Example structure / Struktur contoh

```
content/lapangan/
├── README.md            ← this guide / panduan ini
├── _template/           ← example, not displayed / contoh, tidak ditampilkan
│   ├── index.md
│   └── images/
└── 2026-12_kta_das_air_dingin/
    ├── index.md         ← English (default)
    ├── index.id.md      ← Indonesian (optional)
    └── images/
        ├── foto_01.jpg
        └── foto_02.jpg
```