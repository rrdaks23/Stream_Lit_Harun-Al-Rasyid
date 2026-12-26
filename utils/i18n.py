import streamlit as st

LANG_OPTIONS = {"English": "en", "Bahasa Indonesia": "id"}

T = {
    "page_title": {
        "en": "Harun Al Rasyid — Research & Geospatial Portfolio",
        "id": "Harun Al Rasyid — Portofolio Riset & Geospasial",
    },
    "nav_home": {"en": "Personal Information", "id": "Informasi Personal"},
    "nav_research": {"en": "Research & WebGIS", "id": "Riset & WebGIS"},
    "nav_field": {"en": "Field Projects", "id": "Project Lapangan"},
    "nav_exp": {"en": "Experience & Research", "id": "Pengalaman & Riset"},
    "nav_contact": {"en": "Contact", "id": "Kontak"},
    "theme_label": {"en": "🎨 Theme", "id": "🎨 Tema tampilan"},
    "theme_auto": {"en": "Auto (device)", "id": "Otomatis (perangkat)"},
    "theme_light": {"en": "Light", "id": "Terang"},
    "theme_dark": {"en": "Dark", "id": "Gelap"},
    "lang_label": {"en": "🌐 Language", "id": "🌐 Bahasa"},
    # --- Home / hero ---
    "hero_eyebrow": {"en": "Research & Geospatial Portfolio", "id": "Portofolio Riset & Geospasial"},
    "hero_sub": {
        "en": "Forest Management student at IPB University — mapping Indonesia's forest, climate, and water dynamics through remote sensing, Google Earth Engine, and spatial machine learning.",
        "id": "Mahasiswa Manajemen Hutan IPB University — memetakan dinamika hutan, iklim, dan air Indonesia melalui penginderaan jauh, Google Earth Engine, dan machine learning spasial.",
    },
    "about_label": {"en": "About Me", "id": "Tentang Saya"},
    "about_body": {
        "en": "I build evidence-based spatial analysis for forest conservation, urban climatology, and watershed management — from multitemporal satellite imagery to predictive modeling and interactive WebGIS. Explore my two research portfolios through the buttons below.",
        "id": "Saya membangun analisis berbasis bukti spasial untuk konservasi hutan, klimatologi perkotaan, dan pengelolaan daerah aliran sungai — dari akuisisi citra satelit multitemporal hingga pemodelan prediktif dan WebGIS interaktif. Dua portofolio riset saya dapat dijelajahi melalui tombol di bawah.",
    },
    "btn_webgis_forestry": {"en": "🌳 Forestry WebGIS", "id": "🌳 WebGIS Kehutanan"},
    "btn_webgis_climate": {"en": "🌦️ Climate WebGIS", "id": "🌦️ WebGIS Klimatologi"},
    "btn_github": {"en": "🐙 GitHub", "id": "🐙 GitHub"},
    "btn_cv": {"en": "📄 Download CV", "id": "📄 Unduh CV"},
    "skills_label": {"en": "Core expertise", "id": "Fokus keahlian"},
    "photo_broken": {
        "en": "⚠️ `assets/foto_profil.jpg` is corrupted or not a valid JPG/PNG.",
        "id": "⚠️ File `assets/foto_profil.jpg` rusak atau bukan format JPG/PNG yang valid.",
    },
    "photo_missing": {
        "en": "📌 Place your profile photo at `assets/foto_profil.jpg`.",
        "id": "📌 Letakkan foto profil di `assets/foto_profil.jpg`.",
    },
    "map_label": {"en": "Research Footprint", "id": "Sebaran Riset"},
    "map_title": {"en": "📍 Project Locations Across Indonesia", "id": "📍 Lokasi Proyek di Indonesia"},
    "map_caption": {
        "en": "Esri satellite basemap. Click a marker for a summary and links. Green = forestry, blue = climatology & hydrometeorology, orange = field projects.",
        "id": "Basemap satelit Esri. Klik marker untuk ringkasan dan tautan. Hijau = kehutanan, biru = klimatologi & hidrometeorologi, oranye = project lapangan.",
    },
    "filter_all": {"en": "All", "id": "Semua"},
    "filter_forestry": {"en": "🌳 Forestry", "id": "🌳 Kehutanan"},
    "filter_climate": {"en": "🌦️ Climate & Hydrometeorology", "id": "🌦️ Klimatologi & Hidrometeorologi"},
    "filter_field": {"en": "🥾 Field Projects", "id": "🥾 Project Lapangan"},
    "popup_colab": {"en": "📒 Open in Colab", "id": "📒 Buka di Colab"},
    "stats_label": {"en": "Track Record", "id": "Rekam Jejak"},
    "stat_modules": {"en": "Research Modules", "id": "Modul Riset"},
    "stat_webgis": {"en": "Interactive WebGIS", "id": "WebGIS Interaktif"},
    "stat_regions": {"en": "Study Regions", "id": "Wilayah Kajian"},
    "stat_regions_val": {"en": "5+ provinces", "id": "5+ provinsi"},
    "stat_status": {"en": "Status", "id": "Status"},
    "stat_status_val": {"en": "Open to Collaboration", "id": "Terbuka Kolaborasi"},
    "edu_label": {"en": "Background", "id": "Latar Belakang"},
    "edu_title": {"en": "🎓 Education & Interests Journey", "id": "🎓 Pendidikan & Perjalanan Kepeminatan"},
    "edu_card_title": {"en": "🏛️ Education", "id": "🏛️ Pendidikan"},
    "edu_card_body": {
        "en": """**IPB University (Institut Pertanian Bogor)**
*BSc Forest Management — Faculty of Forestry and Environment*
* Focus: forest hydrology, watershed (DAS) management, and forest resource planning.
* Active in the Forest Hydrology Study Group, field research, and community service.

**Secondary Education — Payakumbuh, West Sumatra**""",
        "id": """**IPB University (Institut Pertanian Bogor)**
*S1 Manajemen Hutan — Fakultas Kehutanan dan Lingkungan*
* Fokus studi: hidrologi hutan, pengelolaan daerah aliran sungai (DAS), dan perencanaan sumber daya hutan.
* Aktif dalam Kelompok Studi Hidrologi Hutan serta riset lapangan dan pengabdian masyarakat.

**Pendidikan Menengah — Kota Payakumbuh, Sumatera Barat**""",
    },
    "int_card_title": {"en": "🌱 Interests", "id": "🌱 Kepeminatan"},
    "int_card_body": {
        "en": """* **Forest Hydrology & Watersheds:** water dynamics, surface runoff (SCS-CN), spatial hydrological modeling.
* **Soil & Water Conservation:** erosion hazard (USLE), vegetative and civil-engineering conservation techniques.
* **Remote Sensing & WebGIS:** multitemporal Sentinel & Landsat via GEE for carbon, NDVI, and LST/UHI.
* **Machine Learning:** geospatial automation with Python, Random Forest, LSTM, and PINN.""",
        "id": """* **Hidrologi Hutan & DAS:** dinamika tata air, limpasan permukaan (SCS-CN), pemodelan hidrologi spasial.
* **Konservasi Tanah & Air:** evaluasi bahaya erosi (USLE), teknik konservasi vegetatif dan sipil teknis.
* **Remote Sensing & WebGIS:** citra multitemporal Sentinel & Landsat via GEE untuk karbon, NDVI, dan LST/UHI.
* **Machine Learning:** otomatisasi geospasial dengan Python, Random Forest, LSTM, dan PINN.""",
    },
    "footer": {
        "en": "© 2026 Harun Al Rasyid • Built with Python & Streamlit • [GitHub](https://github.com/rrdaks23)",
        "id": "© 2026 Harun Al Rasyid • Dibangun dengan Python & Streamlit • [GitHub](https://github.com/rrdaks23)",
    },
    # --- Research & WebGIS page ---
    "res_label": {"en": "Research Portfolio", "id": "Portofolio Riset"},
    "res_title": {"en": "🛰️ Research & WebGIS", "id": "🛰️ Riset & WebGIS"},
    "res_intro": {
        "en": "Two remote sensing portfolios I develop. Explore the full analysis through each **interactive WebGIS**, or browse the code and notebooks on GitHub.",
        "id": "Dua portofolio penginderaan jauh yang saya kembangkan. Jelajahi analisis lengkapnya melalui **WebGIS interaktif** masing-masing, atau lihat kode dan notebook di GitHub.",
    },
    "btn_open_webgis": {"en": "🌍 Open Interactive WebGIS", "id": "🌍 Buka WebGIS Interaktif"},
    "btn_view_repo": {"en": "🐙 View GitHub Repository", "id": "🐙 Lihat Repository GitHub"},
    "res_modules_expander": {"en": "📑 Module List", "id": "📑 Daftar Modul"},
    "res_sync_caption": {
        "en": "🔄 Module data synced automatically from GitHub • last sync:",
        "id": "🔄 Data modul disinkronkan otomatis dari GitHub • terakhir:",
    },
    "res_footer": {
        "en": "© 2026 Harun Al Rasyid • All research locations are mapped on the home page.",
        "id": "© 2026 Harun Al Rasyid • Sebaran lokasi seluruh riset tersedia di halaman utama.",
    },
    # --- Field projects page ---
    "field_label": {"en": "Field Activities", "id": "Kegiatan Lapangan"},
    "field_title": {"en": "🥾 Field Projects", "id": "🥾 Project Lapangan"},
    "field_intro": {
        "en": "Documentation of surveys, conservation work, and community service in the field. Projects with coordinates automatically appear on the **research footprint map** on the home page.",
        "id": "Dokumentasi survei, konservasi, dan pengabdian masyarakat di lapangan. Project dengan koordinat otomatis tampil di **peta sebaran riset** halaman utama.",
    },
    "field_empty": {
        "en": "📂 No field projects yet. Add a project folder under `content/lapangan/` (copy `_template/`), then push to GitHub — this page loads it automatically. Full guide: `content/lapangan/README.md`.",
        "id": "📂 Belum ada project lapangan. Tambahkan folder project di `content/lapangan/` (salin dari `_template/`), lalu push ke GitHub — halaman ini memuatnya otomatis. Panduan lengkap: `content/lapangan/README.md`.",
    },
    "field_filter": {"en": "Filter by category:", "id": "Filter kategori:"},
    "field_tools": {"en": "**Equipment/Methods:**", "id": "**Peralatan/Metode:**"},
    "field_doc_expander": {"en": "📖 Full Documentation", "id": "📖 Dokumentasi Lengkap"},
    "field_gallery": {"en": "📷 Photo Gallery", "id": "📷 Galeri Foto"},
    "field_footer": {
        "en": "© 2026 Harun Al Rasyid • Content auto-loaded from content/lapangan/",
        "id": "© 2026 Harun Al Rasyid • Konten dimuat otomatis dari folder content/lapangan/",
    },
    # --- Experience page ---
    "exp_label": {"en": "Methodology", "id": "Metodologi"},
    "exp_title": {"en": "🌍 Field Experience & Research Methodology", "id": "🌍 Pengalaman Lapangan & Metodologi Riset"},
    "exp_intro": {
        "en": "My research workflow from field data acquisition to computational modeling.",
        "id": "Alur kerja penelitian saya dari akuisisi data lapangan hingga pemodelan komputasi.",
    },
    "exp_rs_title": {"en": "🛰️ Cloud Processing & Remote Sensing", "id": "🛰️ Pemrosesan Cloud & Remote Sensing"},
    "exp_rs_body": {
        "en": """* Distributed processing of multitemporal satellite imagery (**Sentinel-2 & Landsat**) via **Google Earth Engine (GEE)**.
* Biophysical parameter extraction: vegetation indices (**NDVI**) and land surface temperature (**LST**) for *Urban Heat Island* (UHI) analysis.
* *Machine learning* (**Random Forest, LSTM, PINN**) trained in Google Colab for biomass and land-cover estimation.""",
        "id": """* Pemrosesan citra satelit multitemporal (**Sentinel-2 & Landsat**) secara terdistribusi melalui **Google Earth Engine (GEE)**.
* Ekstraksi parameter biofisik: indeks vegetasi (**NDVI**) dan suhu permukaan daratan (**LST**) untuk analisis *Urban Heat Island* (UHI).
* Pelatihan model *Machine Learning* (**Random Forest, LSTM, PINN**) di Google Colab untuk estimasi biomassa dan tutupan lahan.""",
    },
    "exp_field_title": {"en": "🥾 Field Data Acquisition Expertise", "id": "🥾 Keahlian Pengambilan Data Lapangan"},
    "skill_social_title": {"en": "💬 Social & Community Data", "id": "💬 Data Sosial & Masyarakat"},
    "skill_social_body": {
        "en": "Interviews, questionnaires, FGDs, and participatory observation for social-forestry and community-based conservation studies.",
        "id": "Wawancara, kuesioner, FGD, dan observasi partisipatif untuk kajian perhutanan sosial dan konservasi berbasis masyarakat.",
    },
    "skill_hydro_title": {"en": "💧 Hydrology & Water Quality", "id": "💧 Hidrologi & Kualitas Air"},
    "skill_hydro_body": {
        "en": "River discharge, water level, and water quality measurement; rainfall observation; watershed surveys for runoff modeling (SCS-CN).",
        "id": "Pengukuran debit sungai, tinggi muka air, dan kualitas air; observasi curah hujan; survei DAS untuk pemodelan limpasan (SCS-CN).",
    },
    "skill_carbon_title": {"en": "🌳 Carbon & Vegetation", "id": "🌳 Karbon & Vegetasi"},
    "skill_carbon_body": {
        "en": "Biomass and carbon stock plots, stand inventory (DBH, tree height), and mangrove sampling with allometric estimation.",
        "id": "Plot biomassa dan stok karbon, inventarisasi tegakan (DBH, tinggi pohon), serta sampling mangrove dengan estimasi alometrik.",
    },
    "skill_kta_title": {"en": "🌱 Soil & Water Conservation", "id": "🌱 Konservasi Tanah & Air"},
    "skill_kta_body": {
        "en": "Erosion assessment (USLE), rill/gully surveys, soil properties, and design of vegetative & civil-engineering conservation techniques; GPS Garmin Montana + QGIS mapping.",
        "id": "Evaluasi erosi (USLE), survei rill/gully, sifat tanah, dan perancangan teknik konservasi vegetatif & sipil teknis; pemetaan GPS Garmin Montana + QGIS.",
    },
    "exp_radar_title": {"en": "📊 Skills Focus", "id": "📊 Fokus Keahlian"},
    "exp_radar_caption": {
        "en": "Relative emphasis of my work (self-assessed), not a formal certification score.",
        "id": "Penekanan relatif pekerjaan saya (penilaian diri), bukan skor sertifikasi formal.",
    },
    "radar_rs": {"en": "Remote Sensing", "id": "Penginderaan Jauh"},
    "radar_ml": {"en": "ML / Deep Learning", "id": "ML / Deep Learning"},
    "radar_gis": {"en": "GIS & Cartography", "id": "GIS & Kartografi"},
    "radar_hydro": {"en": "Hydrology & Watersheds", "id": "Hidrologi & DAS"},
    "radar_field": {"en": "Field Survey", "id": "Survei Lapangan"},
    "radar_web": {"en": "WebGIS Development", "id": "Pengembangan WebGIS"},
    "exp_flow_title": {"en": "🔄 From Satellite to Decision", "id": "🔄 Dari Satelit hingga Keputusan"},
    "flow1_t": {"en": "**1️⃣ Data Acquisition**", "id": "**1️⃣ Akuisisi Data**"},
    "flow1_b": {
        "en": "Sentinel-1/2, Landsat, GEDI, CHIRPS, GPM IMERG, ERA5-Land, GPS field surveys.",
        "id": "Sentinel-1/2, Landsat, GEDI, CHIRPS, GPM IMERG, ERA5-Land, survei GPS lapangan.",
    },
    "flow2_t": {"en": "**2️⃣ Cloud Processing**", "id": "**2️⃣ Pemrosesan Cloud**"},
    "flow2_b": {
        "en": "Google Earth Engine & Python: multitemporal composites, spectral indices, feature extraction.",
        "id": "Google Earth Engine & Python: komposit multitemporal, indeks spektral, ekstraksi fitur.",
    },
    "flow3_t": {"en": "**3️⃣ Modeling**", "id": "**3️⃣ Pemodelan**"},
    "flow3_b": {
        "en": "Random Forest, CatBoost, LSTM, PINN, SCS-CN, USLE — spatial and statistical validation.",
        "id": "Random Forest, CatBoost, LSTM, PINN, SCS-CN, USLE — validasi spasial dan statistik.",
    },
    "flow4_t": {"en": "**4️⃣ Visualization & Action**", "id": "**4️⃣ Visualisasi & Aksi**"},
    "flow4_b": {
        "en": "Interactive WebGIS, cartographic maps, and evidence-based management recommendations.",
        "id": "WebGIS interaktif, peta kartografi, dan rekomendasi pengelolaan berbasis bukti.",
    },
    # --- Contact page ---
    "contact_label": {"en": "Contact", "id": "Kontak"},
    "contact_title": {"en": "📞 Contact & Collaboration", "id": "📞 Kontak & Kolaborasi"},
    "contact_intro": {
        "en": "Interested in discussing environmental research, spatial data applications, or WebGIS development? I'm open to research collaboration and remote sensing discussions.",
        "id": "Tertarik berdiskusi tentang riset lingkungan, aplikasi data spasial, atau pengembangan WebGIS? Saya terbuka untuk kolaborasi riset dan diskusi penginderaan jauh.",
    },
    "contact_start": {"en": "✉️ Start a Conversation", "id": "✉️ Mulai Percakapan"},
    "contact_mailto_hint": {
        "en": "Click below — your email app opens with my address, subject, and a starter message pre-filled.",
        "id": "Klik di bawah — aplikasi email Anda terbuka dengan alamat, subjek, dan pesan awal sudah terisi.",
    },
    "contact_btn": {"en": "📨 Email Harun", "id": "📨 Kirim Email ke Harun"},
    "mailto_subject": {
        "en": "Research / Geospatial Collaboration — via Streamlit Portfolio",
        "id": "Kolaborasi Riset / Geospasial — via Portofolio Streamlit",
    },
    "mailto_body": {
        "en": "Hi Harun,\n\nI found your portfolio and would like to discuss...\n\nBest regards,\n[Your name]",
        "id": "Halo Harun,\n\nSaya menemukan portofolio Anda dan tertarik untuk berdiskusi tentang...\n\nSalam,\n[Nama Anda]",
    },
}


def lang() -> str:
    return st.session_state.get("lang", "en")


def t(key: str) -> str:
    entry = T[key]
    return entry.get(lang(), entry["en"])


def language_selector() -> None:
    labels = list(LANG_OPTIONS)
    current = next((k for k, v in LANG_OPTIONS.items() if v == lang()), labels[0])
    choice = st.sidebar.selectbox(t("lang_label"), labels, index=labels.index(current), key="lang_choice")
    st.session_state["lang"] = LANG_OPTIONS[choice]