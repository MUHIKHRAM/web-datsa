# CELL 14: BUAT FILE APP.PY (REDESIGN MODERN & CLEAN - BAHASA INDONESIA)
import streamlit as st
import pandas as pd
import pickle
from datetime import datetime

# Konfigurasi halaman
st.set_page_config(
    page_title="APC - Klasifikasi Obat vs Alkes",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========== LOAD MODEL ==========
@st.cache_resource
def load_model():
    with open('apc_model.pkl', 'rb') as f:
        return pickle.load(f)

artifacts = load_model()
model = artifacts['model']
le_dosage = artifacts['le_dosage']
le_type = artifacts['le_type']
scaler = artifacts['scaler']

# ========== CUSTOM CSS - CLEAN & MODERN ==========
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Global Reset */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Main Background */
    .stApp {
        background: #0a0a0f;
    }

    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #12121a 0%, #0d0d12 100%);
        border-right: 1px solid rgba(255,255,255,0.05);
    }

    [data-testid="stSidebar"] .stMarkdown p,
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #ffffff !important;
    }

    [data-testid="stSidebar"] label {
        color: #a0a0a0 !important;
    }

    /* Logo Section */
    .logo-container {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 8px 0;
        margin-bottom: 24px;
    }

    .logo-icon {
        width: 48px;
        height: 48px;
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
    }

    .logo-text {
        font-size: 20px;
        font-weight: 700;
        color: #ffffff;
        letter-spacing: -0.5px;
    }

    .logo-subtext {
        font-size: 11px;
        color: #6b7280;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* Navigation Menu */
    .nav-item {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 14px 16px;
        margin: 6px 0;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.2s ease;
        color: #9ca3af;
        font-weight: 500;
        font-size: 14px;
    }

    .nav-item:hover {
        background: rgba(99, 102, 241, 0.1);
        color: #ffffff;
    }

    .nav-item.active {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: #ffffff;
    }

    /* Main Content Area */
    .main-header {
        padding: 40px 0 30px 0;
    }

    .main-title {
        font-size: 32px;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff 0%, #a5b4fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 8px;
        letter-spacing: -1px;
    }

    .main-subtitle {
        font-size: 15px;
        color: #6b7280;
        font-weight: 400;
    }

    /* Glass Card */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 28px;
        margin-bottom: 20px;
    }

    .card-header {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 24px;
    }

    .card-icon {
        width: 40px;
        height: 40px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 18px;
    }

    .card-icon.purple { background: rgba(139, 92, 246, 0.15); }
    .card-icon.blue { background: rgba(59, 130, 246, 0.15); }
    .card-icon.green { background: rgba(34, 197, 94, 0.15); }
    .card-icon.orange { background: rgba(249, 115, 22, 0.15); }

    .card-title {
        font-size: 16px;
        font-weight: 600;
        color: #ffffff;
        letter-spacing: -0.3px;
    }

    .card-desc {
        font-size: 13px;
        color: #6b7280;
    }

    /* Input Styling */
    .stSelectbox > div > div,
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        font-size: 14px !important;
    }

    .stSelectbox label,
    .stNumberInput label {
        color: #9ca3af !important;
        font-size: 13px !important;
        font-weight: 500 !important;
        margin-bottom: 8px !important;
    }

    /* Primary Button */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 14px;
        padding: 16px 32px;
        font-weight: 600;
        font-size: 15px;
        letter-spacing: -0.3px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(99, 102, 241, 0.3);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 30px rgba(99, 102, 241, 0.4);
    }

    /* Result Cards */
    .result-card {
        border-radius: 24px;
        padding: 40px;
        text-align: center;
        position: relative;
        overflow: hidden;
    }

    .result-drug {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
        border: 1px solid rgba(34, 197, 94, 0.3);
    }

    .result-supply {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.1) 0%, rgba(99, 102, 241, 0.05) 100%);
        border: 1px solid rgba(59, 130, 246, 0.3);
    }

    .result-icon {
        font-size: 56px;
        margin-bottom: 16px;
    }

    .result-label {
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #9ca3af;
        margin-bottom: 8px;
    }

    .result-value {
        font-size: 28px;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -0.5px;
        margin-bottom: 12px;
    }

    .result-drug .result-value { color: #22c55e; }
    .result-supply .result-value { color: #3b82f6; }

    .confidence-bar {
        height: 6px;
        background: rgba(255,255,255,0.1);
        border-radius: 3px;
        margin: 20px auto 0;
        max-width: 200px;
        overflow: hidden;
    }

    .confidence-fill {
        height: 100%;
        border-radius: 3px;
        transition: width 0.5s ease;
    }

    .result-drug .confidence-fill { background: linear-gradient(90deg, #22c55e, #4ade80); }
    .result-supply .confidence-fill { background: linear-gradient(90deg, #3b82f6, #60a5fa); }

    /* Stat Cards */
    .stat-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 16px;
        margin-bottom: 24px;
    }

    .stat-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
    }

    .stat-icon {
        font-size: 28px;
        margin-bottom: 12px;
    }

    .stat-value {
        font-size: 28px;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 4px;
    }

    .stat-label {
        font-size: 12px;
        color: #6b7280;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* Progress Bar Custom */
    .feature-item {
        margin-bottom: 20px;
    }

    .feature-header {
        display: flex;
        justify-content: space-between;
        margin-bottom: 8px;
    }

    .feature-name {
        font-size: 14px;
        font-weight: 500;
        color: #ffffff;
    }

    .feature-value {
        font-size: 14px;
        font-weight: 600;
        color: #8b5cf6;
    }

    .feature-bar {
        height: 8px;
        background: rgba(255,255,255,0.08);
        border-radius: 4px;
        overflow: hidden;
    }

    .feature-fill {
        height: 100%;
        background: linear-gradient(90deg, #6366f1, #8b5cf6);
        border-radius: 4px;
        transition: width 0.5s ease;
    }

    /* Status Badge */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 12px;
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.3);
        border-radius: 20px;
        font-size: 12px;
        color: #22c55e;
        font-weight: 500;
    }

    .status-dot {
        width: 6px;
        height: 6px;
        background: #22c55e;
        border-radius: 50%;
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    /* Divider */
    .custom-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        margin: 32px 0;
    }

    /* File Uploader */
    .stFileUploader > div {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 2px dashed rgba(255, 255, 255, 0.1) !important;
        border-radius: 16px !important;
    }

    .stFileUploader label {
        color: #9ca3af !important;
    }

    /* DataFrame */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 40px 20px;
        border-top: 1px solid rgba(255,255,255,0.05);
        margin-top: 60px;
    }

    .footer-text {
        font-size: 13px;
        color: #4b5563;
    }

    .footer-brand {
        font-weight: 600;
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
</style>
""", unsafe_allow_html=True)

# ========== SIDEBAR ==========
with st.sidebar:
    # Logo
    st.markdown("""
        <div class="logo-container">
            <div class="logo-icon">💊</div>
            <div>
                <div class="logo-text">Sistem Klasifikasi Penyimpanan Apotek</div>
                <div class="logo-subtext">Sistem Intelijen</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    # Navigation
    menu = st.radio(
        "MENU",
        ["🎯 Analisis Tunggal", "📁 Proses Batch", "📊 Analitik"],
        label_visibility="collapsed"
    )

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    # System Status
    st.markdown("**STATUS SISTEM**")
    st.markdown(f"""
        <div class="status-badge">
            <span class="status-dot"></span>
            Model AI Aktif
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Akurasi", f"{artifacts['accuracy']*100:.1f}%")
    with col2:
        st.metric("Waktu", datetime.now().strftime("%H:%M"))

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    # Quick Info
    st.markdown("**KATEGORI**")
    st.caption("💊 **Obat** — Produk farmasi")
    st.caption("📦 **Alkes** — Alat kesehatan")

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🔄 Atur Ulang", use_container_width=True):
        st.rerun()

# ========== MAIN CONTENT ==========
if menu == "🎯 Analisis Tunggal":
    # Header
    st.markdown("""
        <div class="main-header">
            <h1 class="main-title">Analisis Tunggal</h1>
            <p class="main-subtitle">Analisis klasifikasi produk individual dengan prediksi berbasis AI</p>
        </div>
    """, unsafe_allow_html=True)

    # Input Section
    col_left, col_right = st.columns(2, gap="large")

    with col_left:
        st.markdown("""
            <div class="glass-card">
                <div class="card-header">
                    <div class="card-icon purple">💊</div>
                    <div>
                        <div class="card-title">Informasi Produk</div>
                        <div class="card-desc">Detail dasar produk</div>
                    </div>
                </div>
        """, unsafe_allow_html=True)

        dosage_form = st.selectbox(
            "Bentuk Sediaan",
            sorted(le_dosage.classes_.tolist()),
            help="Bentuk fisik produk"
        )

        sheet = st.number_input(
            "Unit per Kemasan",
            min_value=1,
            value=1,
            step=1,
            help="Jumlah unit dalam satu kemasan"
        )

        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown("""
            <div class="glass-card">
                <div class="card-header">
                    <div class="card-icon blue">📊</div>
                    <div>
                        <div class="card-title">Data Penjualan</div>
                        <div class="card-desc">Informasi transaksi</div>
                    </div>
                </div>
        """, unsafe_allow_html=True)

        sales_sheet = st.number_input(
            "Penjualan Eceran (Unit)",
            min_value=0,
            value=0,
            step=1,
            help="Total penjualan unit eceran"
        )

        sales_pack = st.number_input(
            "Penjualan Grosir (Kemasan)",
            min_value=0,
            value=0,
            step=1,
            help="Total penjualan kemasan grosir"
        )

        st.markdown('</div>', unsafe_allow_html=True)

    # Predict Button
    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🔍 ANALISIS PRODUK", use_container_width=True):
        try:
            d_enc = le_dosage.transform([dosage_form.lower().strip()])[0]
            features = scaler.transform([[d_enc, sheet, sales_sheet, sales_pack]])
            pred = model.predict(features)[0]
            result = le_type.inverse_transform([pred])[0]
            proba = model.predict_proba(features)[0]
            confidence = max(proba) * 100

            st.markdown("<br>", unsafe_allow_html=True)

            if result == 'drug':
                st.markdown(f"""
                    <div class="result-card result-drug">
                        <div class="result-icon">💊</div>
                        <div class="result-label">Hasil Klasifikasi</div>
                        <div class="result-value">OBAT</div>
                        <p style="color: #9ca3af; font-size: 14px;">
                            Produk ini diklasifikasikan sebagai obat farmasi
                        </p>
                        <div class="confidence-bar">
                            <div class="confidence-fill" style="width: {confidence}%;"></div>
                        </div>
                        <p style="color: #6b7280; font-size: 12px; margin-top: 12px;">
                            Tingkat Keyakinan: {confidence:.1f}%
                        </p>
                    </div>
                """, unsafe_allow_html=True)
                st.balloons()
            else:
                st.markdown(f"""
                    <div class="result-card result-supply">
                        <div class="result-icon">📦</div>
                        <div class="result-label">Hasil Klasifikasi</div>
                        <div class="result-value">ALKES</div>
                        <p style="color: #9ca3af; font-size: 14px;">
                            Produk ini diklasifikasikan sebagai alat kesehatan
                        </p>
                        <div class="confidence-bar">
                            <div class="confidence-fill" style="width: {confidence}%;"></div>
                        </div>
                        <p style="color: #6b7280; font-size: 12px; margin-top: 12px;">
                            Tingkat Keyakinan: {confidence:.1f}%
                        </p>
                    </div>
                """, unsafe_allow_html=True)

        except Exception as e:
            st.error(f"⚠️ Kesalahan: {e}")

elif menu == "📁 Proses Batch":
    st.markdown("""
        <div class="main-header">
            <h1 class="main-title">Pemrosesan Batch</h1>
            <p class="main-subtitle">Unggah file CSV untuk analisis klasifikasi massal</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="glass-card">
            <div class="card-header">
                <div class="card-icon green">📂</div>
                <div>
                    <div class="card-title">Unggah Dataset</div>
                    <div class="card-desc">Mendukung format CSV</div>
                </div>
            </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Pilih file CSV", type="csv", label_visibility="collapsed")

    if uploaded_file:
        df = pd.read_csv(uploaded_file)

        st.markdown(f"""
            <div style="padding: 16px; background: rgba(99, 102, 241, 0.1); border-radius: 12px; margin: 16px 0;">
                <span style="color: #a5b4fc;">📊 Siap diproses</span>
                <span style="color: #ffffff; font-weight: 600;"> {len(df)} data</span>
            </div>
        """, unsafe_allow_html=True)

        st.dataframe(df.head(10), use_container_width=True)

        if st.button("🚀 MULAI KLASIFIKASI", use_container_width=True):
            with st.spinner("Memproses..."):
                results = []
                progress = st.progress(0)

                for idx, row in df.iterrows():
                    try:
                        d_form = str(row['dosage_form']).lower().strip()
                        d_enc = le_dosage.transform([d_form])[0] if d_form in le_dosage.classes_ else 0
                        sheet_val = row.get('Sheet', 0)
                        sales_sheet_val = row.get('Sales_Sheet', 0)
                        sales_pack_val = row.get('Sales_pack', 0)
                        features = scaler.transform([[d_enc, sheet_val, sales_sheet_val, sales_pack_val]])
                        pred = model.predict(features)[0]
                        result = le_type.inverse_transform([pred])[0]
                        results.append(result)
                    except:
                        results.append("Error")

                    progress.progress((idx + 1) / len(df))

                df['HASIL_AI'] = results

                drug_count = sum(1 for r in results if r == 'drug')
                supply_count = sum(1 for r in results if r == 'supply')

                st.markdown("<br>", unsafe_allow_html=True)

                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.markdown(f"""
                        <div class="stat-card">
                            <div class="stat-icon">💊</div>
                            <div class="stat-value">{drug_count}</div>
                            <div class="stat-label">Obat</div>
                        </div>
                    """, unsafe_allow_html=True)
                with col_b:
                    st.markdown(f"""
                        <div class="stat-card">
                            <div class="stat-icon">📦</div>
                            <div class="stat-value">{supply_count}</div>
                            <div class="stat-label">Alkes</div>
                        </div>
                    """, unsafe_allow_html=True)
                with col_c:
                    st.markdown(f"""
                        <div class="stat-card">
                            <div class="stat-icon">🎯</div>
                            <div class="stat-value">{len(results)}</div>
                            <div class="stat-label">Total</div>
                        </div>
                    """, unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.dataframe(df, use_container_width=True)

                csv = df.to_csv(index=False)
                st.download_button(
                    "📥 Unduh Hasil",
                    csv,
                    "hasil_klasifikasi.csv",
                    use_container_width=True
                )

    st.markdown('</div>', unsafe_allow_html=True)

elif menu == "📊 Analitik":
    st.markdown("""
        <div class="main-header">
            <h1 class="main-title">Dasbor Analitik</h1>
            <p class="main-subtitle">Metrik performa model dan analisis fitur</p>
        </div>
    """, unsafe_allow_html=True)

    # Stats
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">🎯</div>
                <div class="stat-value">{artifacts['accuracy']*100:.1f}%</div>
                <div class="stat-label">Akurasi Model</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">💊</div>
                <div class="stat-value">{len(le_dosage.classes_)}</div>
                <div class="stat-label">Bentuk Sediaan</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon">📋</div>
                <div class="stat-value">{len(le_type.classes_)}</div>
                <div class="stat-label">Kategori</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    # Feature Importance
    st.markdown("""
        <div class="glass-card">
            <div class="card-header">
                <div class="card-icon orange">📈</div>
                <div>
                    <div class="card-title">Pentingnya Fitur</div>
                    <div class="card-desc">Faktor paling berpengaruh dalam klasifikasi</div>
                </div>
            </div>
    """, unsafe_allow_html=True)

    feature_names = ['Bentuk Sediaan', 'Unit/Kemasan', 'Penjualan (Unit)', 'Penjualan (Kemasan)']
    importance = model.feature_importances_

    for name, imp in sorted(zip(feature_names, importance), key=lambda x: x[1], reverse=True):
        st.markdown(f"""
            <div class="feature-item">
                <div class="feature-header">
                    <span class="feature-name">{name}</span>
                    <span class="feature-value">{imp*100:.1f}%</span>
                </div>
                <div class="feature-bar">
                    <div class="feature-fill" style="width: {imp*100}%;"></div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== FOOTER ==========
st.markdown("""
    <div class="footer">
        <p class="footer-text">
            Didukung oleh <span class="footer-brand">APC Pro</span> • Decision Tree Classifier
        </p>
    </div>
""", unsafe_allow_html=True)

print("✅ app.py!")