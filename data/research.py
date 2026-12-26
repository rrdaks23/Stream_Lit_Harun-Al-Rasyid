FORESTRY_WEB = "https://rrdaks23.github.io/Forestry_RS/"
CLIMATE_WEB = "https://rrdaks23.github.io/RS_Klimatologi/"
FORESTRY_REPO = "https://github.com/rrdaks23/Forestry_RS"
CLIMATE_REPO = "https://github.com/rrdaks23/RS_Klimatologi"

PORTFOLIOS = [
    {
        "id": "forestry",
        "nama": "Forestry_RS",
        "ikon": "🌳",
        "tagline": {
            "en": "Forestry & Ecosystem Remote Sensing",
            "id": "Remote Sensing Kehutanan & Ekosistem",
        },
        "deskripsi": {
            "en": "Integrating remote sensing, forestry science, and deep learning (GEE, Sentinel-1/2, Landsat, GEDI) to analyze mangroves, forest carbon, biomass, and food-web fragmentation across Indonesia.",
            "id": "Integrasi penginderaan jauh, ilmu kehutanan, dan deep learning (GEE, Sentinel-1/2, Landsat, GEDI) untuk analisis mangrove, karbon hutan, biomassa, hingga fragmentasi rantai makanan di Indonesia.",
        },
        "web_url": FORESTRY_WEB,
        "repo_url": FORESTRY_REPO,
        "jumlah_modul": 5,
    },
    {
        "id": "climate",
        "nama": "RS_Klimatologi",
        "ikon": "🌦️",
        "tagline": {
            "en": "Climatology, Hydrometeorology & Solar Energy",
            "id": "Klimatologi, Hidrometeorologi & Energetika Surya",
        },
        "deskripsi": {
            "en": "Geospatial modeling of urban climate (UHI), watershed hydrometeorology, and onshore/floating solar PV feasibility using GEE, CHIRPS, GPM IMERG, ERA5-Land, and spatial machine learning.",
            "id": "Pemodelan geospasial iklim perkotaan (UHI), hidrometeorologi DAS, dan kelayakan PLTS darat maupun terapung berbasis GEE, CHIRPS, GPM IMERG, ERA5-Land, dan machine learning spasial.",
        },
        "web_url": CLIMATE_WEB,
        "repo_url": CLIMATE_REPO,
        "jumlah_modul": 4,
    },
]

RESEARCH_SITES = [
    {
        "nama": "Mangrove Angke",
        "lokasi": "Angke, Jakarta",
        "lat": -6.115,
        "lon": 106.766,
        "portofolio": "forestry",
        "ringkasan": {
            "en": "48.38 ha mangrove baseline; Hybrid CAE-cLHS vs K-Means/GMM sampling plot design.",
            "id": "Baseline 48,38 ha mangrove; desain plot sampling Hybrid CAE-cLHS vs K-Means/GMM.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/01_Mangrove_Angke.ipynb",
    },
    {
        "nama": "Benteng Ekologis TN Gunung Leuser",
        "lokasi": "Aceh – Sumatera Utara",
        "lat": 3.766,
        "lon": 97.55,
        "portofolio": "forestry",
        "ringkasan": {
            "en": "TNGL 2019–2025 evaluation: carbon storage (+7.38 t/ha) & microclimate cooling (−5.29°C).",
            "id": "Evaluasi TNGL 2019–2025: penyimpan karbon (+7,38 ton/ha) & pendingin mikro (−5,29°C).",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/02_Benteng_ekologis.ipynb",
    },
    {
        "nama": "Pemodelan Biomassa (AGB)",
        "lokasi": "Sumatera Barat",
        "lat": -0.60,
        "lon": 100.80,
        "portofolio": "forestry",
        "ringkasan": {
            "en": "500-tree Random Forest + ESA CCI AGB for biomass dynamics 2021–2025.",
            "id": "Regresi Random Forest 500 pohon + ESA CCI AGB untuk dinamika biomassa 2021–2025.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/03_Biomass_Modelling.ipynb",
    },
    {
        "nama": "Inversi PROSAIL–PINN",
        "lokasi": "Kabupaten Agam, Sumatera Barat",
        "lat": -0.28,
        "lon": 100.25,
        "portofolio": "forestry",
        "ringkasan": {
            "en": "PROSAIL RTM inversion via PINN (LAI, Cab, Cw); validated against 21,756 GEDI L2B shots.",
            "id": "Inversi RTM PROSAIL via PINN (LAI, Cab, Cw); validasi 21.756 shot GEDI L2B.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/04_Pemodelan%20Transfer%20Radiatif%20PROSAIL.ipynb",
    },
    {
        "nama": "Fragmentasi Trofik TN Gunung Ciremai",
        "lokasi": "Jawa Barat",
        "lat": -6.89,
        "lon": 108.40,
        "portofolio": "forestry",
        "ringkasan": {
            "en": "SDM with Spatial Block CV for trophic guilds; 7,377 ha of Dry-Season Refugia mapped.",
            "id": "SDM Spatial Block CV gilda trofik; 7.377 ha Dry-Season Refugia terpetakan.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/Forestry_RS/blob/main/05_Pemodelan_Fragmentasi_Rantai_Makanan_TNGC.ipynb",
    },
    {
        "nama": "Urban Heat Island Payakumbuh",
        "lokasi": "Kota Payakumbuh, Sumatera Barat",
        "lat": -0.2202,
        "lon": 100.6308,
        "portofolio": "climate",
        "ringkasan": {
            "en": "NDVI dynamics & +2.48°C LST rise from UHI, 2018–2026.",
            "id": "Dinamika NDVI & kenaikan LST +2,48°C akibat UHI, 2018–2026.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/01_UHI_Payakumbuh_2018-2026.ipynb",
    },
    {
        "nama": "Potensi PLTS Kalimantan",
        "lokasi": "Pulau Kalimantan",
        "lat": -0.50,
        "lon": 114.00,
        "portofolio": "climate",
        "ringkasan": {
            "en": "10 solar sites of 50 ha (375 MWp) targeting COD 2030; CatBoost R²=0.9667; LCOE USD 0.0524/kWh.",
            "id": "10 tapak PLTS 50 Ha (375 MWp) target COD 2030; CatBoost R²=0,9667; LCOE USD 0,0524/kWh.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/02_Potensi_PLTS_Kalimantan.ipynb",
    },
    {
        "nama": "Hidrometeorologi Sub-DAS Cileungsi",
        "lokasi": "Jawa Barat",
        "lat": -6.45,
        "lon": 106.95,
        "portofolio": "climate",
        "ringkasan": {
            "en": "Inter-calibration & EQM bias correction of CHIRPS/GPM IMERG precipitation vs rain gauges.",
            "id": "Interkalibrasi & koreksi bias EQM presipitasi CHIRPS/GPM IMERG vs stasiun lapangan.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/03_Das_Cileungsi.ipynb",
    },
    {
        "nama": "PLTS Terapung Danau Talang",
        "lokasi": "Solok, Sumatera Barat",
        "lat": -0.98,
        "lon": 100.68,
        "portofolio": "climate",
        "ringkasan": {
            "en": "Floating PV on a volcanic caldera lake: cooling effect & topographic shading via LSTM.",
            "id": "Floating PV danau kaldera vulkanik: cooling effect & bayangan topografi via LSTM.",
        },
        "colab": "https://colab.research.google.com/github/rrdaks23/RS_Klimatologi/blob/main/04_Analisis_Potensi_PLTS_Terapung_Danau_Talang.ipynb",
    },
]