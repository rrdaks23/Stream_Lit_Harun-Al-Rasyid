# 🌿 Stream_Lit_Harun-Al-Rasyid

Web portofolio interaktif berbasis **Streamlit** — menampilkan riset penginderaan
jauh kehutanan & klimatologi, sebaran lokasi proyek di Indonesia, dan dokumentasi
project lapangan. Dibangun dengan Python, GEE, QGIS, dan folium.

## 🗂️ Struktur

```
app.py                     → Halaman utama: hero, peta sebaran riset, profil
pages/
  1_Riset_&_WebGIS.py      → Kartu portofolio + daftar modul (sync otomatis)
  2_Project_Lapangan.py    → Dokumentasi lapangan dari content/lapangan/
  3_Pengalaman_&_riset.py  → Metodologi & alur kerja
  4_Kontak.py              → Kontak & tombol email
content/lapangan/          → ✍️ INPUT PROJECT LAPANGAN (lihat README di dalamnya)
data/research.py           → Metadata lokasi riset & portofolio
data/rs_sync.json          → Hasil sync otomatis modul RS (jangan edit manual)
utils/theme.py             → Sistem tema (Otomatis/Terang/Gelap) — satu sumber styling
scripts/sync_rs.py         → Script sync README Forestry_RS & RS_Klimatologi
DESIGN_RULES.md            → 📐 Aturan baku UI/UX (wajib dibaca sebelum ubah desain)
```

## ✍️ Menambah Project Lapangan

1. Salin `content/lapangan/_template/` → folder baru, edit `index.md`
   (frontmatter: judul, tanggal, lokasi, lat/lon, kategori, tools, ringkasan).
2. Tambahkan foto ke `images/` (opsional).
3. Commit & push → Streamlit Cloud otomatis redeploy; project tampil di halaman
   **Project Lapangan** dan (jika ada lat/lon) di peta halaman utama.

Panduan lengkap: [`content/lapangan/README.md`](content/lapangan/README.md).

## 🔄 Otomatisasi (GitHub Actions)

Workflow [`sync-rs.yml`](.github/workflows/sync-rs.yml) mengambil daftar modul
dari README **Forestry_RS** dan **RS_Klimatologi**, lalu memperbarui
`data/rs_sync.json` dan commit otomatis bila ada perubahan.

- **Jadwal**: harian 04:00 WIB (`cron 0 21 * * *`).
- **Manual**: tab *Actions* → *Sync RS Portfolios* → *Run workflow*.
- **Instan dari repo RS** (opsional): tambahkan workflow di repo RS yang mengirim
  `repository_dispatch` tipe `rs-updated` ke repo ini saat push ke `main`:

  ```yaml
  # di repo Forestry_RS / RS_Klimatologi
  - name: Notify portfolio
    run: |
      curl -X POST \
        -H "Authorization: Bearer ${{ secrets.PORTFOLIO_PAT }}" \
        -H "Accept: application/vnd.github+json" \
        https://api.github.com/repos/rrdaks23/Stream_Lit_Harun-Al-Rasyid/dispatches \
        -d '{"event_type":"rs-updated"}'
  ```

### Secret keys

| Secret | Lokasi | Perlu? |
|---|---|---|
| `GITHUB_TOKEN` | Bawaan Actions | ✅ Otomatis ada — untuk commit hasil sync |
| `RS_SYNC_TOKEN` | Repo ini | ❌ Tidak perlu (repo RS publik). Isi dengan fine-grained PAT hanya jika repo RS diprivatkan |
| `PORTFOLIO_PAT` | Repo RS | ❌ Opsional — hanya untuk trigger instan `repository_dispatch` |

## 🎨 Desain

Aturan baku UI/UX ada di [`DESIGN_RULES.md`](DESIGN_RULES.md). Otomatisasi hanya
mengubah **data/konten**, tidak pernah kode UI. Tema mengikuti preferensi
perangkat pengunjung (bisa dipaksa Terang/Gelap via sidebar).

## 🚀 Menjalankan Lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```