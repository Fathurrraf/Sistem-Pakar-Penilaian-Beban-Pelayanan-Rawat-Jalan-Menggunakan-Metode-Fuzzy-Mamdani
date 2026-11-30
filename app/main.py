import sys
from pathlib import Path
from html import escape

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from engine.inference_engine import calculate_burden


# =====================================================
# 1. KONFIGURASI
# =====================================================

st.set_page_config(
    page_title="Sistem Pakar Beban Rawat Jalan",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #172b4d;
    --blue: #2457a7;
    --blue-dark: #194786;
    --muted: #52627a;
    --border: #dce4ee;
    --page: #f4f7fb;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--page);
    color: var(--navy);
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stHeader"] {
    background: var(--page);
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: #263b59;
}

/* HEADER */

.header-label {
    color: var(--blue);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.header-title {
    color: var(--navy);
    font-size: 30px;
    font-weight: 800;
    margin-top: 7px;
    margin-bottom: 5px;
}

.header-description {
    color: var(--muted);
    font-size: 14px;
    margin-bottom: 25px;
}

.section-title {
    color: var(--navy);
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 5px;
}

.section-description {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 18px;
}

/* PANEL */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
}

/* INPUT */

.stNumberInput input {
    background: #ffffff !important;
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
    border: 1px solid #cbd6e3 !important;
    border-radius: 8px !important;
}

/* BUTTON */

.stButton > button,
.stDownloadButton > button {
    border-radius: 8px;
    font-weight: 600;
    min-height: 43px;
}

.stButton > button[kind="primary"] {
    background: var(--blue) !important;
    color: #ffffff !important;
    border: 1px solid var(--blue) !important;
}

.stButton > button[kind="primary"]:hover {
    background: var(--blue-dark) !important;
}

.stButton > button:not([kind="primary"]),
.stDownloadButton > button {
    background: #ffffff !important;
    color: var(--blue) !important;
    border: 1px solid #cbd6e3 !important;
}

/* METRIC */

div[data-testid="stMetric"] {
    background: #ffffff !important;
    border: 1px solid var(--border) !important;
    padding: 17px;
    border-radius: 11px;
}

div[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
}

div[data-testid="stMetricValue"] {
    color: var(--navy) !important;
}

/* NAVIGASI HASIL - RADIO HORIZONTAL */

div[role="radiogroup"] {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    background: #ffffff;
    padding: 12px;
    border: 1px solid var(--border);
    border-radius: 10px;
    margin-bottom: 20px;
}

div[role="radiogroup"] label {
    background: #f1f5fa;
    border: 1px solid #dce4ee;
    border-radius: 7px;
    padding: 9px 16px;
    margin: 0 !important;
    color: #34445c !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

div[role="radiogroup"] label p {
    color: #34445c !important;
    opacity: 1 !important;
}

div[role="radiogroup"] label:has(input:checked) {
    background: #2457a7 !important;
    border-color: #2457a7 !important;
}

div[role="radiogroup"] label:has(input:checked) p {
    color: #ffffff !important;
    font-weight: 700 !important;
}

div[role="radiogroup"] label:hover {
    border-color: #2457a7 !important;
}

/* TABEL */

.custom-table-wrapper {
    width: 100%;
    overflow-x: auto;
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 10px;
    margin-top: 10px;
    margin-bottom: 18px;
}

.custom-table {
    width: 100%;
    border-collapse: collapse;
    background: #ffffff;
    color: #263b59;
    font-size: 13px;
}

.custom-table th {
    background: #edf3fa;
    color: #263b59;
    text-align: left;
    padding: 13px 15px;
    font-weight: 700;
    border-bottom: 1px solid var(--border);
    white-space: nowrap;
}

.custom-table td {
    background: #ffffff;
    color: #263b59;
    padding: 13px 15px;
    border-bottom: 1px solid #edf0f5;
}

.custom-table tr:last-child td {
    border-bottom: none;
}

.custom-table tr:hover td {
    background: #f7faff;
}

/* HASIL */

.result-panel {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 25px;
    margin-top: 10px;
}

.result-label {
    color: var(--muted);
    font-size: 13px;
    font-weight: 700;
    letter-spacing: .4px;
}

.result-number {
    color: var(--blue);
    font-size: 46px;
    font-weight: 800;
    margin: 8px 0;
    line-height: 1.2;
}

.result-category {
    color: var(--navy);
    font-size: 22px;
    font-weight: 800;
}

.result-description {
    color: var(--muted);
    font-size: 13px;
    margin-top: 8px;
}

/* GLOBAL TEXT CONTRAST */

.stApp,
.stApp [data-testid="stAppViewContainer"],
.stApp [data-testid="stVerticalBlock"] {
    color: #1e293b !important;
}

.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown h4,
.stMarkdown h5,
.stMarkdown p,
.stMarkdown li,
.stMarkdown span {
    opacity: 1 !important;
}

.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown h4,
.stMarkdown h5 {
    color: #172b4d !important;
}

.stMarkdown p,
.stMarkdown li {
    color: #334155 !important;
}

.header-label {
    color: #2457a7 !important;
}

.header-title,
.section-title {
    color: #172b4d !important;
}

.header-description,
.section-description {
    color: #475569 !important;
}

/* Semua label widget */

.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stDateInput label,
.stTextArea label,
.stRadio > label,
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] span {
    color: #263b59 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #263b59 !important;
    font-weight: 600 !important;
}

/* Teks bantuan dan caption */

.stCaption,
.stCaption p,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
[data-testid="stTooltipContent"] {
    color: #52627a !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #52627a !important;
}

/* Metric */

div[data-testid="stMetric"],
div[data-testid="stMetric"] label,
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] *,
div[data-testid="stMetricDelta"] {
    opacity: 1 !important;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricLabel"] span {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
    font-weight: 600 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] *,
div[data-testid="stMetricValue"] div {
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
}

/* Input dan nilai yang diketik */

.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
    background-color: #ffffff !important;
    opacity: 1 !important;
}

/* Tabel HTML custom */

.custom-table,
.custom-table th,
.custom-table td {
    opacity: 1 !important;
}

.custom-table th {
    color: #1e3558 !important;
    -webkit-text-fill-color: #1e3558 !important;
}

.custom-table td {
    color: #263b59 !important;
    -webkit-text-fill-color: #263b59 !important;
}

/* Tabel/dataframe bawaan Streamlit */

[data-testid="stDataFrame"],
[data-testid="stDataFrame"] *,
[data-testid="stTable"],
[data-testid="stTable"] * {
    opacity: 1 !important;
}

/* Radio navigasi */

div[role="radiogroup"] label {
    opacity: 1 !important;
}

div[role="radiogroup"] label p {
    color: #34445c !important;
    opacity: 1 !important;
}

div[role="radiogroup"] label:has(input:checked) p {
    color: #ffffff !important;
}

/* Sidebar */

[data-testid="stSidebar"],
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] .stCaption {
    color: #263b59 !important;
    opacity: 1 !important;
}

/* Hasil penilaian dan footer */

.result-label {
    color: #475569 !important;
}

.result-number {
    color: #2457a7 !important;
}

.result-category {
    color: #172b4d !important;
}

.result-description {
    color: #475569 !important;
}

.footer {
    color: #52627a !important;
}

/* FOOTER */

hr {
    border-color: var(--border);
}

.footer {
    text-align: center;
    color: #66758a;
    font-size: 12px;
    padding-top: 20px;
}

/* ==========================================
   PERBAIKAN KONTRAS FINAL
   ========================================== */

/* LABEL INPUT DASHBOARD */

.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] *,
.stApp div[data-testid="stNumberInput"] label,
.stApp div[data-testid="stNumberInput"] label * {
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

.stApp div[data-testid="stNumberInput"] input {
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
    background-color: #ffffff !important;
    opacity: 1 !important;
}

.input-label {
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
    font-size: 14px !important;
    font-weight: 800 !important;
    margin: 0 0 7px 0 !important;
}

/* KARTU METRIK RIWAYAT */

.metric-card {
    background: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 11px !important;
    padding: 17px 19px !important;
    min-height: 95px !important;
}

.metric-card-label {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
    margin-bottom: 8px !important;
}

.metric-card-value {
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
    font-size: 29px !important;
    font-weight: 800 !important;
    line-height: 1.2 !important;
    opacity: 1 !important;
}

/* TABEL RIWAYAT */

.custom-table-wrapper {
    background: #ffffff !important;
    border: 1px solid #b8c6d8 !important;
}

.custom-table {
    background: #ffffff !important;
    color: #172b4d !important;
}

.custom-table thead th,
.custom-table th {
    background: #dce7f5 !important;
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

.custom-table tbody td,
.custom-table td {
    background: #ffffff !important;
    color: #263b59 !important;
    -webkit-text-fill-color: #263b59 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

.custom-table tbody tr:nth-child(even) td {
    background: #f4f7fb !important;
}

.custom-table tbody tr:hover td {
    background: #eaf1fa !important;
}

.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricLabel"] *,
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricValue"] * {
    opacity: 1 !important;
}

.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricLabel"] * {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
}

.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricValue"] * {
    color: #172b4d !important;
    -webkit-text-fill-color: #172b4d !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. FUNGSI TABEL DAN METRIK
# =====================================================

def show_table(headers, rows):

    html = '<div class="custom-table-wrapper">'
    html += '<table class="custom-table">'
    html += '<thead><tr>'

    for header in headers:
        html += f'<th>{escape(str(header))}</th>'

    html += '</tr></thead><tbody>'

    for row in rows:
        html += '<tr>'

        for value in row:
            html += f'<td>{escape(str(value))}</td>'

        html += '</tr>'

    html += '</tbody></table></div>'

    st.markdown(html, unsafe_allow_html=True)


def show_metric_card(label, value):

    html = f"""
    <div class="metric-card">
        <div class="metric-card-label">{escape(str(label))}</div>
        <div class="metric-card-value">{escape(str(value))}</div>
    </div>
    """

    st.markdown(html, unsafe_allow_html=True)


# =====================================================
# 4. SESSION STATE
# =====================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# =====================================================
# 5. HEADER HALAMAN
# =====================================================

def show_header(label, title, description):

    st.markdown(
        f"""
        <div class="header-label">{label}</div>
        <div class="header-title">{title}</div>
        <div class="header-description">{description}</div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# 6. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("## 🏥 Sistem Pakar")
    st.caption("Penilaian Beban Pelayanan Rawat Jalan")

    st.divider()

    halaman = st.radio(
        "MENU UTAMA",
        [
            "Dashboard",
            "Riwayat Penilaian",
            "Informasi Sistem"
        ],
        key="menu_utama"
    )

    st.divider()

    st.markdown("**Metode Inferensi**")
    st.caption("Fuzzy Mamdani")
    st.caption("Operator AND : MIN")
    st.caption("Implikasi : MIN")
    st.caption("Agregasi : MAX")
    st.caption("Defuzzifikasi : Centroid")

    st.divider()

    st.caption("Prototipe akademik")
    st.caption("Versi 1.0")


# =====================================================
# 7. DASHBOARD
# =====================================================

if halaman == "Dashboard":

    show_header(
        "SISTEM PAKAR / DASHBOARD",
        "Penilaian Beban Pelayanan",
        "Analisis tingkat beban pelayanan rawat jalan berdasarkan jumlah pasien dan kapasitas pelayanan harian."
    )

    st.markdown(
        '<div class="section-title">Input Data Pelayanan</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">Masukkan data pelayanan untuk memulai proses penilaian.</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                '<div class="input-label">Jumlah Pasien</div>',
                unsafe_allow_html=True
            )

            jumlah_pasien = st.number_input(
                "Jumlah Pasien",
                min_value=0,
                max_value=200,
                value=100,
                step=1,
                help="Total pasien rawat jalan yang dilayani seluruh unit dalam satu hari.",
                label_visibility="collapsed"
            )

        with col2:

            st.markdown(
                '<div class="input-label">Kapasitas Pelayanan</div>',
                unsafe_allow_html=True
            )

            kapasitas = st.number_input(
                "Kapasitas Pelayanan",
                min_value=1,
                max_value=200,
                value=100,
                step=1,
                help="Jumlah maksimum pasien yang dapat dilayani seluruh unit rawat jalan dalam satu hari.",
                label_visibility="collapsed"
            )

        st.caption(
            "Rentang input masing-masing variabel adalah 0–200 pasien per hari."
        )

        proses = st.button(
            "Proses Penilaian",
            type="primary",
            use_container_width=True
        )

    # PROSES FUZZY

    if proses:

        try:

            hasil = calculate_burden(
                int(jumlah_pasien),
                int(kapasitas)
            )

            st.session_state.last_result = hasil

            st.session_state.history.append({
                "Jumlah Pasien": int(jumlah_pasien),
                "Kapasitas Pelayanan": int(kapasitas),
                "Nilai Beban": round(
                    hasil["nilai_akhir"], 2
                ),
                "Kategori": hasil["kategori"]
            })

        except ValueError as error:

            st.error(str(error))
            st.session_state.last_result = None

    hasil = st.session_state.last_result

    # HASIL PENILAIAN

    if hasil is not None:

        st.write("")

        st.markdown(
            '<div class="section-title">Hasil Penilaian</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">Ringkasan hasil pengolahan menggunakan metode Fuzzy Mamdani.</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Jumlah Pasien",
                f"{hasil['jumlah_pasien']} pasien"
            )

        with col2:

            st.metric(
                "Kapasitas Pelayanan",
                f"{hasil['kapasitas_pelayanan']} pasien"
            )

        with col3:

            st.metric(
                "Aturan Aktif",
                f"{len(hasil['aturan_aktif'])} aturan"
            )

        deskripsi = {
            "Ringan": "Beban pelayanan berada pada kategori ringan.",
            "Sedang": "Beban pelayanan berada pada kategori sedang.",
            "Tinggi": "Beban pelayanan berada pada kategori tinggi."
        }

        st.markdown(
            f"""
            <div class="result-panel">
                <div class="result-label">
                    NILAI TINGKAT BEBAN PELAYANAN
                </div>
                <div class="result-number">
                    {hasil['nilai_akhir']:.2f}
                </div>
                <div class="result-category">
                    {escape(hasil['kategori'])}
                </div>
                <div class="result-description">
                    {deskripsi[hasil['kategori']]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        # NAVIGASI PENGGANTI ST.TABS

        tampilan = st.radio(
            "Pilih tampilan hasil",
            [
                "Visualisasi",
                "Proses Perhitungan",
                "Aturan Aktif"
            ],
            horizontal=True,
            label_visibility="collapsed",
            key="navigasi_hasil"
        )

        # =================================================
        # TAMPILAN 1: VISUALISASI
        # =================================================

        if tampilan == "Visualisasi":

            st.markdown("### Grafik Hasil Agregasi Fuzzy")

            st.caption(
                "Grafik menunjukkan hasil penggabungan fungsi keanggotaan output."
            )

            fig, ax = plt.subplots(
                figsize=(10, 3.8),
                facecolor="white"
            )

            ax.set_facecolor("white")

            ax.plot(
                hasil["universe"],
                hasil["agregasi"],
                linewidth=2.8,
                label="Hasil Agregasi"
            )

            ax.fill_between(
                hasil["universe"],
                hasil["agregasi"],
                alpha=0.12
            )

            ax.axvline(
                hasil["nilai_akhir"],
                linestyle="--",
                linewidth=1.8,
                label=f"Centroid {hasil['nilai_akhir']:.2f}"
            )

            ax.set_xlim(0, 100)
            ax.set_ylim(0, 1.05)

            ax.set_xlabel(
                "Tingkat Beban Pelayanan",
                color="#34445c"
            )

            ax.set_ylabel(
                "Derajat Keanggotaan",
                color="#34445c"
            )

            ax.set_xticks(range(0, 101, 10))

            ax.grid(
                axis="y",
                linestyle="--",
                linewidth=0.7,
                alpha=0.25
            )

            ax.tick_params(
                axis="both",
                colors="#52627a"
            )

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            ax.spines["left"].set_color("#dce4ee")
            ax.spines["bottom"].set_color("#dce4ee")

            ax.legend(frameon=False)

            fig.tight_layout()

            st.pyplot(
                fig,
                use_container_width=True
            )

            plt.close(fig)

        # =================================================
        # TAMPILAN 2: PROSES PERHITUNGAN
        # =================================================

        elif tampilan == "Proses Perhitungan":

            st.markdown("### 1. Fuzzifikasi")

            st.write(
                "Fuzzifikasi mengubah nilai input menjadi derajat keanggotaan."
            )

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("**Jumlah Pasien**")

                fuzz_pasien = hasil["fuzzifikasi"]["jumlah_pasien"]

                rows_pasien = [
                    [kategori, f"{nilai:.4f}"]
                    for kategori, nilai in fuzz_pasien.items()
                ]

                show_table(
                    ["Kategori", "Derajat Keanggotaan"],
                    rows_pasien
                )

            with col2:

                st.markdown("**Kapasitas Pelayanan**")

                fuzz_kapasitas = hasil["fuzzifikasi"]["kapasitas_pelayanan"]

                rows_kapasitas = [
                    [kategori, f"{nilai:.4f}"]
                    for kategori, nilai in fuzz_kapasitas.items()
                ]

                show_table(
                    ["Kategori", "Derajat Keanggotaan"],
                    rows_kapasitas
                )

            st.markdown("### 2. Evaluasi Aturan")

            st.write(
                "Operator AND menggunakan MIN untuk menentukan nilai aktivasi setiap aturan."
            )

            if hasil["aturan_aktif"]:

                rows_rules = []

                for rule in hasil["aturan_aktif"]:

                    rows_rules.append([
                        rule["id"],
                        rule["hasil"],
                        f"{rule['alpha']:.4f}"
                    ])

                show_table(
                    [
                        "Aturan",
                        "Kesimpulan THEN",
                        "Nilai Aktivasi"
                    ],
                    rows_rules
                )

            else:

                st.warning(
                    "Tidak ditemukan aturan yang aktif."
                )

            st.markdown("### 3. Defuzzifikasi")

            st.write(
                "Metode Centroid digunakan untuk memperoleh nilai akhir dari hasil agregasi."
            )

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Nilai Akhir",
                    f"{hasil['nilai_akhir']:.2f}"
                )

            with col2:

                st.metric(
                    "Kategori Beban",
                    hasil["kategori"]
                )

        # =================================================
        # TAMPILAN 3: ATURAN AKTIF
        # =================================================

        elif tampilan == "Aturan Aktif":

            st.markdown("### Aturan Fuzzy yang Aktif")

            st.caption(
                "Berikut aturan IF-THEN yang memenuhi kondisi berdasarkan input."
            )

            if hasil["aturan_aktif"]:

                st.info(
                    f"Terdapat {len(hasil['aturan_aktif'])} aturan fuzzy yang aktif."
                )

                for rule in hasil["aturan_aktif"]:

                    with st.container(border=True):

                        col1, col2 = st.columns([3, 1])

                        with col1:

                            st.markdown(
                                f"**{rule['id']}**"
                            )

                            st.write(
                                rule["deskripsi"]
                            )

                            st.markdown(
                                f"**Kesimpulan (THEN):** {rule['hasil']}"
                            )

                        with col2:

                            st.metric(
                                "Nilai Aktivasi",
                                f"{rule['alpha']:.4f}"
                            )

            else:

                st.warning(
                    "Tidak ditemukan aturan yang aktif."
                )


# =====================================================
# 8. RIWAYAT PENILAIAN
# =====================================================

elif halaman == "Riwayat Penilaian":

    show_header(
        "SISTEM PAKAR / RIWAYAT",
        "Riwayat Penilaian",
        "Daftar hasil penilaian yang dilakukan selama sesi aplikasi berlangsung."
    )

    if st.session_state.history:

        df = pd.DataFrame(
            st.session_state.history
        )

        col1, col2 = st.columns(2)

        with col1:

            show_metric_card(
                "Total Penilaian",
                len(df)
            )

        with col2:

            show_metric_card(
                "Rata-rata Nilai",
                f"{df['Nilai Beban'].mean():.2f}"
            )

        rows_history = []

        for _, row in df.iterrows():

            rows_history.append([
                int(row["Jumlah Pasien"]),
                int(row["Kapasitas Pelayanan"]),
                f"{row['Nilai Beban']:.2f}",
                row["Kategori"]
            ])

        show_table(
            [
                "Jumlah Pasien",
                "Kapasitas Pelayanan",
                "Nilai Beban",
                "Kategori"
            ],
            rows_history
        )

        csv = df.to_csv(
            index=False
        ).encode("utf-8")

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "Unduh Riwayat CSV",
                data=csv,
                file_name="riwayat_penilaian.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:

            if st.button(
                "Hapus Riwayat",
                use_container_width=True
            ):

                st.session_state.history = []
                st.rerun()

    else:

        st.info(
            "Belum terdapat data riwayat penilaian."
        )


# =====================================================
# 9. INFORMASI SISTEM
# =====================================================

elif halaman == "Informasi Sistem":

    show_header(
        "SISTEM PAKAR / INFORMASI",
        "Informasi Sistem",
        "Penjelasan mengenai tujuan, variabel, dan metode yang digunakan."
    )

    with st.container(border=True):

        st.markdown("### Tentang Aplikasi")

        st.write("""
        Sistem Pakar Penilaian Beban Pelayanan Rawat Jalan merupakan
        prototipe akademik yang digunakan untuk menilai tingkat beban
        pelayanan berdasarkan jumlah pasien dan kapasitas pelayanan
        dalam satu hari.

        Sistem menggunakan metode Fuzzy Mamdani untuk mengolah data
        input menjadi nilai dan kategori beban pelayanan.
        """)

    st.write("")

    st.markdown("### Variabel Sistem")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown("**Variabel Input**")
            st.write("- Jumlah pasien")
            st.write("- Kapasitas pelayanan")

    with col2:

        with st.container(border=True):

            st.markdown("**Variabel Output**")
            st.write("- Ringan")
            st.write("- Sedang")
            st.write("- Tinggi")

    st.write("")

    with st.container(border=True):

        st.markdown("### Tahapan Fuzzy Mamdani")

        st.markdown("""
        1. **Fuzzifikasi:** mengubah input menjadi derajat keanggotaan.
        2. **Evaluasi aturan:** menentukan nilai aktivasi menggunakan MIN.
        3. **Implikasi:** memotong fungsi output menggunakan MIN.
        4. **Agregasi:** menggabungkan hasil aturan menggunakan MAX.
        5. **Defuzzifikasi:** menghitung nilai akhir menggunakan Centroid.
        """)

    st.warning(
        "Aplikasi ini merupakan prototipe akademik untuk edukasi dan "
        "simulasi. Hasilnya bukan pengganti penilaian tenaga profesional "
        "dan belum divalidasi untuk keputusan operasional rumah sakit."
    )


# =====================================================
# 10. FOOTER
# =====================================================

st.markdown(
    """
    <div class="footer">
        Sistem Pakar Penilaian Beban Pelayanan Rawat Jalan
        <br>
        Metode Fuzzy Mamdani
    </div>
    """,
    unsafe_allow_html=True
)