# 📐 DESIGN_RULES — Aturan Baku UI/UX Portofolio

Kontrak desain ini mengikat semua perubahan — manual maupun otomatis.
**Otomatisasi (GitHub Actions/bot) HANYA boleh mengubah data & konten**
(`data/*.json`, `content/**`). Kode UI (`app.py`, `pages/**`, `utils/theme.py`,
`.streamlit/config.toml`) hanya diubah melalui review manusia/agen atas
permintaan eksplisit pemilik, dan wajib mematuhi aturan di bawah.

## 1. Identitas Visual

| Token | Light | Dark |
|---|---|---|
| `--bg` | `#F6F8F6` | `#0D1512` |
| `--surface` | `#FFFFFF` | `#16211B` |
| `--text` | `#16241D` | `#E7F0EA` |
| `--muted` | `#5C6F64` | `#9CB3A5` |
| `--accent` | `#2D6A4F` | `#52B788` |
| `--accent-2` | `#40916C` | `#74C69D` |

- Font: **Inter** (teks), **Sora** (judul). Dilarang menambah font lain.
- Semua warna WAJIB via CSS variables di `utils/theme.py` — dilarang
  hardcode warna di halaman.
- Tema: Otomatis (ikut perangkat) / Terang / Gelap, toggle di sidebar.
  Setiap komponen baru wajib terbaca di kedua mode.

## 2. Komponen & Tata Letak

- Kartu: `st.container(border=True)` — radius 14px, border `--border`,
  shadow lembut. Dilarang membuat styling kartu ad-hoc per halaman.
- Setiap halaman memanggil `apply_theme()` tepat setelah `st.set_page_config`.
- Pola section: `section-label` (uppercase kecil) → `st.subheader` → konten.
- Hero hanya di `app.py`: gradient hijau + pola kontur, tanpa foto/gambar latar.
- Tombol aksi utama: `type="primary"`; maksimal 2 per tampilan.
- Ikon: emoji secukupnya (1 per judul/kartu), bukan dekorasi berlebihan.

## 3. Konten & Data

- **Bahasa**: default **English**, toggle **Bahasa Indonesia** di sidebar.
  Semua string UI wajib melalui `t()` di `utils/i18n.py` — dilarang teks
  hardcoded di halaman. Konten lapangan: `index.md` (EN) + opsional
  `index.id.md` (ID).
- Angka/klaim harus berasal dari data nyata (README repo, hasil riset) —
  dilarang data dummy/placeholder.
- Peta: folium dengan basemap **Esri World Imagery** (+overlay label Esri);
  marker hijau = kehutanan, biru = klimatologi, oranye = project lapangan.
  Popup maksimal 260px, berisi ringkasan + tautan.
- Konten eksternal (README repo RS) tidak dirender utuh di web — hanya
  metadata terstruktur via `data/rs_sync.json`.
- Project lapangan: satu folder = satu `index.md` berfrontmatter
  (lihat `content/lapangan/README.md`).

## 4. Animasi & Interaktivitas

- Animasi hanya CSS (tanpa iframe/JS hack): hover lift, hero contour drift,
  reveal-on-scroll via `animation-timeline: view()` di dalam `@supports`.
- Wajib menghormati `prefers-reduced-motion`.
- Chart: plotly, warna mengikuti mode tema, latar transparan.
- Komponen baru wajib terbaca di mode terang, gelap, dan kedua bahasa.

## 5. Otomatisasi

- `scripts/sync_rs.py` hanya menulis `data/rs_sync.json`.
- Workflow sync tidak boleh menyentuh file UI; commit bot memakai
  pesan `chore: sync RS portfolio data [skip ci]`.
- Perubahan desain besar = keputusan pemilik repo, bukan hasil CI.

## 6. Kualitas

- Tidak ada `!important` baru di luar `utils/theme.py`.
- Tidak ada dependensi baru tanpa kebutuhan nyata.
- Uji visual kedua mode tema sebelum push perubahan UI.