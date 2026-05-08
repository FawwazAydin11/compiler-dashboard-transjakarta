
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# KONFIGURASI HALAMAN
# =========================================================
st.set_page_config(
    page_title="Dashboard Mobilitas TransJakarta",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_PATH = "dfTransjakarta_public.csv"

# =========================================================
# TEMA WARNA
# =========================================================
TJ_COLORS = {
    "blue": "#00A3E0",
    "deep_blue": "#071A3A",
    "red": "#EF3340",
    "cyan": "#63D8FF",
    "teal": "#36F5C5",
    "violet": "#9F7CFF",
    "amber": "#FFCC4D",
    "white": "#F8FBFF",
    "muted": "#9CB2CF",
}

PLOT_COLORS = [
    TJ_COLORS["blue"],
    TJ_COLORS["red"],
    TJ_COLORS["teal"],
    TJ_COLORS["violet"],
    TJ_COLORS["amber"],
    "#5C8DFF",
    "#FF71D1",
]


# =========================================================
# CSS CUSTOM
# =========================================================
def inject_css():
    st.markdown(
        """
        <style>
        :root {
            --tj-blue: #00A3E0;
            --tj-red: #EF3340;
            --cyan: #63D8FF;
            --teal: #36F5C5;
            --violet: #9F7CFF;
            --amber: #FFCC4D;
            --bg-1: #030711;
            --bg-2: #071226;
            --bg-3: #0A1630;
            --text: #F8FBFF;
            --muted: #9CB2CF;
        }

        .stApp {
            background:
                radial-gradient(circle at 8% 8%, rgba(0, 163, 224, 0.22), transparent 25%),
                radial-gradient(circle at 90% 14%, rgba(239, 51, 64, 0.13), transparent 21%),
                radial-gradient(circle at 50% 90%, rgba(159, 124, 255, 0.11), transparent 26%),
                linear-gradient(135deg, var(--bg-1) 0%, var(--bg-2) 48%, var(--bg-3) 100%);
            color: var(--text);
        }

        .block-container {
            max-width: 1460px;
            padding-top: 1rem;
            padding-bottom: 2.2rem;
        }

        [data-testid="stHeader"] {
            background: rgba(0, 0, 0, 0);
        }

        [data-testid="stSidebar"] {
            background:
                radial-gradient(circle at 10% 0%, rgba(0, 163, 224, 0.16), transparent 28%),
                linear-gradient(180deg, rgba(4, 10, 22, 0.99) 0%, rgba(7, 15, 30, 0.99) 100%);
            border-right: 1px solid rgba(126, 180, 255, 0.13);
        }

        [data-testid="stSidebar"] * {
            color: #EEF6FF !important;
        }

        [data-testid="stPlotlyChart"] {
            background: linear-gradient(180deg, rgba(12, 20, 40, 0.84), rgba(7, 13, 26, 0.92));
            border: 1px solid rgba(122, 179, 255, 0.10);
            border-radius: 24px;
            padding: 0.35rem 0.35rem 0.1rem 0.35rem;
            box-shadow: 0 14px 34px rgba(0,0,0,0.24);
            overflow: hidden;
        }

        .hero {
            position: relative;
            overflow: hidden;
            padding: 1.75rem 1.75rem 1.45rem 1.75rem;
            border-radius: 32px;
            background:
                linear-gradient(135deg, rgba(13, 29, 61, 0.97) 0%, rgba(9, 18, 38, 0.95) 52%, rgba(5, 11, 22, 0.97) 100%);
            border: 1px solid rgba(129, 184, 255, 0.19);
            box-shadow: 0 20px 64px rgba(0,0,0,0.38), inset 0 1px 0 rgba(255,255,255,0.04);
            margin-bottom: 1rem;
        }

        .hero:before {
            content: "";
            position: absolute;
            width: 410px;
            height: 410px;
            right: -140px;
            top: -150px;
            background: radial-gradient(circle, rgba(0, 163, 224, 0.23), transparent 68%);
            pointer-events: none;
        }

        .hero:after {
            content: "";
            position: absolute;
            width: 290px;
            height: 290px;
            left: -85px;
            bottom: -90px;
            background: radial-gradient(circle, rgba(239, 51, 64, 0.16), transparent 72%);
            pointer-events: none;
        }

        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 8px 14px;
            border-radius: 999px;
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(140, 191, 255, 0.16);
            color: #DFF2FF;
            font-size: 0.84rem;
            font-weight: 800;
            margin-bottom: 14px;
            letter-spacing: 0.7px;
            text-transform: uppercase;
        }

        .hero-title {
            font-size: 2.55rem;
            font-weight: 900;
            line-height: 1.13;
            color: white;
            margin-bottom: 0.45rem;
            letter-spacing: 0.1px;
        }

        .hero-sub {
            color: #ABC2DF;
            font-size: 1rem;
            line-height: 1.72;
            max-width: 1000px;
            margin-bottom: 1rem;
        }

        .hero-chip-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }

        .hero-chip {
            padding: 8px 14px;
            border-radius: 999px;
            background: rgba(255,255,255,0.045);
            border: 1px solid rgba(133, 184, 255, 0.15);
            color: #EBF5FF;
            font-size: 0.84rem;
        }

        .section-shell {
            padding: 1rem 1rem 0.35rem 1rem;
            border-radius: 24px;
            background: linear-gradient(180deg, rgba(11, 19, 37, 0.86), rgba(8, 14, 28, 0.90));
            border: 1px solid rgba(124, 183, 255, 0.10);
            margin-bottom: 1rem;
            box-shadow: 0 12px 30px rgba(0,0,0,0.20);
        }

        .section-title {
            color: #FFFFFF;
            font-size: 1.24rem;
            font-weight: 820;
            margin-bottom: 0.2rem;
        }

        .section-sub {
            color: #9DB2CF;
            font-size: 0.94rem;
            line-height: 1.6;
            margin-bottom: 0.9rem;
        }

        .metric-card {
            position: relative;
            overflow: hidden;
            min-height: 128px;
            padding: 1rem 1rem 1rem 1rem;
            border-radius: 24px;
            background: linear-gradient(180deg, rgba(16, 28, 55, 0.94), rgba(9, 18, 35, 0.96));
            border: 1px solid rgba(128, 184, 255, 0.14);
            box-shadow: 0 14px 36px rgba(0,0,0,0.25);
            margin-bottom: 0.85rem;
            backdrop-filter: blur(12px);
        }

        .metric-card:before {
            content: "";
            position: absolute;
            width: 96px;
            height: 96px;
            top: -28px;
            right: -24px;
            background: radial-gradient(circle, rgba(0, 163, 224, 0.24), transparent 70%);
        }

        .metric-card.red:before {
            background: radial-gradient(circle, rgba(239, 51, 64, 0.21), transparent 70%);
        }

        .metric-icon {
            font-size: 1.15rem;
            margin-bottom: 0.2rem;
        }

        .metric-label {
            color: #9BB2CF;
            font-size: 0.86rem;
            margin-bottom: 0.45rem;
        }

        .metric-value {
            color: #FFFFFF;
            font-size: 1.72rem;
            font-weight: 900;
            line-height: 1.1;
            margin-bottom: 0.3rem;
        }

        .metric-note {
            color: #7ADFFF;
            font-size: 0.8rem;
            line-height: 1.45;
        }

        .spotlight, .insight-card, .mini-panel, .sidebar-box {
            backdrop-filter: blur(12px);
        }

        .spotlight {
            padding: 1rem 1rem 0.9rem 1rem;
            min-height: 142px;
            border-radius: 24px;
            background: linear-gradient(180deg, rgba(15, 27, 50, 0.93), rgba(8, 16, 29, 0.96));
            border: 1px solid rgba(130, 186, 255, 0.13);
            margin-bottom: 0.85rem;
        }

        .spotlight-kicker {
            color: #78DDFF;
            font-size: 0.76rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 900;
            margin-bottom: 0.45rem;
        }

        .spotlight-title {
            color: #FFFFFF;
            font-size: 1.02rem;
            font-weight: 800;
            margin-bottom: 0.35rem;
            line-height: 1.4;
        }

        .spotlight-body {
            color: #9FB3CF;
            font-size: 0.9rem;
            line-height: 1.62;
        }

        .insight-card {
            padding: 0.95rem 1rem;
            border-radius: 18px;
            background: linear-gradient(180deg, rgba(14, 26, 46, 0.97), rgba(8, 14, 27, 0.97));
            border: 1px solid rgba(117, 174, 255, 0.14);
            border-left: 4px solid var(--tj-blue);
            color: #EBF4FF;
            line-height: 1.65;
            margin-bottom: 0.7rem;
        }

        .mini-panel {
            padding: 0.9rem 1rem;
            border-radius: 18px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.06);
            color: #DCEAFF;
            line-height: 1.65;
        }

        .sidebar-box {
            padding: 0.95rem 1rem 0.65rem 1rem;
            border-radius: 18px;
            background: linear-gradient(180deg, rgba(17, 31, 56, 0.90), rgba(9, 17, 31, 0.94));
            border: 1px solid rgba(126, 184, 255, 0.13);
            margin-bottom: 0.9rem;
        }

        .sidebar-title {
            font-size: 0.9rem;
            color: #FFFFFF;
            font-weight: 900;
            margin-bottom: 0.35rem;
        }

        .sidebar-note {
            font-size: 0.84rem;
            color: #A9BED8;
            line-height: 1.58;
        }

        div[data-baseweb="tab-list"] {
            gap: 8px;
            background: rgba(255,255,255,0.03);
            padding: 6px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.05);
            margin-bottom: 0.6rem;
        }

        button[data-baseweb="tab"] {
            border-radius: 14px !important;
            background: rgba(255,255,255,0.025) !important;
            color: #D6E7FF !important;
            padding: 10px 14px !important;
            font-weight: 700 !important;
        }

        button[data-baseweb="tab"][aria-selected="true"] {
            background: linear-gradient(135deg, rgba(0, 163, 224, 0.26), rgba(239, 51, 64, 0.16)) !important;
            border: 1px solid rgba(140, 189, 255, 0.30) !important;
            color: white !important;
        }

        .stAlert {
            border-radius: 18px !important;
            background: rgba(12, 20, 40, 0.88) !important;
            border: 1px solid rgba(122, 179, 255, 0.12) !important;
            color: #EDF6FF !important;
        }

        .stDataFrame {
            border-radius: 22px;
            overflow: hidden;
            border: 1px solid rgba(124, 183, 255, 0.08);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_css()

# =========================================================
# DATA PREPARATION
# =========================================================
@st.cache_data
def load_data(path: str):
    df = pd.read_csv(path)

    df["tapInTime"] = pd.to_datetime(df["tapInTime"], errors="coerce")
    df["tapOutTime"] = pd.to_datetime(df["tapOutTime"], errors="coerce")

    numeric_cols = [
        "payCardBirthDate",
        "direction",
        "tapInStopsLat",
        "tapInStopsLon",
        "tapOutStopsLat",
        "tapOutStopsLon",
        "stopStartSeq",
        "stopEndSeq",
        "payAmount",
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df["tanggal"] = df["tapInTime"].dt.date
    df["tanggal_dt"] = pd.to_datetime(df["tanggal"], errors="coerce")
    df["jam_tap_in"] = df["tapInTime"].dt.hour
    df["nama_hari_en"] = df["tapInTime"].dt.day_name()

    hari_map = {
        "Monday": "Senin",
        "Tuesday": "Selasa",
        "Wednesday": "Rabu",
        "Thursday": "Kamis",
        "Friday": "Jumat",
        "Saturday": "Sabtu",
        "Sunday": "Minggu",
    }
    df["hari"] = df["nama_hari_en"].map(hari_map)
    df["jenis_hari"] = np.where(df["nama_hari_en"].isin(["Saturday", "Sunday"]), "Weekend", "Weekday")

    df["durasi_menit"] = (df["tapOutTime"] - df["tapInTime"]).dt.total_seconds() / 60
    df.loc[(df["durasi_menit"] < 0) | (df["durasi_menit"] > 240), "durasi_menit"] = np.nan

    df["usia"] = 2023 - df["payCardBirthDate"]
    df.loc[(df["usia"] < 5) | (df["usia"] > 90), "usia"] = np.nan
    bins = [0, 19, 29, 39, 49, 59, 150]
    labels = ["<20", "20-29", "30-39", "40-49", "50-59", "60+"]
    df["kelompok_usia"] = pd.cut(df["usia"], bins=bins, labels=labels)

    gender_map = {"M": "Laki-laki", "F": "Perempuan"}
    df["gender"] = df["payCardSex"].map(gender_map).fillna(df["payCardSex"])

    df["rute_asal_tujuan"] = np.where(
        df["tapInStopsName"].notna() & df["tapOutStopsName"].notna(),
        df["tapInStopsName"].astype(str) + " → " + df["tapOutStopsName"].astype(str),
        np.nan,
    )
    return df


# =========================================================
# HELPERS
# =========================================================
def format_int(x):
    return f"{int(x):,}".replace(",", ".") if pd.notna(x) else "-"


def format_rp(x):
    return f"Rp{int(x):,}".replace(",", ".") if pd.notna(x) else "-"


def safe_mode(series):
    s = series.dropna()
    if s.empty:
        return "-"
    m = s.mode()
    return m.iloc[0] if len(m) else "-"


def hour_label(value):
    if pd.isna(value) or value == "-":
        return "-"
    return f"{int(value):02d}.00"


def metric_card(icon, title, value, note="", accent="blue"):
    red_class = " red" if accent == "red" else ""
    st.markdown(
        f"""
        <div class="metric-card{red_class}">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{title}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def spotlight_card(kicker, title, body):
    st.markdown(
        f"""
        <div class="spotlight">
            <div class="spotlight-kicker">{kicker}</div>
            <div class="spotlight-title">{title}</div>
            <div class="spotlight-body">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_header(title, subtitle):
    st.markdown(
        f"""
        <div class="section-shell">
            <div class="section-title">{title}</div>
            <div class="section-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def insight_card(text):
    st.markdown(f'<div class="insight-card">{text}</div>', unsafe_allow_html=True)


def style_plot(fig, height=430, horizontal_legend=False):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.02)",
        margin=dict(l=10, r=10, t=55, b=10),
        font=dict(color="#EDF5FF"),
        title_font=dict(size=18, color="#FFFFFF"),
        height=height,
        colorway=PLOT_COLORS,
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False)
    if horizontal_legend:
        fig.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    return fig


# =========================================================
# LOAD DATA
# =========================================================
try:
    df = load_data(DATA_PATH)
except FileNotFoundError:
    st.error("File dfTransjakarta.csv tidak ditemukan. Pastikan file CSV berada di folder yang sama dengan app.py.")
    st.stop()

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.markdown(
    '<div class="sidebar-box"><div class="sidebar-title">Filter Data</div><div class="sidebar-note">Gunakan filter berikut untuk menyesuaikan tampilan dashboard berdasarkan periode, koridor, profil pengguna, dan metode pembayaran.</div></div>',
    unsafe_allow_html=True,
)

min_date = df["tanggal"].min()
max_date = df["tanggal"].max()
selected_date = st.sidebar.date_input(
    "Rentang tanggal",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)
selected_gender = st.sidebar.selectbox("Gender", ["Semua"] + sorted(df["gender"].dropna().unique().tolist()))
selected_corridor = st.sidebar.selectbox("Koridor", ["Semua"] + sorted(df["corridorName"].dropna().unique().tolist()))
selected_bank = st.sidebar.selectbox("Bank/Kartu Pembayaran", ["Semua"] + sorted(df["payCardBank"].dropna().unique().tolist()))

top_n = st.sidebar.slider("Jumlah item teratas yang ditampilkan", 5, 20, 10)
map_top = st.sidebar.slider("Jumlah halte pada peta", 20, 200, 100, 10)

# =========================================================
# FILTERING
# =========================================================
filtered = df.copy()
if isinstance(selected_date, tuple) and len(selected_date) == 2:
    start_date, end_date = selected_date
    filtered = filtered[(filtered["tanggal"] >= start_date) & (filtered["tanggal"] <= end_date)]
elif selected_date:
    filtered = filtered[filtered["tanggal"] == selected_date]

if selected_gender != "Semua":
    filtered = filtered[filtered["gender"] == selected_gender]
if selected_corridor != "Semua":
    filtered = filtered[filtered["corridorName"] == selected_corridor]
if selected_bank != "Semua":
    filtered = filtered[filtered["payCardBank"] == selected_bank]

if filtered.empty:
    st.warning("Tidak ada data yang sesuai dengan filter saat ini. Ubah pilihan filter untuk menampilkan data kembali.")
    st.stop()

# =========================================================
# KPI VALUES
# =========================================================
total_transaksi = len(filtered)
jumlah_koridor = filtered["corridorName"].nunique()
jumlah_halte_in = filtered["tapInStopsName"].nunique()
jumlah_halte_out = filtered["tapOutStopsName"].nunique()
rata_durasi = filtered["durasi_menit"].mean()
median_durasi = filtered["durasi_menit"].median()
tarif_umum = safe_mode(filtered["payAmount"])
bank_teratas = safe_mode(filtered["payCardBank"])
peak_hour = safe_mode(filtered["jam_tap_in"])
peak_day = safe_mode(filtered["hari"])
top_corridor = safe_mode(filtered["corridorName"])
top_route = safe_mode(filtered["rute_asal_tujuan"])
top_origin = safe_mode(filtered["tapInStopsName"])
top_destination = safe_mode(filtered["tapOutStopsName"])
top_age_group = safe_mode(filtered["kelompok_usia"].astype(str).replace("nan", np.nan))
top_gender = safe_mode(filtered["gender"])

st.sidebar.markdown("---")
st.sidebar.markdown(
    f'<div class="sidebar-box"><div class="sidebar-title">Filter Aktif</div><div class="sidebar-note">Gender: <b>{selected_gender}</b><br>Koridor: <b>{selected_corridor}</b><br>Bank/Kartu: <b>{selected_bank}</b><br>Periode: <b>{filtered["tanggal"].min()}</b> s.d. <b>{filtered["tanggal"].max()}</b></div></div>',
    unsafe_allow_html=True,
)

# =========================================================
# HERO
# =========================================================
st.markdown(
    f"""
    <div class="hero">
        <div class="eyebrow">Analisis Mobilitas Perkotaan</div>
        <div class="hero-title">Dashboard Mobilitas TransJakarta</div>
        <div class="hero-sub">
            Dashboard ini menyajikan visualisasi interaktif untuk memahami pola penggunaan TransJakarta berdasarkan waktu perjalanan, koridor, rute asal-tujuan, persebaran halte, karakteristik pengguna, dan metode pembayaran.
        </div>
        <div class="hero-chip-wrap">
            <div class="hero-chip">📊 Total transaksi: {format_int(total_transaksi)}</div>
            <div class="hero-chip">🧭 Koridor aktif: {format_int(jumlah_koridor)}</div>
            <div class="hero-chip">🔥 Jam tersibuk: {hour_label(peak_hour)}</div>
            <div class="hero-chip">📍 Hari terpadat: {peak_day}</div>
            <div class="hero-chip">💳 Pembayaran dominan: {bank_teratas}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.info("Data ditampilkan dalam bentuk agregat. Kolom yang berpotensi sensitif, seperti payCardID dan payCardName, tidak digunakan dalam visualisasi.")

# =========================================================
# KPI CARDS
# =========================================================
row1 = st.columns(4)
with row1[0]:
    metric_card("📦", "Total Transaksi", format_int(total_transaksi), "Jumlah transaksi setelah filter diterapkan")
with row1[1]:
    metric_card("🛣️", "Koridor Terlibat", format_int(jumlah_koridor), "Jumlah koridor unik dalam data", accent="red")
with row1[2]:
    metric_card("🚏", "Halte Keberangkatan", format_int(jumlah_halte_in), "Jumlah halte tap-in unik")
with row1[3]:
    metric_card("🏁", "Halte Tujuan", format_int(jumlah_halte_out), "Jumlah halte tap-out unik", accent="red")

row2 = st.columns(4)
with row2[0]:
    metric_card("⏱️", "Rata-rata Durasi", "-" if pd.isna(rata_durasi) else f"{rata_durasi:.1f} menit", "Rata-rata waktu perjalanan")
with row2[1]:
    metric_card("📈", "Median Durasi", "-" if pd.isna(median_durasi) else f"{median_durasi:.1f} menit", "Nilai tengah durasi perjalanan")
with row2[2]:
    metric_card("💵", "Tarif yang Sering Muncul", format_rp(tarif_umum) if tarif_umum != "-" else "-", "Nominal transaksi paling umum", accent="red")
with row2[3]:
    metric_card("🏦", "Bank/Kartu Dominan", str(bank_teratas), "Metode pembayaran yang paling sering muncul")

# =========================================================
# SPOTLIGHTS
# =========================================================
spot1, spot2, spot3 = st.columns(3)
with spot1:
    spotlight_card("Ringkasan Waktu", f"Kepadatan tertinggi terjadi sekitar {hour_label(peak_hour)} pada {peak_day}", "Informasi ini membantu melihat kapan aktivitas tap-in paling sering terjadi pada data yang sedang ditampilkan.")
with spot2:
    spotlight_card("Koridor Utama", f"Koridor paling dominan: {top_corridor}", "Koridor ini memiliki frekuensi transaksi tertinggi pada filter saat ini dan dapat menjadi fokus awal untuk membaca pola perjalanan.")
with spot3:
    spotlight_card("Pembayaran", f"Metode pembayaran dominan: {bank_teratas}", "Ringkasan ini menunjukkan bank atau kartu yang paling sering digunakan dalam transaksi yang sedang dianalisis.")

# =========================================================
# TABS
# =========================================================
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "📊 Gambaran Umum",
    "⏰ Pola Waktu",
    "🛣️ Koridor & Durasi",
    "🔁 Rute Perjalanan",
    "🗺️ Peta Halte",
    "👥 Profil Pengguna",
    "💳 Pembayaran & Temuan",
])

# =========================================================
# TAB 1: OVERVIEW
# =========================================================
with tab1:
    section_header(
        "Gambaran Umum Transaksi",
        "Bagian ini menampilkan perubahan jumlah transaksi dari waktu ke waktu serta perbandingan transaksi pada hari kerja dan akhir pekan."
    )

    c1, c2 = st.columns([1.5, 1])
    with c1:
        daily_transaction = (
            filtered.dropna(subset=["tanggal_dt"])
            .groupby("tanggal_dt")
            .size()
            .reset_index(name="jumlah_transaksi")
            .sort_values("tanggal_dt")
        )
        fig_daily = px.line(
            daily_transaction,
            x="tanggal_dt",
            y="jumlah_transaksi",
            markers=True,
            title="Tren Jumlah Transaksi Harian",
            labels={"tanggal_dt": "Tanggal", "jumlah_transaksi": "Jumlah Transaksi"},
            color_discrete_sequence=[TJ_COLORS["blue"]],
        )
        fig_daily.update_traces(line=dict(width=3), marker=dict(size=7))
        st.plotly_chart(style_plot(fig_daily, 450), use_container_width=True)

    with c2:
        by_day_type = filtered.groupby("jenis_hari").size().reset_index(name="jumlah_transaksi")
        fig_daytype = px.pie(
            by_day_type,
            names="jenis_hari",
            values="jumlah_transaksi",
            title="Perbandingan Hari Kerja dan Akhir Pekan",
            hole=0.60,
            color_discrete_sequence=[TJ_COLORS["blue"], TJ_COLORS["red"]],
        )
        st.plotly_chart(style_plot(fig_daytype, 450), use_container_width=True)

    insight_card(f"Pada filter saat ini, terdapat <b>{format_int(total_transaksi)} transaksi</b>. Tren harian membantu melihat perubahan volume transaksi, sedangkan perbandingan hari kerja dan akhir pekan menunjukkan konteks aktivitas pengguna.")

    st.markdown("#### Contoh Data yang Ditampilkan")
    preview_cols = ["transID", "tapInTime", "tapOutTime", "corridorName", "tapInStopsName", "tapOutStopsName", "gender", "usia", "payCardBank", "payAmount", "durasi_menit"]
    preview_cols = [c for c in preview_cols if c in filtered.columns]
    st.dataframe(filtered[preview_cols].head(100), use_container_width=True, height=380)

# =========================================================
# TAB 2: TIME PATTERN
# =========================================================
with tab2:
    section_header(
        "Pola Waktu Penggunaan",
        "Visualisasi ini menunjukkan kapan transaksi paling sering terjadi berdasarkan kombinasi hari dan jam tap-in."
    )

    urutan_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    heatmap_data = filtered.dropna(subset=["hari", "jam_tap_in"]).groupby(["hari", "jam_tap_in"]).size().reset_index(name="jumlah_transaksi")
    heatmap_pivot = heatmap_data.pivot(index="hari", columns="jam_tap_in", values="jumlah_transaksi").fillna(0)
    heatmap_pivot = heatmap_pivot.reindex(urutan_hari).reindex(columns=list(range(24)), fill_value=0)

    fig_heat = px.imshow(
        heatmap_pivot,
        aspect="auto",
        title="Kepadatan Transaksi Berdasarkan Hari dan Jam",
        labels=dict(x="Jam Tap-In", y="Hari", color="Jumlah Transaksi"),
        color_continuous_scale=["#071226", "#00A3E0", "#36F5C5", "#FFCC4D", "#EF3340"],
    )
    st.plotly_chart(style_plot(fig_heat, 530), use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        hourly = filtered.dropna(subset=["jam_tap_in"]).groupby("jam_tap_in").size().reset_index(name="jumlah_transaksi")
        fig_hour = px.bar(
            hourly,
            x="jam_tap_in",
            y="jumlah_transaksi",
            title="Jumlah Transaksi per Jam",
            labels={"jam_tap_in": "Jam Tap-In", "jumlah_transaksi": "Jumlah Transaksi"},
            color_discrete_sequence=[TJ_COLORS["blue"]],
        )
        st.plotly_chart(style_plot(fig_hour, 420), use_container_width=True)

    with c2:
        weekday_hour = filtered.dropna(subset=["jam_tap_in", "jenis_hari"]).groupby(["jenis_hari", "jam_tap_in"]).size().reset_index(name="jumlah_transaksi")
        fig_week = px.line(
            weekday_hour,
            x="jam_tap_in",
            y="jumlah_transaksi",
            color="jenis_hari",
            markers=True,
            title="Pola Jam Tap-In: Hari Kerja vs Akhir Pekan",
            labels={"jam_tap_in": "Jam Tap-In", "jumlah_transaksi": "Jumlah Transaksi", "jenis_hari": "Jenis Hari"},
            color_discrete_sequence=[TJ_COLORS["blue"], TJ_COLORS["red"]],
        )
        st.plotly_chart(style_plot(fig_week, 420, horizontal_legend=True), use_container_width=True)

    insight_card(f"Pada data yang sedang ditampilkan, aktivitas tap-in paling sering muncul sekitar <b>{hour_label(peak_hour)}</b>. Pola ini dapat membantu melihat waktu dengan intensitas penggunaan yang relatif lebih tinggi.")

# =========================================================
# TAB 3: CORRIDOR & DURATION
# =========================================================
with tab3:
    section_header(
        "Koridor dan Durasi Perjalanan",
        "Bagian ini membandingkan koridor berdasarkan jumlah transaksi dan durasi perjalanan untuk melihat rute yang ramai maupun rute dengan waktu tempuh lebih panjang."
    )

    top_corr_df = filtered["corridorName"].dropna().value_counts().head(top_n).reset_index()
    top_corr_df.columns = ["Koridor", "Jumlah Transaksi"]

    corr_analysis = (
        filtered.dropna(subset=["corridorName", "durasi_menit"])
        .groupby("corridorName")
        .agg(jumlah_transaksi=("transID", "count"), rata_durasi=("durasi_menit", "mean"), median_durasi=("durasi_menit", "median"))
        .reset_index()
    )
    if not corr_analysis.empty:
        threshold = max(10, int(corr_analysis["jumlah_transaksi"].quantile(0.25)))
        corr_bubble = corr_analysis[corr_analysis["jumlah_transaksi"] >= threshold]
    else:
        corr_bubble = corr_analysis

    c1, c2 = st.columns([1.15, 1])
    with c1:
        fig_corr = px.bar(
            top_corr_df,
            x="Jumlah Transaksi",
            y="Koridor",
            orientation="h",
            title=f"{top_n} Koridor dengan Transaksi Terbanyak",
            color_discrete_sequence=[TJ_COLORS["blue"]],
        )
        fig_corr.update_layout(yaxis=dict(autorange="reversed"))
        st.plotly_chart(style_plot(fig_corr, 460), use_container_width=True)

    with c2:
        fig_bubble = px.scatter(
            corr_bubble,
            x="jumlah_transaksi",
            y="rata_durasi",
            size="jumlah_transaksi",
            hover_name="corridorName",
            title="Jumlah Transaksi dan Rata-rata Durasi per Koridor",
            labels={"jumlah_transaksi": "Jumlah Transaksi", "rata_durasi": "Rata-rata Durasi (menit)"},
            color="rata_durasi",
            color_continuous_scale=["#00A3E0", "#36F5C5", "#FFCC4D", "#EF3340"],
        )
        st.plotly_chart(style_plot(fig_bubble, 460), use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        longest_df = corr_analysis.sort_values("rata_durasi", ascending=False).head(top_n)
        fig_long = px.bar(
            longest_df,
            x="rata_durasi",
            y="corridorName",
            orientation="h",
            title=f"{top_n} Koridor dengan Rata-rata Durasi Terlama",
            labels={"rata_durasi": "Rata-rata Durasi (menit)", "corridorName": "Koridor"},
            color_discrete_sequence=[TJ_COLORS["red"]],
        )
        fig_long.update_layout(yaxis=dict(autorange="reversed"))
        st.plotly_chart(style_plot(fig_long, 430), use_container_width=True)
    with c4:
        fig_hist = px.histogram(
            filtered.dropna(subset=["durasi_menit"]),
            x="durasi_menit",
            nbins=45,
            title="Distribusi Durasi Perjalanan",
            labels={"durasi_menit": "Durasi Perjalanan (menit)", "count": "Jumlah Transaksi"},
            color_discrete_sequence=[TJ_COLORS["teal"]],
        )
        st.plotly_chart(style_plot(fig_hist, 430), use_container_width=True)

    insight_card(f"Koridor dengan transaksi paling banyak pada filter saat ini adalah <b>{top_corridor}</b>. Perbandingan jumlah transaksi dan durasi dapat digunakan untuk melihat apakah sebuah koridor ramai sekaligus memiliki waktu perjalanan yang relatif panjang.")

# =========================================================
# TAB 4: ROUTE
# =========================================================
with tab4:
    section_header(
        "Pola Rute Asal-Tujuan",
        "Pasangan halte tap-in dan tap-out digunakan untuk melihat arus perjalanan yang paling sering muncul dalam data."
    )

    route_df = filtered.dropna(subset=["tapInStopsName", "tapOutStopsName"]).copy()
    route_df = route_df[route_df["tapInStopsName"] != route_df["tapOutStopsName"]]
    route_df["rute_asal_tujuan"] = route_df["tapInStopsName"] + " → " + route_df["tapOutStopsName"]

    top_routes = route_df["rute_asal_tujuan"].value_counts().head(top_n).reset_index()
    top_routes.columns = ["Rute", "Jumlah Transaksi"]

    fig_route = px.bar(
        top_routes,
        x="Jumlah Transaksi",
        y="Rute",
        orientation="h",
        title=f"{top_n} Rute Asal-Tujuan yang Paling Sering Muncul",
        color_discrete_sequence=[TJ_COLORS["blue"]],
    )
    fig_route.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(style_plot(fig_route, 520), use_container_width=True)

    sankey_df = route_df.groupby(["tapInStopsName", "tapOutStopsName"]).size().reset_index(name="jumlah_transaksi").sort_values("jumlah_transaksi", ascending=False).head(min(top_n, 15))
    st.markdown("#### Diagram Alur Rute")
    if not sankey_df.empty:
        sankey_labels = pd.concat([sankey_df["tapInStopsName"], sankey_df["tapOutStopsName"]]).unique().tolist()
        label_to_id = {label: i for i, label in enumerate(sankey_labels)}
        fig_sankey = go.Figure(data=[go.Sankey(
            node=dict(
                pad=16,
                thickness=18,
                line=dict(color="rgba(255,255,255,0.20)", width=0.5),
                label=sankey_labels,
                color="rgba(0, 163, 224, 0.76)",
            ),
            link=dict(
                source=sankey_df["tapInStopsName"].map(label_to_id),
                target=sankey_df["tapOutStopsName"].map(label_to_id),
                value=sankey_df["jumlah_transaksi"],
                color="rgba(239, 51, 64, 0.32)",
            )
        )])
        st.plotly_chart(style_plot(fig_sankey, 560), use_container_width=True)
    else:
        st.warning("Data rute tidak tersedia untuk filter saat ini.")

    insight_card(f"Rute yang paling sering muncul pada data saat ini adalah <b>{top_route}</b>. Informasi ini menunjukkan pasangan halte yang memiliki frekuensi perjalanan relatif tinggi.")

# =========================================================
# TAB 5: MAP
# =========================================================
with tab5:
    section_header(
        "Peta Persebaran Halte",
        "Peta menampilkan titik halte berdasarkan jumlah transaksi, sehingga area dengan aktivitas tinggi dapat terlihat lebih mudah."
    )

    tapin_map = (
        filtered.dropna(subset=["tapInStopsName", "tapInStopsLat", "tapInStopsLon"])
        .groupby(["tapInStopsName", "tapInStopsLat", "tapInStopsLon"])
        .size().reset_index(name="jumlah_transaksi")
        .sort_values("jumlah_transaksi", ascending=False)
        .head(map_top)
        .rename(columns={"tapInStopsName": "Halte", "tapInStopsLat": "lat", "tapInStopsLon": "lon"})
    )
    tapin_map["Tipe"] = "Tap-In"

    tapout_map = (
        filtered.dropna(subset=["tapOutStopsName", "tapOutStopsLat", "tapOutStopsLon"])
        .groupby(["tapOutStopsName", "tapOutStopsLat", "tapOutStopsLon"])
        .size().reset_index(name="jumlah_transaksi")
        .sort_values("jumlah_transaksi", ascending=False)
        .head(map_top)
        .rename(columns={"tapOutStopsName": "Halte", "tapOutStopsLat": "lat", "tapOutStopsLon": "lon"})
    )
    tapout_map["Tipe"] = "Tap-Out"

    map_df = pd.concat([tapin_map, tapout_map], ignore_index=True)
    if not map_df.empty:
        center_lat = map_df["lat"].mean()
        center_lon = map_df["lon"].mean()
        fig_map = px.scatter_mapbox(
            map_df,
            lat="lat",
            lon="lon",
            size="jumlah_transaksi",
            color="Tipe",
            hover_name="Halte",
            hover_data={"jumlah_transaksi": True, "lat": False, "lon": False},
            title="Peta Halte Berdasarkan Jumlah Transaksi",
            zoom=10,
            height=650,
            color_discrete_sequence=[TJ_COLORS["blue"], TJ_COLORS["red"]],
        )
        fig_map.update_layout(
            mapbox_style="carto-darkmatter",
            mapbox_center={"lat": center_lat, "lon": center_lon},
            margin=dict(l=0, r=0, t=55, b=0),
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#FFFFFF"),
        )
        st.plotly_chart(fig_map, use_container_width=True)

        c1, c2 = st.columns(2)
        with c1:
            top_in = tapin_map.head(top_n).rename(columns={"jumlah_transaksi": "Jumlah Transaksi"})
            fig_in = px.bar(top_in, x="Jumlah Transaksi", y="Halte", orientation="h", title=f"{top_n} Halte Keberangkatan Terpadat", color_discrete_sequence=[TJ_COLORS["blue"]])
            fig_in.update_layout(yaxis=dict(autorange="reversed"))
            st.plotly_chart(style_plot(fig_in, 430), use_container_width=True)
        with c2:
            top_out = tapout_map.head(top_n).rename(columns={"jumlah_transaksi": "Jumlah Transaksi"})
            fig_out = px.bar(top_out, x="Jumlah Transaksi", y="Halte", orientation="h", title=f"{top_n} Halte Tujuan Terpadat", color_discrete_sequence=[TJ_COLORS["red"]])
            fig_out.update_layout(yaxis=dict(autorange="reversed"))
            st.plotly_chart(style_plot(fig_out, 430), use_container_width=True)
    else:
        st.warning("Koordinat halte tidak tersedia untuk filter saat ini.")

# =========================================================
# TAB 6: USER PROFILE
# =========================================================
with tab6:
    section_header(
        "Profil Pengguna",
        "Bagian ini menampilkan komposisi transaksi berdasarkan gender dan kelompok usia pengguna."
    )

    c1, c2 = st.columns(2)
    with c1:
        gender_df = filtered["gender"].dropna().value_counts().reset_index()
        gender_df.columns = ["Gender", "Jumlah Transaksi"]
        fig_gender = px.pie(gender_df, names="Gender", values="Jumlah Transaksi", title="Komposisi Transaksi Berdasarkan Gender", hole=0.60, color_discrete_sequence=[TJ_COLORS["blue"], TJ_COLORS["red"]])
        st.plotly_chart(style_plot(fig_gender, 430), use_container_width=True)
    with c2:
        age_df = filtered["kelompok_usia"].dropna().value_counts().reset_index()
        age_df.columns = ["Kelompok Usia", "Jumlah Transaksi"]
        order_age = ["<20", "20-29", "30-39", "40-49", "50-59", "60+"]
        age_df["Kelompok Usia"] = pd.Categorical(age_df["Kelompok Usia"], categories=order_age, ordered=True)
        age_df = age_df.sort_values("Kelompok Usia")
        fig_age = px.bar(age_df, x="Kelompok Usia", y="Jumlah Transaksi", title="Distribusi Transaksi Berdasarkan Kelompok Usia", color_discrete_sequence=[TJ_COLORS["blue"]])
        st.plotly_chart(style_plot(fig_age, 430), use_container_width=True)

    age_gender = filtered.dropna(subset=["kelompok_usia", "gender"]).groupby(["kelompok_usia", "gender"], observed=False).size().reset_index(name="jumlah_transaksi")
    fig_age_gender = px.bar(age_gender, x="kelompok_usia", y="jumlah_transaksi", color="gender", barmode="stack", title="Kelompok Usia dan Gender", color_discrete_sequence=[TJ_COLORS["blue"], TJ_COLORS["red"]])
    st.plotly_chart(style_plot(fig_age_gender, 470, horizontal_legend=True), use_container_width=True)

    insight_card("Profil pengguna membantu melihat kecenderungan kelompok usia dan gender pada data transaksi. Namun, data ini tidak memuat informasi profesi, tujuan perjalanan, atau alasan penggunaan layanan.")

# =========================================================
# TAB 7: PAYMENT & INSIGHT
# =========================================================
with tab7:
    section_header(
        "Pembayaran dan Temuan Utama",
        "Bagian ini merangkum metode pembayaran yang paling sering digunakan serta beberapa temuan utama dari data yang sedang ditampilkan."
    )

    c1, c2 = st.columns(2)
    with c1:
        bank_df = filtered["payCardBank"].dropna().value_counts().head(top_n).reset_index()
        bank_df.columns = ["Bank/Kartu", "Jumlah Transaksi"]
        fig_bank = px.bar(bank_df, x="Bank/Kartu", y="Jumlah Transaksi", title=f"{top_n} Bank/Kartu dengan Transaksi Terbanyak", color_discrete_sequence=[TJ_COLORS["blue"]])
        st.plotly_chart(style_plot(fig_bank, 430), use_container_width=True)
    with c2:
        nominal_df = filtered["payAmount"].dropna().value_counts().reset_index().sort_values("payAmount")
        nominal_df.columns = ["Nominal Pembayaran", "Jumlah Transaksi"]
        nominal_df["Nominal Pembayaran"] = nominal_df["Nominal Pembayaran"].astype(int).astype(str)
        fig_nom = px.bar(nominal_df, x="Nominal Pembayaran", y="Jumlah Transaksi", title="Distribusi Nominal Pembayaran", color_discrete_sequence=[TJ_COLORS["red"]])
        st.plotly_chart(style_plot(fig_nom, 430), use_container_width=True)

    payment_gender = filtered.dropna(subset=["payCardBank", "gender"]).groupby(["payCardBank", "gender"]).size().reset_index(name="jumlah_transaksi")
    payment_gender = payment_gender[payment_gender["payCardBank"].isin(bank_df["Bank/Kartu"].tolist())]
    fig_pg = px.bar(payment_gender, x="payCardBank", y="jumlah_transaksi", color="gender", barmode="group", title="Penggunaan Bank/Kartu Berdasarkan Gender", color_discrete_sequence=[TJ_COLORS["blue"], TJ_COLORS["red"]])
    st.plotly_chart(style_plot(fig_pg, 470, horizontal_legend=True), use_container_width=True)

    st.markdown("### Ringkasan Temuan")
    insight_card(f"Jumlah transaksi yang sedang dianalisis adalah <b>{format_int(total_transaksi)} transaksi</b> setelah filter diterapkan.")
    insight_card(f"Kepadatan transaksi tertinggi muncul pada <b>{peak_day}</b> dan sekitar pukul <b>{hour_label(peak_hour)}</b>.")
    insight_card(f"Koridor dengan transaksi terbanyak adalah <b>{top_corridor}</b>, sedangkan rute asal-tujuan yang paling sering muncul adalah <b>{top_route}</b>.")
    insight_card(f"Halte keberangkatan yang paling sering muncul adalah <b>{top_origin}</b>, sedangkan halte tujuan yang paling sering muncul adalah <b>{top_destination}</b>.")
    if pd.notna(rata_durasi) and pd.notna(median_durasi):
        insight_card(f"Rata-rata durasi perjalanan adalah sekitar <b>{rata_durasi:.1f} menit</b>, dengan median sekitar <b>{median_durasi:.1f} menit</b>.")
    insight_card(f"Kelompok usia yang paling sering muncul adalah <b>{top_age_group}</b>, dengan transaksi lebih banyak muncul pada gender <b>{top_gender}</b>.")
    insight_card(f"Bank/kartu pembayaran yang paling sering digunakan adalah <b>{bank_teratas}</b>, dan nominal pembayaran yang paling sering muncul adalah <b>{format_rp(tarif_umum) if tarif_umum != '-' else '-'}</b>.")

    st.markdown(
        '<div class="mini-panel"><b>Catatan interpretasi:</b> visualisasi pada dashboard ini menunjukkan pola berdasarkan data transaksi yang tersedia. Beberapa kesimpulan, seperti penyebab durasi perjalanan atau alasan pemilihan rute, memerlukan data tambahan agar dapat dijelaskan secara lebih mendalam.</div>',
        unsafe_allow_html=True,
    )
