
import sys
from pathlib import Path
from datetime import datetime, date
import html

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# 1. KONFIGURASI
# =========================================================

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from engine.inference_engine import calculate_burden

DATASET_PATH = ROOT_DIR / "dataset_poli_kandungan_2025_revisi.csv"

st.set_page_config(
    page_title="CarePoint - Penilaian Beban Pelayanan",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# 2. CSS
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'DM Sans', Arial, sans-serif !important;
}

.stApp {
    background: #F3F5F2;
    color: #263D43;
}

.block-container {
    max-width: 1250px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

/* TULISAN UTAMA */
h1, h2, h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong {
    color: #193A43 !important;
}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
small {
    color: #52686C !important;
}

/* LABEL WIDGET */
.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stRadio"] label,
.stApp [data-testid="stCheckbox"] label {
    color: #263D43 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* INPUT */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTimeInput input,
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #193A43 !important;
    -webkit-text-fill-color: #193A43 !important;
    border: 1px solid #AEBFB7 !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

.stTextInput input::placeholder,
.stNumberInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #687B7D !important;
    -webkit-text-fill-color: #687B7D !important;
    opacity: 1 !important;
}

/* DROPDOWN */
div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border-color: #AEBFB7 !important;
    border-radius: 9px !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] div,
div[data-baseweb="select"] input {
    color: #193A43 !important;
    -webkit-text-fill-color: #193A43 !important;
    opacity: 1 !important;
}

ul[data-testid="stSelectboxVirtualDropdown"] *,
[role="listbox"] *,
[role="option"] {
    color: #193A43 !important;
    background-color: #FFFFFF !important;
}

/* RADIO DAN CHECKBOX */
.stRadio div[role="radiogroup"] label,
.stRadio div[role="radiogroup"] label p,
.stCheckbox label,
.stCheckbox label p {
    color: #263D43 !important;
    opacity: 1 !important;
}

/* NAVIGASI */
.st-key-main_navigation [role="radiogroup"] {
    gap: 10px;
}

.st-key-main_navigation [role="radiogroup"] label {
    background: #FFFFFF;
    border: 1px solid #D3DED8;
    border-radius: 9px;
    padding: 8px 15px;
    color: #263D43 !important;
}

/* BRAND DAN JUDUL */
.brand-title {
    font-size: 25px;
    font-weight: 800;
    color: #193A43;
    letter-spacing: -0.7px;
}

.brand-subtitle {
    color: #52686C;
    font-size: 12px;
    margin-top: -3px;
}

.page-title {
    font-size: 29px;
    font-weight: 800;
    color: #193A43;
    margin-bottom: 3px;
}

.page-subtitle {
    color: #52686C;
    font-size: 14px;
    margin-bottom: 20px;
}

.section-title {
    font-size: 18px;
    font-weight: 700;
    color: #193A43;
    margin-bottom: 10px;
}

/* KARTU METRIK */
.metric-card {
    background: #FFFFFF;
    border: 1px solid #D3DED8;
    border-radius: 15px;
    padding: 19px;
    min-height: 115px;
}

.metric-label {
    color: #52686C;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.4px;
}

.metric-value {
    color: #193A43;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-caption {
    color: #52686C;
    font-size: 12px;
    margin-top: 2px;
}

/* HASIL DAN REKOMENDASI */
.result-card {
    background: #FFFFFF;
    border: 1px solid #D3DED8;
    border-radius: 18px;
    padding: 24px;
}

.result-score {
    font-size: 42px;
    font-weight: 800;
    color: #193A43;
    line-height: 1.2;
}

.result-label {
    color: #52686C;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
}

.result-description {
    color: #354F54;
    font-size: 14px;
    line-height: 1.6;
}

.recommendation-card {
    background: #EAF2ED;
    border: 1px solid #C7DCCF;
    border-radius: 14px;
    padding: 17px;
}

.recommendation-title {
    font-weight: 700;
    color: #245B47;
    margin-bottom: 5px;
}

.recommendation-text {
    color: #294F40;
    font-size: 14px;
    line-height: 1.6;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #D3DED8;
    border-radius: 14px;
    padding: 19px;
    margin-bottom: 12px;
}

.small-muted {
    color: #52686C;
    font-size: 13px;
}

/* METRIC STREAMLIT */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #D3DED8;
    padding: 15px;
    border-radius: 13px;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] *,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] *,
div[data-testid="stMetricDelta"],
div[data-testid="stMetricDelta"] * {
    color: #193A43 !important;
    opacity: 1 !important;
}

/* TABEL */
[data-testid="stDataFrame"],
[data-testid="stDataFrame"] *,
[data-testid="stTable"],
[data-testid="stTable"] * {
    color: #193A43 !important;
}

[data-testid="stDataFrame"] [role="columnheader"] {
    color: #193A43 !important;
    font-weight: 700 !important;
}

/* TOMBOL */
.stButton > button {
    background: #193A43;
    color: #FFFFFF !important;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 700;
    min-height: 43px;
}

.stButton > button *,
.stDownloadButton > button * {
    color: inherit !important;
}

.stButton > button:hover {
    background: #285560;
    color: #FFFFFF !important;
    border: none;
}

.stDownloadButton > button {
    background: #E6EFEB;
    color: #193A43 !important;
    border: 1px solid #CBDDD2;
    border-radius: 9px;
    font-weight: 700;
}

.stDownloadButton > button:hover {
    background: #D8E8DF;
    color: #193A43 !important;
}

/* TAB DAN EXPANDER */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    border-bottom: 1px solid #DCE5DF;
}

.stTabs [data-baseweb="tab"],
.stTabs [data-baseweb="tab"] * {
    color: #405A5F !important;
    font-weight: 600;
}

.stTabs [aria-selected="true"],
.stTabs [aria-selected="true"] * {
    color: #193A43 !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] details p {
    color: #193A43 !important;
}

/* NOTIFIKASI */
[data-testid="stAlert"] {
    background-color: #E7F1EB !important;
    border: 1px solid #C6DCCF !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #193A43 !important;
    -webkit-text-fill-color: #193A43 !important;
    opacity: 1 !important;
}

[data-testid="stAlert"] svg {
    fill: #26734D !important;
    color: #26734D !important;
}

/* PEMBATAS */
hr {
    border-color: #D3DED8;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. FUNGSI BANTUAN
# =========================================================

def load_dataset():
    if not DATASET_PATH.exists():
        return pd.DataFrame()

    try:
        df = pd.read_csv(DATASET_PATH)

        kolom_wajib = [
            "tanggal",
            "nama_poli",
            "jumlah_pasien",
            "kapasitas_estimasi"
        ]

        for kolom in kolom_wajib:
            if kolom not in df.columns:
                return pd.DataFrame()

        df["tanggal"] = pd.to_datetime(
            df["tanggal"],
            errors="coerce"
        )

        df["jumlah_pasien"] = pd.to_numeric(
            df["jumlah_pasien"],
            errors="coerce"
        )

        df["kapasitas_estimasi"] = pd.to_numeric(
            df["kapasitas_estimasi"],
            errors="coerce"
        )

        df = df.dropna(subset=kolom_wajib)

        return df

    except Exception as e:
        st.error(f"Gagal membaca dataset: {e}")
        return pd.DataFrame()


def get_penjelasan(kategori):
    penjelasan = {
        "Ringan": (
            "Beban pelayanan berada pada kategori ringan. "
            "Kapasitas pelayanan diperkirakan masih dapat "
            "menangani jumlah pasien."
        ),
        "Sedang": (
            "Beban pelayanan berada pada kategori sedang. "
            "Pelayanan perlu dipantau agar antrean dan waktu "
            "tunggu pasien tetap terkendali."
        ),
        "Tinggi": (
            "Beban pelayanan berada pada kategori tinggi. "
            "Jumlah pasien menunjukkan tekanan yang lebih besar "
            "terhadap kapasitas pelayanan."
        )
    }

    return penjelasan.get(kategori, "Kategori belum tersedia.")


def get_rekomendasi(kategori):
    rekomendasi = {
        "Ringan": (
            "Pertahankan pengaturan pelayanan yang berjalan. "
            "Kapasitas yang tersedia dapat dimanfaatkan untuk "
            "menjaga kelancaran pemeriksaan pasien."
        ),
        "Sedang": (
            "Pantau jumlah pasien dan waktu tunggu secara berkala. "
            "Pengaturan antrean dan jadwal pemeriksaan perlu "
            "diperhatikan agar pelayanan tetap berjalan baik."
        ),
        "Tinggi": (
            "Perlu dilakukan evaluasi kapasitas pelayanan. "
            "Pertimbangkan pengaturan ulang jadwal, antrean, "
            "atau dukungan petugas sesuai kondisi pelayanan."
        )
    }

    return rekomendasi.get(kategori, "Rekomendasi belum tersedia.")


def get_warna_kategori(kategori):
    warna = {
        "Ringan": {
            "background": "#E4F2E9",
            "text": "#26734D"
        },
        "Sedang": {
            "background": "#FFF1D8",
            "text": "#98651B"
        },
        "Tinggi": {
            "background": "#FBE5E3",
            "text": "#B43F36"
        }
    }

    return warna.get(
        kategori,
        {"background": "#E8ECEA", "text": "#52666A"}
    )


def tampilkan_badge(kategori):
    warna = get_warna_kategori(kategori)

    st.markdown(
        f"""
        <span style="
            background:{warna['background']};
            color:{warna['text']};
            padding:7px 15px;
            border-radius:20px;
            font-size:13px;
            font-weight:800;">
            {html.escape(str(kategori))}
        </span>
        """,
        unsafe_allow_html=True
    )


def hitung_pemakaian(jumlah_pasien, kapasitas):
    if kapasitas <= 0:
        return 0

    return (jumlah_pasien / kapasitas) * 100


def show_metric_card(label, value, caption=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{html.escape(str(label))}</div>
            <div class="metric-value">{html.escape(str(value))}</div>
            <div class="metric-caption">{html.escape(str(caption))}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def tampilkan_header():
    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown(
            """
            <div class="brand-title">CarePoint</div>
            <div class="brand-subtitle">
                Sistem Pendukung Keputusan Beban Pelayanan Rawat Jalan
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div style="text-align:right; padding-top:8px;">
                <span style="
                    background:#E4F2E9;
                    color:#26734D;
                    padding:8px 13px;
                    border-radius:20px;
                    font-size:12px;
                    font-weight:700;">
                    ● Sistem Siap Digunakan
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()


def tampilkan_hasil(hasil, jumlah_pasien, kapasitas):
    skor = float(hasil["nilai_akhir"])
    kategori = hasil["kategori"]

    warna = get_warna_kategori(kategori)

    pemakaian = hitung_pemakaian(
        jumlah_pasien,
        kapasitas
    )

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-label">Hasil Analisis Beban Pelayanan</div>
            <div style="
                display:flex;
                align-items:center;
                justify-content:space-between;
                gap:12px;
                flex-wrap:wrap;
                margin-top:12px;">
                <div class="result-score">{skor:.2f}</div>
                <span style="
                    background:{warna['background']};
                    color:{warna['text']};
                    padding:8px 17px;
                    border-radius:20px;
                    font-weight:800;
                    font-size:14px;">
                    {html.escape(str(kategori))}
                </span>
            </div>
            <div class="small-muted" style="margin-top:5px;">
                Skor Fuzzy Mamdani · Skala 0–100
            </div>
            <hr style="margin-top:18px; margin-bottom:15px;">
            <div class="result-description">
                {html.escape(get_penjelasan(kategori))}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        f"""
        <div class="recommendation-card">
            <div class="recommendation-title">
                Rekomendasi Pelayanan
            </div>
            <div class="recommendation-text">
                {html.escape(get_rekomendasi(kategori))}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("#### Pemakaian Kapasitas")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Jumlah Pasien",
            f"{jumlah_pasien} pasien"
        )

    with col2:
        st.metric(
            "Kapasitas Estimasi",
            f"{kapasitas} pasien"
        )

    st.metric(
        "Persentase Pemakaian Kapasitas",
        f"{pemakaian:.1f}%"
    )

    if pemakaian > 100:
        st.markdown(
            """
            <div style="
                background:#FBE5E3;
                border:1px solid #E9BDB8;
                border-radius:10px;
                padding:13px 16px;
                color:#8F302A;
                font-weight:600;">
                Jumlah pasien melebihi kapasitas pelayanan yang diestimasi.
            </div>
            """,
            unsafe_allow_html=True
        )

    elif pemakaian == 100:
        st.markdown(
            """
            <div style="
                background:#FFF1D8;
                border:1px solid #EAD4A9;
                border-radius:10px;
                padding:13px 16px;
                color:#805817;
                font-weight:600;">
                Jumlah pasien sama dengan kapasitas pelayanan yang diestimasi.
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            """
            <div style="
                background:#E7F1EB;
                border:1px solid #C6DCCF;
                border-radius:10px;
                padding:13px 16px;
                color:#245B47;
                font-weight:600;">
                Jumlah pasien masih berada di bawah kapasitas pelayanan yang diestimasi.
            </div>
            """,
            unsafe_allow_html=True
        )


def buat_grafik_perbandingan(jumlah_pasien, kapasitas):
    fig, ax = plt.subplots(figsize=(7, 3.2))

    nama = ["Jumlah Pasien", "Kapasitas"]
    nilai = [jumlah_pasien, kapasitas]

    bars = ax.bar(
        nama,
        nilai,
        width=0.48,
        color=["#4B8C78", "#193A43"]
    )

    ax.set_ylabel("Jumlah Pasien")
    ax.set_title("Perbandingan Jumlah Pasien dan Kapasitas")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.2)

    for bar in bars:
        tinggi = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            tinggi,
            f"{int(tinggi)}",
            ha="center",
            va="bottom",
            fontweight="bold"
        )

    st.pyplot(fig)
    plt.close(fig)


# =========================================================
# 4. SESSION STATE
# =========================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "last_input" not in st.session_state:
    st.session_state.last_input = None


# =========================================================
# 5. HEADER DAN NAVIGASI
# =========================================================

tampilkan_header()

halaman = st.radio(
    "Navigasi",
    [
        "Dashboard",
        "Riwayat Penilaian",
        "Informasi Sistem"
    ],
    horizontal=True,
    label_visibility="collapsed",
    key="main_navigation"
)

st.write("")


# =========================================================
# 6. HALAMAN DASHBOARD
# =========================================================

if halaman == "Dashboard":

    st.markdown(
        '<div class="page-title">Dashboard Penilaian</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Lakukan penilaian beban pelayanan Poli Kandungan '
        'berdasarkan jumlah pasien dan kapasitas pelayanan.'
        '</div>',
        unsafe_allow_html=True
    )

    df = load_dataset()

    st.markdown("### Sumber Data")

    sumber = st.radio(
        "Pilih sumber data",
        ["Dataset", "Input Manual"],
        horizontal=True,
        label_visibility="collapsed"
    )

    jumlah_pasien = None
    kapasitas = None
    tanggal_penilaian = date.today()

    # DATASET
    if sumber == "Dataset":

        if df.empty:
            st.markdown(
                """
                <div style="
                    background:#FFF1D8;
                    border:1px solid #EAD4A9;
                    border-radius:10px;
                    padding:13px 16px;
                    color:#805817;
                    font-weight:600;">
                    Dataset tidak ditemukan atau format kolomnya tidak sesuai.
                    Pastikan file dataset berada di folder utama project.
                </div>
                """,
                unsafe_allow_html=True
            )

        else:
            daftar_tanggal = sorted(
                df["tanggal"].dt.date.unique()
            )

            tanggal_penilaian = st.date_input(
                "Pilih Tanggal Data",
                value=daftar_tanggal[0],
                min_value=min(daftar_tanggal),
                max_value=max(daftar_tanggal)
            )

            data_tanggal = df[
                df["tanggal"].dt.date == tanggal_penilaian
            ]

            if data_tanggal.empty:
                st.markdown(
                    """
                    <div style="
                        background:#FFF1D8;
                        border:1px solid #EAD4A9;
                        border-radius:10px;
                        padding:13px 16px;
                        color:#805817;
                        font-weight:600;">
                        Tidak ada data untuk tanggal yang dipilih.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:
                daftar_poli = sorted(
                    data_tanggal["nama_poli"].astype(str).unique()
                )

                poli = st.selectbox(
                    "Pilih Poli",
                    daftar_poli
                )

                data_poli = data_tanggal[
                    data_tanggal["nama_poli"].astype(str) == poli
                ]

                if not data_poli.empty:
                    baris = data_poli.iloc[0]

                    jumlah_pasien = int(
                        baris["jumlah_pasien"]
                    )

                    kapasitas = int(
                        baris["kapasitas_estimasi"]
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        show_metric_card(
                            "Jumlah Pasien",
                            jumlah_pasien,
                            "Pasien pada tanggal terpilih"
                        )

                    with col2:
                        show_metric_card(
                            "Kapasitas Pelayanan",
                            kapasitas,
                            "Estimasi pasien per hari"
                        )

                    st.caption(
                        "Catatan: data jumlah pasien harian pada dataset "
                        "merupakan data simulasi."
                    )

    # INPUT MANUAL
    else:

        st.markdown("### Masukkan Data Pelayanan")

        with st.container(border=True):

            tanggal_penilaian = st.date_input(
                "Tanggal Penilaian",
                value=date.today()
            )

            col1, col2 = st.columns(2)

            with col1:
                jumlah_pasien = st.number_input(
                    "Jumlah Pasien",
                    min_value=0,
                    max_value=200,
                    value=70,
                    step=1
                )

            with col2:
                kapasitas = st.number_input(
                    "Kapasitas Pelayanan",
                    min_value=1,
                    max_value=200,
                    value=50,
                    step=1
                )

    st.write("")

    # VALIDASI DAN PROSES
    if jumlah_pasien is not None and kapasitas is not None:

        if st.button(
            "Proses Penilaian",
            use_container_width=True
        ):

            if jumlah_pasien < 0:
                st.markdown(
                    """
                    <div style="background:#FBE5E3;color:#8F302A;
                    border:1px solid #E9BDB8;border-radius:10px;
                    padding:13px 16px;font-weight:600;">
                    Jumlah pasien tidak boleh kurang dari nol.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            elif jumlah_pasien > 200:
                st.markdown(
                    """
                    <div style="background:#FBE5E3;color:#8F302A;
                    border:1px solid #E9BDB8;border-radius:10px;
                    padding:13px 16px;font-weight:600;">
                    Jumlah pasien tidak boleh lebih dari 200.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            elif kapasitas <= 0:
                st.markdown(
                    """
                    <div style="background:#FBE5E3;color:#8F302A;
                    border:1px solid #E9BDB8;border-radius:10px;
                    padding:13px 16px;font-weight:600;">
                    Kapasitas pelayanan harus lebih dari nol.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            elif kapasitas > 200:
                st.markdown(
                    """
                    <div style="background:#FBE5E3;color:#8F302A;
                    border:1px solid #E9BDB8;border-radius:10px;
                    padding:13px 16px;font-weight:600;">
                    Kapasitas pelayanan tidak boleh lebih dari 200.
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:
                try:
                    hasil = calculate_burden(
                        int(jumlah_pasien),
                        int(kapasitas)
                    )

                    st.session_state.last_result = hasil

                    st.session_state.last_input = {
                        "tanggal": str(tanggal_penilaian),
                        "sumber": sumber,
                        "jumlah_pasien": int(jumlah_pasien),
                        "kapasitas": int(kapasitas)
                    }

                    catatan = {
                        "Waktu Penilaian": datetime.now().strftime(
                            "%d-%m-%Y %H:%M:%S"
                        ),
                        "Tanggal Data": str(tanggal_penilaian),
                        "Sumber Data": sumber,
                        "Jumlah Pasien": int(jumlah_pasien),
                        "Kapasitas Pelayanan": int(kapasitas),
                        "Pemakaian Kapasitas (%)": round(
                            hitung_pemakaian(
                                int(jumlah_pasien),
                                int(kapasitas)
                            ),
                            2
                        ),
                        "Nilai Beban": round(
                            float(hasil["nilai_akhir"]),
                            2
                        ),
                        "Kategori": hasil["kategori"]
                    }

                    st.session_state.history.append(catatan)

                    st.markdown(
                        """
                        <div style="
                            background:#E7F1EB;
                            border:1px solid #C6DCCF;
                            border-radius:10px;
                            padding:13px 16px;
                            color:#245B47;
                            font-weight:600;">
                            Penilaian berhasil dilakukan.
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except ValueError as e:
                    st.markdown(
                        f"""
                        <div style="
                            background:#FBE5E3;
                            border:1px solid #E9BDB8;
                            border-radius:10px;
                            padding:13px 16px;
                            color:#8F302A;
                            font-weight:600;">
                            Input tidak valid: {html.escape(str(e))}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:
                    st.markdown(
                        f"""
                        <div style="
                            background:#FBE5E3;
                            border:1px solid #E9BDB8;
                            border-radius:10px;
                            padding:13px 16px;
                            color:#8F302A;
                            font-weight:600;">
                            Terjadi kesalahan saat proses penilaian:
                            {html.escape(str(e))}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

    # HASIL PENILAIAN
    if st.session_state.last_result is not None:

        hasil = st.session_state.last_result
        data_input = st.session_state.last_input

        st.divider()

        st.markdown("### Hasil Penilaian Terakhir")

        col1, col2 = st.columns([1, 1])

        with col1:
            tampilkan_hasil(
                hasil,
                data_input["jumlah_pasien"],
                data_input["kapasitas"]
            )

        with col2:
            st.markdown("#### Grafik Perbandingan")

            buat_grafik_perbandingan(
                data_input["jumlah_pasien"],
                data_input["kapasitas"]
            )

            st.markdown("#### Informasi Penilaian")

            st.write(
                f"**Tanggal Data:** {data_input['tanggal']}"
            )

            st.write(
                f"**Sumber Data:** {data_input['sumber']}"
            )

            st.write(
                f"**Waktu Proses:** "
                f"{datetime.now().strftime('%H:%M:%S')}"
            )

        # DETAIL PERHITUNGAN
        with st.expander("Lihat Detail Perhitungan Fuzzy Mamdani"):

            st.markdown("#### Fuzzifikasi")

            fuzzifikasi = hasil.get("fuzzifikasi", {})

            if isinstance(fuzzifikasi, dict):
                st.json(fuzzifikasi)
            else:
                st.write(fuzzifikasi)

            st.markdown("#### Aturan Fuzzy yang Aktif")

            aturan_aktif = hasil.get("aturan_aktif", [])

            if aturan_aktif:
                st.write(aturan_aktif)
            else:
                st.info(
                    "Tidak ada informasi aturan aktif yang tersedia."
                )

            st.markdown("#### Nilai Agregasi")

            agregasi = hasil.get("agregasi")

            if agregasi is not None:
                st.write(agregasi)
            else:
                st.info(
                    "Informasi agregasi tidak tersedia."
                )


# =========================================================
# 7. HALAMAN RIWAYAT PENILAIAN
# =========================================================

elif halaman == "Riwayat Penilaian":

    st.markdown(
        '<div class="page-title">Riwayat Penilaian</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Daftar hasil penilaian beban pelayanan yang telah dilakukan.'
        '</div>',
        unsafe_allow_html=True
    )

    if len(st.session_state.history) == 0:

        st.markdown(
            """
            <div style="
                background:#EAF0ED;
                border:1px solid #D3DED8;
                border-radius:10px;
                padding:13px 16px;
                color:#354F54;
                font-weight:600;">
                Belum ada riwayat penilaian. Silakan lakukan
                penilaian terlebih dahulu.
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        df_history = pd.DataFrame(
            st.session_state.history
        )

        # STATISTIK
        total_penilaian = len(df_history)

        rata_rata = df_history["Nilai Beban"].mean()

        jumlah_ringan = (
            df_history["Kategori"] == "Ringan"
        ).sum()

        jumlah_sedang = (
            df_history["Kategori"] == "Sedang"
        ).sum()

        jumlah_tinggi = (
            df_history["Kategori"] == "Tinggi"
        ).sum()

        st.markdown("### Ringkasan Penilaian")

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            show_metric_card(
                "Total Penilaian",
                total_penilaian,
                "Seluruh penilaian"
            )

        with col2:
            show_metric_card(
                "Rata-rata Skor",
                f"{rata_rata:.2f}",
                "Skor Fuzzy"
            )

        with col3:
            show_metric_card(
                "Ringan",
                jumlah_ringan,
                "Jumlah penilaian"
            )

        with col4:
            show_metric_card(
                "Sedang",
                jumlah_sedang,
                "Jumlah penilaian"
            )

        with col5:
            show_metric_card(
                "Tinggi",
                jumlah_tinggi,
                "Jumlah penilaian"
            )

        st.write("")
        st.divider()

        # TABEL RIWAYAT
        st.markdown("### Daftar Riwayat")

        st.dataframe(
            df_history,
            use_container_width=True,
            hide_index=True
        )

        # DETAIL RIWAYAT
        st.markdown("### Detail Penilaian")

        pilihan_riwayat = list(
            range(len(df_history) - 1, -1, -1)
        )

        pilihan = st.selectbox(
            "Pilih riwayat yang ingin dilihat",
            pilihan_riwayat,
            format_func=lambda i: (
                f"{df_history.iloc[i]['Waktu Penilaian']} - "
                f"{df_history.iloc[i]['Kategori']} "
                f"({df_history.iloc[i]['Nilai Beban']})"
            )
        )

        detail = df_history.iloc[pilihan]

        col1, col2, col3 = st.columns(3)

        with col1:
            show_metric_card(
                "Jumlah Pasien",
                int(detail["Jumlah Pasien"]),
                "Pasien"
            )

        with col2:
            show_metric_card(
                "Kapasitas",
                int(detail["Kapasitas Pelayanan"]),
                "Estimasi pasien"
            )

        with col3:
            show_metric_card(
                "Skor Fuzzy",
                f"{detail['Nilai Beban']:.2f}",
                str(detail["Kategori"])
            )

        st.write("")

        tampilkan_badge(detail["Kategori"])

        st.markdown("#### Rekomendasi")

        st.write(
            get_rekomendasi(detail["Kategori"])
        )

        st.write(
            f"**Tanggal Data:** {detail['Tanggal Data']}"
        )

        st.write(
            f"**Waktu Penilaian:** {detail['Waktu Penilaian']}"
        )

        st.write(
            f"**Sumber Data:** {detail['Sumber Data']}"
        )

        st.write(
            f"**Pemakaian Kapasitas:** "
            f"{detail['Pemakaian Kapasitas (%)']:.2f}%"
        )

        # GRAFIK DISTRIBUSI KATEGORI DIHAPUS.
        # Ringkasan jumlah Ringan, Sedang, dan Tinggi
        # sudah tersedia pada bagian Ringkasan Penilaian.

        st.divider()

        # DOWNLOAD CSV
        st.markdown("### Ekspor Riwayat")

        csv = df_history.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "Download Riwayat CSV",
            data=csv,
            file_name="riwayat_penilaian.csv",
            mime="text/csv",
            use_container_width=True
        )

        # HAPUS RIWAYAT
        if st.button(
            "Hapus Seluruh Riwayat",
            use_container_width=True
        ):

            st.session_state.history = []

            st.session_state.last_result = None

            st.session_state.last_input = None

            st.rerun()


# =========================================================
# 8. HALAMAN INFORMASI SISTEM
# =========================================================

elif halaman == "Informasi Sistem":

    st.markdown(
        '<div class="page-title">Informasi Sistem</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Informasi mengenai tujuan, variabel, dan metode '
        'yang digunakan dalam aplikasi CarePoint.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="info-card">
            <h3>CarePoint</h3>
            <p>
                CarePoint merupakan sistem pendukung keputusan
                untuk membantu melakukan penilaian beban pelayanan
                rawat jalan pada Poli Kandungan.
            </p>
            <p>
                Sistem menggunakan metode Fuzzy Mamdani dengan
                mempertimbangkan jumlah pasien dan kapasitas pelayanan.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Variabel Sistem")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="info-card">
                <h4>1. Jumlah Pasien</h4>
                <p>
                    Menunjukkan jumlah pasien yang mendapatkan
                    pelayanan pada hari tertentu.
                </p>
                <p><b>Himpunan fuzzy:</b></p>
                <ul>
                    <li>Rendah</li>
                    <li>Sedang</li>
                    <li>Tinggi</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="info-card">
                <h4>2. Kapasitas Pelayanan</h4>
                <p>
                    Menunjukkan estimasi jumlah pasien yang dapat
                    dilayani dalam satu hari.
                </p>
                <p><b>Himpunan fuzzy:</b></p>
                <ul>
                    <li>Rendah</li>
                    <li>Sedang</li>
                    <li>Tinggi</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Variabel Output")

    st.markdown(
        """
        <div class="info-card">
            <h4>Penilaian Beban Pelayanan</h4>
            <p>
                Hasil perhitungan sistem berupa skor pada rentang
                0 sampai 100 dan dikelompokkan menjadi tiga kategori:
            </p>
            <ul>
                <li><b>Ringan:</b> beban pelayanan ringan.</li>
                <li><b>Sedang:</b> beban pelayanan sedang.</li>
                <li><b>Tinggi:</b> beban pelayanan tinggi.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Tahapan Metode Fuzzy Mamdani")

    tahapan = [
        (
            "1. Fuzzifikasi",
            "Mengubah nilai jumlah pasien dan kapasitas pelayanan "
            "menjadi derajat keanggotaan fuzzy."
        ),
        (
            "2. Pembentukan Aturan",
            "Menggunakan 9 aturan fuzzy untuk menentukan hubungan "
            "antara kondisi jumlah pasien dan kapasitas pelayanan."
        ),
        (
            "3. Inferensi",
            "Menggunakan operator MIN untuk menentukan kekuatan "
            "aturan yang aktif."
        ),
        (
            "4. Komposisi Aturan",
            "Menggabungkan hasil aturan menggunakan operator MAX."
        ),
        (
            "5. Defuzzifikasi",
            "Mengubah hasil fuzzy menjadi nilai tegas menggunakan "
            "metode Centroid."
        )
    ]

    for judul, deskripsi in tahapan:

        st.markdown(
            f"""
            <div class="info-card">
                <h4>{html.escape(judul)}</h4>
                <p>{html.escape(deskripsi)}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Informasi Dataset")

    st.markdown(
        """
        <div class="info-card">
            <p>
                Dataset digunakan sebagai sumber data simulasi
                jumlah pasien dan kapasitas pelayanan harian.
            </p>
            <p>
                Data harian merupakan hasil pembagian simulasi
                berdasarkan total kunjungan bulanan, bukan catatan
                kunjungan harian aktual dari satu rumah sakit.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# 9. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#718184;
        font-size:12px;
        padding:8px;">
        CarePoint · Sistem Pendukung Keputusan Penilaian
        Beban Pelayanan Rawat Jalan
    </div>
    """,
    unsafe_allow_html=True
)
