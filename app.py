import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random
import time

# ──────────────────────────────────────────────
#  PAGE CONFIG
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="Kisan Alert AI",
    layout="wide",
    page_icon="🌾",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────
#  CUSTOM CSS — premium dark-green agricultural theme
# ──────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Noto+Sans+Telugu&display=swap');

/* Global */
html, body, [class*="css"] {
    font-family: 'Inter', 'Noto Sans Telugu', sans-serif;
}

/* Dark background */
.stApp {
    background: linear-gradient(135deg, #0a1628 0%, #0d2137 40%, #0a2010 100%);
    color: #e8f5e9;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d2137 0%, #0a2010 100%);
    border-right: 1px solid rgba(76, 175, 80, 0.3);
}
[data-testid="stSidebar"] * { color: #c8e6c9 !important; }

/* Main title */
.kisan-hero {
    background: linear-gradient(135deg, #1b5e20, #1a237e, #004d40);
    border-radius: 16px;
    padding: 32px 40px;
    margin-bottom: 24px;
    border: 1px solid rgba(76,175,80,0.4);
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    position: relative;
    overflow: hidden;
}
.kisan-hero::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(ellipse at center, rgba(76,175,80,0.08) 0%, transparent 60%);
    animation: pulse 4s ease-in-out infinite;
}
@keyframes pulse {
    0%, 100% { transform: scale(1); opacity: 0.5; }
    50% { transform: scale(1.1); opacity: 1; }
}
.kisan-hero h1 { color: #ffffff; font-size: 2.4rem; font-weight: 800; margin: 0; }
.kisan-hero p { color: #a5d6a7; font-size: 1.0rem; margin: 8px 0 0; }
.hero-badges { display: flex; gap: 10px; margin-top: 16px; flex-wrap: wrap; }
.hero-badge {
    background: rgba(76,175,80,0.2);
    border: 1px solid rgba(76,175,80,0.5);
    color: #81c784;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
}

/* Metric cards */
.metric-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(76,175,80,0.2);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    transition: all 0.3s ease;
}
.metric-card:hover {
    border-color: rgba(76,175,80,0.6);
    background: rgba(76,175,80,0.08);
    transform: translateY(-2px);
}
.metric-value { font-size: 2.2rem; font-weight: 800; color: #69f0ae; }
.metric-label { font-size: 0.82rem; color: #90a4ae; margin-top: 4px; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.04);
    border-radius: 12px;
    padding: 4px;
    gap: 4px;
    border: 1px solid rgba(76,175,80,0.2);
}
.stTabs [data-baseweb="tab"] {
    color: #90a4ae !important;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: 600;
    font-size: 0.88rem;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #2e7d32, #1565c0) !important;
    color: #ffffff !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #2e7d32, #388e3c);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 12px 28px;
    transition: all 0.3s ease;
    font-size: 0.92rem;
    box-shadow: 0 4px 15px rgba(46,125,50,0.3);
}
.stButton > button:hover {
    background: linear-gradient(135deg, #1b5e20, #2e7d32);
    transform: translateY(-1px);
    box-shadow: 0 6px 20px rgba(46,125,50,0.5);
}

/* Alert boxes */
.alert-critical {
    background: linear-gradient(135deg, rgba(183,28,28,0.2), rgba(183,28,28,0.05));
    border: 1px solid rgba(244,67,54,0.5);
    border-left: 4px solid #f44336;
    border-radius: 10px;
    padding: 16px 20px;
    margin: 8px 0;
    color: #ef9a9a;
}
.alert-warning {
    background: linear-gradient(135deg, rgba(230,81,0,0.2), rgba(230,81,0,0.05));
    border: 1px solid rgba(255,152,0,0.4);
    border-left: 4px solid #ff9800;
    border-radius: 10px;
    padding: 16px 20px;
    margin: 8px 0;
    color: #ffcc80;
}
.alert-success {
    background: linear-gradient(135deg, rgba(27,94,32,0.3), rgba(27,94,32,0.05));
    border: 1px solid rgba(76,175,80,0.4);
    border-left: 4px solid #4caf50;
    border-radius: 10px;
    padding: 16px 20px;
    margin: 8px 0;
    color: #a5d6a7;
}
.alert-info {
    background: linear-gradient(135deg, rgba(21,101,192,0.2), rgba(21,101,192,0.05));
    border: 1px solid rgba(33,150,243,0.4);
    border-left: 4px solid #2196f3;
    border-radius: 10px;
    padding: 16px 20px;
    margin: 8px 0;
    color: #90caf9;
}

/* RSK ticket */
.rsk-ticket {
    background: linear-gradient(135deg, rgba(0,77,64,0.3), rgba(0,77,64,0.1));
    border: 2px solid rgba(0,191,165,0.5);
    border-radius: 12px;
    padding: 20px 24px;
    margin: 12px 0;
}
.ticket-id {
    font-size: 1.4rem;
    font-weight: 800;
    color: #1de9b6;
    letter-spacing: 2px;
    font-family: monospace;
}
.ticket-label { color: #80cbc4; font-size: 0.8rem; margin-bottom: 4px; }

/* Slider label */
.stSlider > div > div > div { color: #a5d6a7; }

/* Input */
.stSelectbox > div, .stTextInput > div { color: #c8e6c9; }

/* Progress bar */
.stProgress > div > div { background: linear-gradient(90deg, #2e7d32, #69f0ae); border-radius: 4px; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0d2137; }
::-webkit-scrollbar-thumb { background: #2e7d32; border-radius: 3px; }

/* Satellite NDVI grid */
.ndvi-cell {
    display: inline-block;
    width: 18px; height: 18px;
    border-radius: 3px;
    margin: 1px;
}

/* Voice wave animation */
.voice-wave {
    display: flex;
    align-items: center;
    gap: 4px;
    justify-content: center;
    padding: 16px;
}
.voice-bar {
    width: 4px;
    background: #69f0ae;
    border-radius: 2px;
    animation: wave 1.2s ease-in-out infinite;
}
.voice-bar:nth-child(2) { animation-delay: 0.1s; }
.voice-bar:nth-child(3) { animation-delay: 0.2s; }
.voice-bar:nth-child(4) { animation-delay: 0.3s; }
.voice-bar:nth-child(5) { animation-delay: 0.4s; }
@keyframes wave {
    0%, 100% { height: 8px; }
    50% { height: 28px; }
}

/* Section header */
.section-header {
    color: #69f0ae;
    font-size: 1.1rem;
    font-weight: 700;
    border-bottom: 1px solid rgba(76,175,80,0.3);
    padding-bottom: 8px;
    margin: 20px 0 16px;
}

/* Confidence bar */
.conf-bar-wrapper {
    background: rgba(255,255,255,0.08);
    border-radius: 6px;
    height: 10px;
    overflow: hidden;
    margin: 6px 0;
}
.conf-bar { height: 100%; border-radius: 6px; transition: width 0.8s ease; }

/* Channel badge */
.channel-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(76,175,80,0.12);
    border: 1px solid rgba(76,175,80,0.3);
    border-radius: 20px;
    padding: 5px 14px;
    font-size: 0.82rem;
    color: #a5d6a7;
    margin: 4px 2px;
}
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  TRANSLATIONS
# ──────────────────────────────────────────────
LABELS = {
    "తెలుగు (Telugu)": {
        "title": "🌾 కిసాన్ అలర్ట్ AI",
        "subtitle": "ఉపగ్రహ డేటా · వాతావరణ హెచ్చరికలు · AI వ్యాధి నిర్ధారణ",
        "tab1": "🌱 పంట సిఫార్సు",
        "tab2": "🌦️ నీటిపారుదల హెచ్చరిక",
        "tab3": "🔬 వ్యాధి నిర్ధారణ",
        "tab4": "🏛️ RSK పోర్టల్",
        "predict_btn": "🤖 పంట అంచనా వేయండి",
        "voice_btn": "🎤 వాయిస్ నోట్ రికార్డ్ చేయండి (తెలుగు/హిందీ)",
        "upload_label": "🌿 ఆకు ఫోటో అప్లోడ్ చేయండి (JPG/PNG)",
        "diagnose_btn": "🔬 AI నిర్ధారణ ప్రారంభించండి",
        "lang_code": "te",
    },
    "हिंदी (Hindi)": {
        "title": "🌾 किसान अलर्ट AI",
        "subtitle": "उपग्रह डेटा · मौसम अलर्ट · AI रोग निदान",
        "tab1": "🌱 फसल अनुशंसा",
        "tab2": "🌦️ सिंचाई सलाह",
        "tab3": "🔬 रोग निदान",
        "tab4": "🏛️ RSK पोर्टल",
        "predict_btn": "🤖 फसल अनुमान लगाएं",
        "voice_btn": "🎤 आवाज़ नोट रिकॉर्ड करें (हिंदी/तेलुगु)",
        "upload_label": "🌿 पत्ती की फोटो अपलोड करें (JPG/PNG)",
        "diagnose_btn": "🔬 AI निदान शुरू करें",
        "lang_code": "hi",
    },
    "English": {
        "title": "🌾 Kisan Alert AI",
        "subtitle": "Satellite Intelligence · Weather Alerts · AI Disease Diagnosis",
        "tab1": "🌱 Crop Recommendation",
        "tab2": "🌦️ Irrigation Advisory",
        "tab3": "🔬 Disease Diagnosis",
        "tab4": "🏛️ RSK Portal",
        "predict_btn": "🤖 Predict Optimal Crop",
        "voice_btn": "🎤 Record Voice Note (Telugu/Hindi/English)",
        "upload_label": "🌿 Upload leaf photo for diagnosis (JPG/PNG)",
        "diagnose_btn": "🔬 Run AI Diagnosis",
        "lang_code": "en",
    },
}

CROP_DB = {
    "Paddy (వరి)":     {"water": "High",   "ph_min": 5.5, "ph_max": 7.0, "N": (80,120), "icon": "🌾"},
    "Groundnut (వేరుశనగ)": {"water": "Low", "ph_min": 6.0, "ph_max": 7.0, "N": (10,40),  "icon": "🥜"},
    "Cotton (పత్తి)":  {"water": "Medium", "ph_min": 5.8, "ph_max": 8.0, "N": (60,100), "icon": "☁️"},
    "Ragi (రాగులు)":   {"water": "Low",    "ph_min": 5.5, "ph_max": 7.5, "N": (30,60),  "icon": "🌿"},
    "Maize (మొక్కజొన్న)": {"water": "Medium","ph_min": 5.8,"ph_max": 7.5,"N": (70,110), "icon": "🌽"},
    "Sunflower (పొద్దుతిరుగుడు)": {"water": "Low","ph_min":6.0,"ph_max":7.5,"N": (40,80),"icon": "🌻"},
    "Chickpea (శనగలు)": {"water": "Low",   "ph_min": 6.0, "ph_max": 7.5, "N": (10,30),  "icon": "🫘"},
    "Tomato (టమాటో)":  {"water": "Medium", "ph_min": 6.0, "ph_max": 7.0, "N": (50,90),  "icon": "🍅"},
}

DISEASE_DB = {
    "early_spot": {
        "name": "Early Leaf Spot (Cercospora arachidicola)",
        "telugu": "తొలి ఆకు మచ్చ వ్యాధి",
        "hindi": "प्रारंभिक पत्ती धब्बा रोग",
        "confidence": 88,
        "severity": "Moderate",
        "color": "#ff9800",
        "treatment": "Apply Chlorothalonil 75WP @ 2g/L water. Spray at 14-day intervals.",
        "treatment_te": "క్లోరోథలోనిల్ 75WP @ 2 గ్రా/లీ నీటిలో కలిపి పిచికారీ చేయండి.",
        "treatment_hi": "क्लोरोथैलोनिल 75WP @ 2g/L पानी में मिलाकर छिड़काव करें।",
        "dealer_dist": "4.2 km",
    },
    "late_blight": {
        "name": "Late Blight (Phytophthora infestans)",
        "telugu": "ఆలస్య ఎండు తెగులు",
        "hindi": "पछेती झुलसा रोग",
        "confidence": 92,
        "severity": "Severe",
        "color": "#f44336",
        "treatment": "Apply Metalaxyl-M + Mancozeb 68WG @ 2.5g/L. Remove infected leaves.",
        "treatment_te": "మెటలాక్సిల్-M + మాంకోజెబ్ 68WG @ 2.5 గ్రా/లీ పిచికారీ చేయండి.",
        "treatment_hi": "मेटालैक्सिल-M + मैंकोजेब 68WG @ 2.5g/L का छिड़काव करें।",
        "dealer_dist": "2.8 km",
    },
    "healthy": {
        "name": "No Disease Detected — Crop appears healthy",
        "telugu": "వ్యాధి లేదు — పంట ఆరోగ్యంగా ఉంది",
        "hindi": "कोई रोग नहीं — फसल स्वस्थ दिखती है",
        "confidence": 96,
        "severity": "None",
        "color": "#4caf50",
        "treatment": "Continue current agronomic practices. Monitor weekly.",
        "treatment_te": "ప్రస్తుత వ్యవసాయ పద్ధతులు కొనసాగించండి. వారానికి పర్యవేక్షించండి.",
        "treatment_hi": "वर्तमान कृषि प्रथाओं को जारी रखें। साप्ताहिक निगरानी करें।",
        "dealer_dist": "—",
    },
}

# ──────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🌐 भाषा / Language / భాష")
    lang = st.radio("", list(LABELS.keys()), index=0, label_visibility="collapsed")
    txt = LABELS[lang]

    st.markdown("---")
    st.markdown("### 📍 Location")
    district = st.selectbox("District", [
        "Guntur (గుంటూరు)", "Krishna (కృష్ణా)", "Nalgonda (నల్గొండ)",
        "Khammam (ఖమ్మం)", "Warangal (వరంగల్)", "Kurnool (కర్నూలు)"
    ])
    mandal = st.selectbox("Mandal", ["Tenali", "Bapatla", "Narasaraopet", "Sattenapalle", "Vinukonda"])
    season = st.selectbox("Season / సీజన్", ["Kharif 2025 (ఖరీఫ్)", "Rabi 2025-26 (రబీ)", "Zaid 2026 (జాయిద్)"])

    st.markdown("---")
    st.markdown("### 📡 Satellite Status")
    st.markdown("""
    <div style='font-size:0.82rem; color:#80cbc4;'>
    🛰️ <b>Sentinel-2</b> &nbsp; <span style='color:#69f0ae;'>● LIVE</span><br>
    🌦️ <b>IMD Grid</b> &nbsp;&nbsp;&nbsp; <span style='color:#69f0ae;'>● LIVE</span><br>
    🤖 <b>Vertex AI</b> &nbsp;&nbsp; <span style='color:#69f0ae;'>● ACTIVE</span><br>
    📶 <b>RSK Sync</b> &nbsp;&nbsp;&nbsp; <span style='color:#ffcc80;'>● 2G Mode</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📞 Quick Help")
    st.markdown("""
    <div style='font-size:0.82rem; color:#80cbc4;'>
    🆓 <b>Toll-Free IVR:</b><br>
    <span style='color:#69f0ae; font-size:1.1rem; font-family:monospace;'>1800-XXX-XXXX</span><br><br>
    📱 <b>WhatsApp:</b> Send <code>HELP</code><br>
    📟 <b>SMS:</b> KISAN to 56070
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.caption(f"Last Satellite Pass: {datetime.now().strftime('%d %b %Y, %H:%M')} IST")

# ──────────────────────────────────────────────
#  HERO HEADER
# ──────────────────────────────────────────────
st.markdown(f"""
<div class="kisan-hero">
    <h1>{txt['title']}</h1>
    <p>{txt['subtitle']}</p>
    <div class="hero-badges">
        <span class="hero-badge">🛰️ Sentinel-2 Satellite</span>
        <span class="hero-badge">🤖 Vertex AI Vision</span>
        <span class="hero-badge">🌦️ IMD + Open-Meteo</span>
        <span class="hero-badge">📍 {district.split(' ')[0]}, {mandal}</span>
        <span class="hero-badge">🗣️ 10 Indic Languages</span>
        <span class="hero-badge">🏛️ 10,641 RSK Network</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  TOP METRICS ROW
# ──────────────────────────────────────────────
c1, c2, c3, c4, c5 = st.columns(5)
metrics = [
    ("1.2M+", "Farmers Served"),
    ("94.3%", "Diagnosis Accuracy"),
    ("−31%", "Water Saved"),
    ("+26.6%", "Avg Yield Gain"),
    ("8 sec", "Alert Latency"),
]
for col, (val, lbl) in zip([c1,c2,c3,c4,c5], metrics):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{val}</div>
            <div class="metric-label">{lbl}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  TABS
# ──────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([txt["tab1"], txt["tab2"], txt["tab3"], txt["tab4"]])

# ════════════════════════════════════════════════
#  TAB 1 — CROP RECOMMENDATION
# ════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header">📊 Soil & Satellite Data Input</div>', unsafe_allow_html=True)

    col_a, col_b, col_c = st.columns([1.2, 1.2, 1])

    with col_a:
        st.markdown("**🧪 Soil Nutrients (kg/ha)**")
        nitrogen   = st.slider("Nitrogen (N) — నత్రజని",   0, 140, 90, help="Recommended: 80–120 for paddy, 10–40 for legumes")
        phosphorus = st.slider("Phosphorus (P) — భాస్వరం", 0, 100, 42)
        potassium  = st.slider("Potassium (K) — పొటాషియం",  0, 80,  43)

    with col_b:
        st.markdown("**🌍 Field Parameters**")
        ph = st.slider("Soil pH — మట్టి pH", 4.0, 9.0, 6.5, 0.1)
        rainfall = st.slider("Avg Annual Rainfall (mm) — వర్షపాతం", 400, 1500, 850)
        temperature = st.slider("Avg Temperature (°C) — ఉష్ణోగ్రత", 20, 45, 31)

    with col_c:
        st.markdown("**📡 Satellite NDVI Zones**")
        groundwater = st.selectbox("Groundwater Depth",
            ["Critical (<20m) ⚠️", "Semi-Critical (20–50m) ⚡", "Safe (>50m) ✅"])
        land_size = st.number_input("Farm Size (acres) — పొలం పరిమాణం", 0.5, 50.0, 3.5, 0.5)
        irrigation = st.selectbox("Irrigation Type", ["Drip 💧", "Flood 🌊", "Sprinkler 🚿", "Rainfed 🌧️"])

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(txt["predict_btn"], key="predict"):
        with st.spinner("🛰️ Fetching Sentinel-2 NDVI data... Running AI model..."):
            time.sleep(1.8)

        # Score each crop
        scores = {}
        for crop, data in CROP_DB.items():
            score = 100
            # pH match
            if data["ph_min"] <= ph <= data["ph_max"]:
                score += 20
            else:
                score -= 20
            # Nitrogen match
            n_min, n_max = data["N"]
            if n_min <= nitrogen <= n_max:
                score += 25
            elif nitrogen > n_max:
                score -= 15
            # Water match
            if groundwater.startswith("Critical") and data["water"] == "Low":
                score += 30
            elif groundwater.startswith("Safe") and data["water"] == "High":
                score += 20
            elif groundwater.startswith("Critical") and data["water"] == "High":
                score -= 40
            # Rainfall
            if rainfall < 600 and data["water"] == "Low":
                score += 15
            elif rainfall > 900 and data["water"] == "High":
                score += 15
            scores[crop] = max(0, min(100, score))

        sorted_crops = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        top3 = sorted_crops[:3]

        r1, r2 = st.columns([1.4, 1])
        with r1:
            st.markdown("### 🏆 AI Crop Recommendations")
            for rank, (crop, score) in enumerate(top3):
                icon = CROP_DB[crop]["icon"]
                medal = ["🥇", "🥈", "🥉"][rank]
                bar_color = ["#69f0ae", "#ffb74d", "#90caf9"][rank]
                st.markdown(f"""
                <div class="metric-card" style="text-align:left; margin:8px 0; padding:16px 20px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.1rem; font-weight:700; color:#e8f5e9;">{medal} {icon} {crop}</span>
                        <span style="font-size:1.3rem; font-weight:800; color:{bar_color};">{score}%</span>
                    </div>
                    <div class="conf-bar-wrapper"><div class="conf-bar" style="width:{score}%; background:{bar_color};"></div></div>
                    <div style="font-size:0.78rem; color:#78909c; margin-top:6px;">
                        pH range: {CROP_DB[crop]['ph_min']}–{CROP_DB[crop]['ph_max']} | 
                        Water need: {CROP_DB[crop]['water']} | 
                        N optimal: {CROP_DB[crop]['N'][0]}–{CROP_DB[crop]['N'][1]} kg/ha
                    </div>
                </div>
                """, unsafe_allow_html=True)

            best_crop = top3[0][0]
            st.markdown(f"""
            <div class="alert-success">
            <b>🤖 AI Recommendation:</b> Based on your soil profile (N={nitrogen}, pH={ph}), 
            groundwater status, and Sentinel-2 NDVI data for {district.split('(')[0].strip()},
            the optimal crop for {season} is <b>{best_crop}</b>.
            Estimated yield potential: <b>+{random.randint(18,32)}% above district average.</b>
            </div>
            """, unsafe_allow_html=True)

        with r2:
            st.markdown("### 📡 NDVI Satellite Snapshot")
            # Simulate NDVI heatmap
            np.random.seed(42)
            ndvi_data = np.random.uniform(0.2, 0.85, (12, 15))
            # Add some spatial structure
            for i in range(12):
                for j in range(15):
                    ndvi_data[i][j] += 0.1 * np.sin(i/3) * np.cos(j/3)
            ndvi_data = np.clip(ndvi_data, 0, 1)

            fig = px.imshow(
                ndvi_data,
                color_continuous_scale=["#b71c1c","#f44336","#ff9800","#ffeb3b","#8bc34a","#2e7d32","#1b5e20"],
                zmin=0, zmax=1,
                labels={"color": "NDVI"},
                title=f"Sentinel-2 NDVI — {mandal} Mandal",
                aspect="auto"
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#c8e6c9",
                title_font_size=13,
                margin=dict(l=0, r=0, t=35, b=0),
                coloraxis_showscale=True,
            )
            fig.update_traces(hovertemplate="NDVI: %{z:.2f}<extra></extra>")
            fig.update_xaxes(showticklabels=False)
            fig.update_yaxes(showticklabels=False)
            st.plotly_chart(fig, use_container_width=True)

            st.markdown(f"""
            <div style="font-size:0.8rem; color:#80cbc4; line-height:1.7;">
            🟢 <b>High NDVI (0.7–1.0):</b> Healthy vegetation<br>
            🟡 <b>Medium NDVI (0.4–0.7):</b> Stressed / moderate<br>
            🔴 <b>Low NDVI (0–0.4):</b> Bare soil / distressed<br>
            📍 Parcel area: <b>{land_size} acres</b><br>
            📅 Last pass: <b>{datetime.now().strftime('%d %b %Y')}</b>
            </div>
            """, unsafe_allow_html=True)

# ════════════════════════════════════════════════
#  TAB 2 — IRRIGATION ADVISORY
# ════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">🚨 Real-Time Irrigation Intelligence</div>', unsafe_allow_html=True)

    # Active alert banner
    st.markdown("""
    <div class="alert-critical">
    <b>⚠️ DRY-SPELL ALERT — ACTIVE</b><br>
    No significant rainfall (>5mm) predicted for the next <b>11 days</b> in Guntur District.
    Ground moisture index dropping at <b>−4.2% per day</b>. Immediate action required.
    </div>
    <div class="alert-warning">
    <b>💡 IRRIGATION ADVISORY:</b> Schedule controlled drip irrigation <b>tomorrow between 5:00 AM – 8:00 AM</b>. 
    Avoid midday watering (evaporation loss up to 40%). Apply 30–35mm equivalent.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_l, col_r = st.columns([1.3, 1])

    with col_l:
        # 14-day soil moisture + rainfall forecast
        days = pd.date_range(start=datetime.today(), periods=14)
        moisture = [62, 58, 53, 48, 43, 38, 33, 29, 25, 22, 19, 17, 15, 28]
        rainfall_mm = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 13, 22]
        et0 = [5.2, 5.8, 6.1, 5.9, 6.3, 6.7, 7.1, 6.9, 7.2, 7.5, 7.3, 6.8, 4.1, 3.8]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=days, y=moisture, name="Soil Moisture (%)",
            line=dict(color="#69f0ae", width=2.5),
            fill='tozeroy', fillcolor='rgba(105,240,174,0.1)',
            hovertemplate="Date: %{x|%d %b}<br>Moisture: %{y}%<extra></extra>",
        ))
        fig.add_hline(y=25, line_dash="dash", line_color="#f44336",
                      annotation_text="⚠️ Critical Threshold (25%)",
                      annotation_font_color="#f44336")
        fig.add_hline(y=40, line_dash="dot", line_color="#ff9800",
                      annotation_text="⚡ Warning Level (40%)",
                      annotation_font_color="#ff9800")
        fig.add_trace(go.Bar(
            x=days, y=rainfall_mm, name="Expected Rainfall (mm)",
            marker_color='rgba(33,150,243,0.5)',
            yaxis='y2',
            hovertemplate="Date: %{x|%d %b}<br>Rain: %{y}mm<extra></extra>",
        ))
        fig.update_layout(
            title="14-Day Soil Moisture Forecast & Rainfall Prediction",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c8e6c9",
            legend=dict(orientation="h", y=-0.2),
            yaxis=dict(title="Soil Moisture (%)", gridcolor="rgba(255,255,255,0.07)"),
            yaxis2=dict(title="Rainfall (mm)", overlaying='y', side='right', showgrid=False),
            hovermode="x unified",
            margin=dict(l=10, r=10, t=40, b=10),
        )
        st.plotly_chart(fig, use_container_width=True)

        # ET0 chart
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            x=days[:7], y=et0[:7],
            marker_color=[
                "#f44336" if v > 6.5 else "#ff9800" if v > 5.5 else "#4caf50"
                for v in et0[:7]
            ],
            name="Daily ET₀ (mm)",
            hovertemplate="Date: %{x|%d %b}<br>ET₀: %{y}mm<extra></extra>",
        ))
        fig2.update_layout(
            title="7-Day Reference Evapotranspiration (ET₀) — Penman-Monteith",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c8e6c9",
            yaxis=dict(title="ET₀ (mm/day)", gridcolor="rgba(255,255,255,0.07)"),
            margin=dict(l=10, r=10, t=40, b=10),
        )
        st.plotly_chart(fig2, use_container_width=True)

    with col_r:
        st.markdown("### 📅 7-Day Irrigation Schedule")

        schedule_data = [
            ("Today", "Jul 08", "SKIP", "Rain risk 12%", "rgba(76,175,80,0.15)", "#69f0ae"),
            ("Day 2",  "Jul 09", "IRRIGATE", "ET₀=6.1mm · 5–8 AM", "rgba(33,150,243,0.15)", "#90caf9"),
            ("Day 3",  "Jul 10", "MONITOR", "Moisture 48%", "rgba(255,152,0,0.15)", "#ffcc80"),
            ("Day 4",  "Jul 11", "IRRIGATE", "ET₀=6.7mm · 5–8 AM", "rgba(33,150,243,0.15)", "#90caf9"),
            ("Day 5",  "Jul 12", "MONITOR", "Moisture 38%", "rgba(255,152,0,0.15)", "#ffcc80"),
            ("Day 6",  "Jul 13", "IRRIGATE", "ET₀=7.1mm · 5–8 AM", "rgba(33,150,243,0.15)", "#90caf9"),
            ("Day 7",  "Jul 14", "SKIP", "Rain 13mm forecast", "rgba(76,175,80,0.15)", "#69f0ae"),
        ]
        for day, date, action, note, bg, fg in schedule_data:
            icon = "✅" if action == "SKIP" else "💧" if action == "IRRIGATE" else "👁️"
            st.markdown(f"""
            <div style="background:{bg}; border-radius:10px; padding:12px 16px; margin:6px 0; border:1px solid {fg}33;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="color:#90a4ae; font-size:0.8rem;">{day} · {date}</span>
                    <span style="color:{fg}; font-weight:700; font-size:0.85rem;">{icon} {action}</span>
                </div>
                <div style="color:#b0bec5; font-size:0.78rem; margin-top:4px;">{note}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 💬 SMS/IVR Alert Preview")
        lang_code = txt["lang_code"]
        if lang_code == "te":
            sms_text = "కిసాన్ అలర్ట్: రేపు (09 జూలై) ఉ.5-8 గంటలకు 35mm నీరు పెట్టండి. ET₀=6.1mm. -PADDY-IRR-D2"
        elif lang_code == "hi":
            sms_text = "किसान अलर्ट: कल (09 जुलाई) सुबह 5-8 बजे 35mm सिंचाई करें। ET₀=6.1mm. -PADDY-IRR-D2"
        else:
            sms_text = "KISAN ALERT: Irrigate tomorrow (Jul 09) 5–8 AM, 35mm. ET₀=6.1mm. Code: PADDY-IRR-D2"

        st.code(sms_text, language=None)

        st.markdown("""
        <div class="alert-info">
        <b>📡 Delivery Channels:</b><br>
        <span class="channel-badge">📟 SMS</span>
        <span class="channel-badge">📞 IVR Call</span>
        <span class="channel-badge">💬 WhatsApp</span>
        <span class="channel-badge">🏛️ RSK Kiosk</span>
        <br><br>
        Alert sent to <b>3,241 farmers</b> in {mandal} area.
        </div>
        """.format(mandal=mandal), unsafe_allow_html=True)

        st.markdown("### 🌡️ Current Microclimate")
        weather_cols = st.columns(2)
        weather_data = [
            ("🌡️ Temp", "34.2°C", "#f44336"),
            ("💧 Humidity", "58%", "#2196f3"),
            ("🌬️ Wind", "12 km/h NE", "#69f0ae"),
            ("☀️ UV Index", "8 (High)", "#ff9800"),
        ]
        for i, (lbl, val, col) in enumerate(weather_data):
            with weather_cols[i % 2]:
                st.markdown(f"""
                <div style="background:rgba(255,255,255,0.04); border-radius:8px; padding:12px; margin:4px 0; text-align:center; border:1px solid rgba(255,255,255,0.08);">
                    <div style="font-size:0.78rem; color:#78909c;">{lbl}</div>
                    <div style="font-size:1.1rem; font-weight:700; color:{col};">{val}</div>
                </div>
                """, unsafe_allow_html=True)

# ════════════════════════════════════════════════
#  TAB 3 — DISEASE DIAGNOSIS
# ════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">🔬 Vertex AI Vision — Crop Disease Diagnosis</div>', unsafe_allow_html=True)

    col_upload, col_result = st.columns([1, 1.2])

    with col_upload:
        st.markdown(f"**{txt['upload_label']}**")
        uploaded_file = st.file_uploader(
            "", type=["jpg", "png", "jpeg"],
            label_visibility="collapsed", key="disease_img"
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # Voice note section
        st.markdown("**🎤 Voice Description (hands-free diagnosis)**")
        voice_pressed = st.button(txt["voice_btn"], key="voice_btn")
        if voice_pressed:
            st.session_state["voice_active"] = True

        if st.session_state.get("voice_active"):
            st.markdown("""
            <div style="background:rgba(76,175,80,0.1); border:1px solid rgba(76,175,80,0.4); border-radius:10px; padding:16px; text-align:center;">
                <div style="color:#69f0ae; font-weight:700; margin-bottom:8px;">🔴 Recording... speak now</div>
                <div class="voice-wave">
                    <div class="voice-bar"></div>
                    <div class="voice-bar"></div>
                    <div class="voice-bar"></div>
                    <div class="voice-bar"></div>
                    <div class="voice-bar"></div>
                </div>
                <div style="color:#80cbc4; font-size:0.82rem; margin-top:8px;">
                    Telugu: "నా పత్తి ఆకులపై మచ్చలు వస్తున్నాయి"<br>
                    Hindi: "मेरी फसल की पत्तियाँ पीली पड़ रही हैं"
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button("⏹️ Stop Recording", key="stop_voice"):
                st.session_state["voice_active"] = False
                st.session_state["voice_transcribed"] = True

        if st.session_state.get("voice_transcribed"):
            st.markdown("""
            <div class="alert-success">
            <b>✅ Voice Transcribed (Telugu → English):</b><br>
            <i>"Yellow spots appearing on cotton leaves since 3 days. Edges turning brown."</i>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Crop type
        crop_type = st.selectbox("Crop Type / పంట రకం",
            ["Groundnut (వేరుశనగ)", "Paddy (వరి)", "Cotton (పత్తి)", "Maize (మొక్కజొన్న)", "Tomato (టమాటో)"])

        # Run diagnosis button
        run_diagnosis = st.button(txt["diagnose_btn"], key="diagnose_btn")

        # Demo quick-select
        st.markdown("**🧪 Demo Samples (Click to simulate):**")
        d1, d2, d3 = st.columns(3)
        with d1:
            if st.button("🟡 Leaf Spot", key="demo1"):
                st.session_state["demo_disease"] = "early_spot"
        with d2:
            if st.button("🔴 Late Blight", key="demo2"):
                st.session_state["demo_disease"] = "late_blight"
        with d3:
            if st.button("🟢 Healthy", key="demo3"):
                st.session_state["demo_disease"] = "healthy"

    with col_result:
        disease_key = st.session_state.get("demo_disease")
        show_result = run_diagnosis or (uploaded_file is not None) or disease_key or st.session_state.get("voice_transcribed")

        if show_result:
            if not disease_key:
                disease_key = random.choice(["early_spot", "late_blight", "healthy"])
                st.session_state["demo_disease"] = disease_key

            dis = DISEASE_DB[disease_key]

            with st.spinner("🤖 Vertex AI Vision processing..."):
                time.sleep(1.5)

            if uploaded_file:
                st.image(uploaded_file, caption="📸 Uploaded Sample", use_column_width=True)

            # Severity badge
            sev_color = {"None": "#4caf50", "Moderate": "#ff9800", "Severe": "#f44336"}[dis["severity"]]

            st.markdown(f"""
            <div style="background:rgba(0,0,0,0.3); border:2px solid {dis['color']}55; border-radius:14px; padding:20px 24px;">
                <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:12px;">
                    <div>
                        <div style="font-size:0.8rem; color:#78909c; margin-bottom:4px;">🤖 Vertex AI Vision — Diagnosis Result</div>
                        <div style="font-size:1.1rem; font-weight:800; color:#e8f5e9;">{dis['name']}</div>
                    </div>
                    <div style="background:{sev_color}22; border:1px solid {sev_color}; border-radius:20px; padding:4px 12px; font-size:0.78rem; font-weight:700; color:{sev_color};">
                        {dis['severity']} Risk
                    </div>
                </div>
            """, unsafe_allow_html=True)

            if lang_code == "te":
                st.markdown(f"<div style='color:#a5d6a7; font-size:0.95rem; margin-bottom:12px;'>🗣️ <b>{dis['telugu']}</b></div>", unsafe_allow_html=True)
            elif lang_code == "hi":
                st.markdown(f"<div style='color:#a5d6a7; font-size:0.95rem; margin-bottom:12px;'>🗣️ <b>{dis['hindi']}</b></div>", unsafe_allow_html=True)

            st.markdown(f"""
                <div style="margin-bottom:12px;">
                    <div style="font-size:0.8rem; color:#78909c;">AI Confidence</div>
                    <div style="display:flex; align-items:center; gap:12px;">
                        <div class="conf-bar-wrapper" style="flex:1;"><div class="conf-bar" style="width:{dis['confidence']}%; background:{dis['color']};"></div></div>
                        <span style="font-size:1.2rem; font-weight:800; color:{dis['color']};">{dis['confidence']}%</span>
                    </div>
                </div>
                <div style="border-top:1px solid rgba(255,255,255,0.08); padding-top:12px;">
                    <div style="font-size:0.8rem; color:#78909c; margin-bottom:6px;">💊 Recommended Treatment</div>
                    <div style="color:#c8e6c9; font-size:0.88rem;">{dis['treatment']}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if lang_code == "te":
                trt = dis.get("treatment_te", dis["treatment"])
            elif lang_code == "hi":
                trt = dis.get("treatment_hi", dis["treatment"])
            else:
                trt = dis["treatment"]

            if lang_code != "en":
                st.markdown(f"""
                <div class="alert-info">
                <b>🗣️ స్థానిక భాషలో సలహా / स्थानीय सलाह:</b><br>
                {trt}
                </div>
                """, unsafe_allow_html=True)

            # Auto RSK ticket
            ticket_id = f"RSK-{random.randint(10000,99999)}"
            st.markdown(f"""
            <div class="rsk-ticket">
                <div style="font-size:0.8rem; color:#80cbc4; margin-bottom:8px;">🏛️ Auto-Created RSK Case Ticket</div>
                <div class="ticket-id">{ticket_id}</div>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-top:14px; font-size:0.82rem;">
                    <div><span style="color:#80cbc4;">Crop:</span> <span style="color:#e0f2f1;">{crop_type}</span></div>
                    <div><span style="color:#80cbc4;">Disease:</span> <span style="color:#e0f2f1;">{dis['name'][:28]}...</span></div>
                    <div><span style="color:#80cbc4;">Location:</span> <span style="color:#e0f2f1;">{mandal}, {district.split('(')[0]}</span></div>
                    <div><span style="color:#80cbc4;">Nearest Dealer:</span> <span style="color:#e0f2f1;">{dis['dealer_dist']}</span></div>
                    <div><span style="color:#80cbc4;">Status:</span> <span style="color:#1de9b6;">● Open — AEO Notified</span></div>
                    <div><span style="color:#80cbc4;">Created:</span> <span style="color:#e0f2f1;">{datetime.now().strftime('%d %b %Y, %H:%M')}</span></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown("""
            <div style="border:2px dashed rgba(76,175,80,0.3); border-radius:14px; padding:60px 40px; text-align:center;">
                <div style="font-size:3rem;">🌿</div>
                <div style="color:#69f0ae; font-size:1.1rem; font-weight:700; margin-top:16px;">Upload a leaf photo or click a demo sample</div>
                <div style="color:#546e7a; font-size:0.85rem; margin-top:8px;">
                    Vertex AI Vision will diagnose disease with >94% accuracy in under 8 seconds
                </div>
            </div>
            """, unsafe_allow_html=True)

# ════════════════════════════════════════════════
#  TAB 4 — RSK PORTAL
# ════════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">🏛️ Rythu Seva Kendra Network — Live Status</div>', unsafe_allow_html=True)

    # Summary stats
    sc1, sc2, sc3, sc4 = st.columns(4)
    for col, (val, lbl) in zip([sc1,sc2,sc3,sc4], [
        ("10,641", "RSK Centers Active"),
        ("500", "Kisan Alert Kiosks"),
        ("3,241", "Tickets Today"),
        ("98.2%", "SLA Compliance"),
    ]):
        with col:
            st.markdown(f'<div class="metric-card"><div class="metric-value">{val}</div><div class="metric-label">{lbl}</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1.3, 1])

    with left:
        # RSK activity map simulation
        np.random.seed(99)
        rsk_df = pd.DataFrame({
            "District": ["Guntur","Krishna","Nalgonda","Khammam","Warangal","Kurnool","Nellore","Kadapa"],
            "Active RSKs": [1240, 980, 760, 640, 720, 580, 890, 430],
            "Tickets Today": [312, 245, 189, 156, 178, 134, 210, 98],
            "Avg Response (min)": [12, 15, 22, 28, 19, 31, 14, 35],
            "Lat": [16.3, 16.5, 17.1, 17.3, 17.9, 15.8, 14.4, 14.5],
            "Lon": [80.4, 80.6, 79.3, 80.1, 79.6, 78.0, 79.9, 78.8],
        })
        fig_map = px.scatter_mapbox(
            rsk_df, lat="Lat", lon="Lon",
            size="Active RSKs", color="Tickets Today",
            hover_name="District",
            hover_data={"Avg Response (min)": True, "Tickets Today": True, "Lat": False, "Lon": False},
            color_continuous_scale=["#1b5e20","#69f0ae","#ffeb3b","#ff9800","#f44336"],
            size_max=40, zoom=6.5,
            title="RSK Network Activity — AP + Telangana",
            mapbox_style="carto-darkmatter",
        )
        fig_map.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#c8e6c9",
            margin=dict(l=0, r=0, t=35, b=0),
            height=350,
        )
        st.plotly_chart(fig_map, use_container_width=True)

        # Ticket table
        st.markdown("### 📋 Recent Tickets — {district}".format(district=district.split("(")[0].strip()))
        tickets_df = pd.DataFrame({
            "Ticket ID": [f"RSK-{r}" for r in [88301, 88298, 88290, 88285, 88271]],
            "Farmer": ["Suresh B.", "Lakshmi D.", "Ramu K.", "Parvathi N.", "Govind R."],
            "Issue": ["Early Leaf Spot", "Dry Spell Alert", "Crop Selection", "Late Blight", "Irrigation Query"],
            "Status": ["🟡 In Progress", "✅ Resolved", "✅ Resolved", "🔴 Critical", "✅ Resolved"],
            "Time": ["10 min ago", "45 min ago", "2 hrs ago", "30 min ago", "3 hrs ago"],
        })
        st.dataframe(tickets_df, use_container_width=True, hide_index=True)

    with right:
        st.markdown("### 📊 District Performance")
        fig_bar = px.bar(
            rsk_df, x="District", y="Tickets Today",
            color="Avg Response (min)",
            color_continuous_scale=["#1de9b6","#ffeb3b","#f44336"],
            title="Tickets by District (Response Time Heatmap)",
        )
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c8e6c9",
            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            margin=dict(l=10, r=10, t=35, b=10),
            height=240,
        )
        st.plotly_chart(fig_bar, use_container_width=True)

        st.markdown("### 🔧 Kiosk Hardware Status")
        hardware_data = [
            ("Tenali RSK-001",    "Online ✅",  "98%",  "2G"),
            ("Bapatla RSK-007",   "Online ✅",  "73%",  "3G"),
            ("Narasaraopet-004",  "Sync ⏳",   "45%",  "2G"),
            ("Sattenapalle-012",  "Online ✅",  "100%", "WiFi"),
            ("Vinukonda RSK-003", "Offline ❌", "12%",  "—"),
        ]
        for name, status, battery, conn in hardware_data:
            bat_color = "#f44336" if int(battery.replace("%","")) < 20 else "#ff9800" if int(battery.replace("%","")) < 50 else "#69f0ae"
            st.markdown(f"""
            <div style="background:rgba(255,255,255,0.03); border-radius:8px; padding:10px 14px; margin:4px 0; border:1px solid rgba(255,255,255,0.06); font-size:0.82rem;">
                <div style="display:flex; justify-content:space-between;">
                    <span style="color:#c8e6c9;">{name}</span>
                    <span style="color:#90a4ae;">{status} · 📶{conn} · 🔋<span style="color:{bat_color};">{battery}</span></span>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 🌐 Inclusive Access Channels")
        channels = [
            ("📟", "SMS Alerts", "1.8M farmers", "#69f0ae"),
            ("📞", "IVR (Telugu/Hindi)", "420K calls/day", "#90caf9"),
            ("💬", "WhatsApp Bot", "680K active", "#a5d6a7"),
            ("🏛️", "RSK Kiosks", "500 units live", "#ffcc80"),
            ("📱", "Android App", "92K installs", "#ce93d8"),
        ]
        for icon, name, stat, color in channels:
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between; align-items:center; padding:8px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
                <span style="font-size:0.9rem;">{icon} <span style="color:#c8e6c9;">{name}</span></span>
                <span style="color:{color}; font-size:0.82rem; font-weight:700;">{stat}</span>
            </div>
            """, unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  FOOTER
# ──────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; padding:24px; border-top:1px solid rgba(76,175,80,0.2); color:#546e7a; font-size:0.8rem;">
    🌾 <b style="color:#69f0ae;">Kisan Alert AI</b> &nbsp;|&nbsp; 
    Track 4: Agriculture &nbsp;|&nbsp; 
    Powered by Google <b>Vertex AI</b> · <b>Sentinel-2</b> · <b>IMD</b> &nbsp;|&nbsp;
    📞 Toll-Free: 1800-XXX-XXXX &nbsp;|&nbsp; 
    📟 SMS KISAN to 56070 &nbsp;|&nbsp;
    <a href="mailto:contact@kisanalert.in" style="color:#4caf50;">contact@kisanalert.in</a>
</div>
""", unsafe_allow_html=True)
