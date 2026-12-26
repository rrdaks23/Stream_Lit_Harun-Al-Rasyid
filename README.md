# 🌿 Stream_Lit_Harun-Al-Rasyid

Interactive portfolio website built with **Streamlit** — showcasing forestry &
climatology remote sensing research, an Esri-satellite map of project locations
across Indonesia, and field project documentation. **Bilingual: English
(default) ⇄ Bahasa Indonesia**, with auto/light/dark theme toggle.

## 🗂️ Structure

```
app.py                     → Router (st.navigation) + theme & language toggles
home.py                    → "Personal Information": hero, Esri research map, profile
pages/
  1_Riset_&_WebGIS.py      → Portfolio cards + auto-synced module list
  2_Project_Lapangan.py    → Field documentation from content/lapangan/
  3_Pengalaman_&_riset.py  → Field expertise (social, hydrology, carbon, conservation) + skills radar
  4_Kontak.py              → Contact & mailto button
content/lapangan/          → ✍️ FIELD PROJECT INPUT (see README inside; EN + optional ID)
data/research.py           → Bilingual research site metadata & portfolios
data/rs_sync.json          → Auto-synced RS module data (do not edit manually)
utils/i18n.py              → 🌐 Translation dictionary (EN/ID) — all UI strings live here
utils/theme.py             → 🎨 Theme system (auto/light/dark) + animations — single styling source
scripts/sync_rs.py         → Sync script for Forestry_RS & RS_Klimatologi READMEs
DESIGN_RULES.md            → 📐 Binding UI/UX contract (read before changing design)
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

## 🎨 Design & Language

Binding UI/UX rules: [`DESIGN_RULES.md`](DESIGN_RULES.md). Automation only
touches **data/content**, never UI code. Theme follows the visitor's device
preference (override via sidebar). Language toggle: **English ⇄ Bahasa
Indonesia** — field projects support `index.md` (EN) + optional `index.id.md`.

## 🚀 Menjalankan Lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```