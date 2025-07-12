# farmer_price_checker.py

import streamlit as st
import pandas as pd
import requests
import os
from PIL import Image
import base64
from io import BytesIO

# Load your local image (make sure the path is correct)
icon_image = Image.open("logo.png")  # adjust path as needed

# Set the page config with the local image
st.set_page_config(
    page_title="Kisaan Saathi",
    page_icon=icon_image,
    layout="wide"
)

# === Custom CSS with Improved Color Scheme ===
st.markdown("""
<style>
    /* Earth & Soil Tones Scheme - Enhanced */
    :root {
        --primary: #5D4037;       /* Darker Rich Brown */
        --accent: #7CB342;        /* Brighter Olive Green */
        --background: #FFF8E1;    /* Light Wheat */
        --text: #2E7D32;          /* Deep Green */
        --card-bg: #FFFFFF;       /* White cards */
        --button-hover: #689F38;  /* Darker Green for button hover */
    }
    
    /* Main container */
    .main {
        background-color: var(--background);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Header styling with logo */
    .app-header {
        background: linear-gradient(135deg, var(--primary), #4E342E);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        display: flex;
        align-items: center;
    }
    
    .logo-container {
        display: flex;
        align-items: center;
    }
    
    .logo-img {
        height: 50px;
        margin-right: 15px;
    }
    
    /* Cards */
    .custom-card {
        background: var(--card-bg);
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 4px solid var(--accent);
    }
    
    /* Dropdowns */
    .stSelectbox > div > div {
        border: 1px solid var(--primary) !important;
        border-radius: 8px !important;
    }
    
    /* Buttons - Fixed hover color */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary), #6D4C41);
        color: white !important;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #4E342E, var(--primary)) !important;
        color: white !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(94, 53, 22, 0.3);
    }
    
    /* Price input */
    .stNumberInput input {
        border: 1px solid var(--primary) !important;
        border-radius: 8px !important;
    }
    
    /* Results cards */
    .price-card {
        background: var(--card-bg);
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .price-card:hover {
        transform: translateY(-3px);
    }
    
    /* Exploitation indicators */
    .exploitation-high {
        background: #FFEBEE;
        border-left: 4px solid #F44336;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
    }
    
    .exploitation-medium {
        background: #FFF8E1;
        border-left: 4px solid #FFA000;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
    }
    
    .exploitation-low {
        background: #E8F5E9;
        border-left: 4px solid #4CAF50;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
    }
    
    .exploitation-none {
        background: #E3F2FD;
        border-left: 4px solid #2196F3;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
    }
    
    /* Contact section styling */
    .contact-container {
        background-color: #F5F5F5;
        border-radius: 10px;
        padding: 2rem;
        margin-top: 3rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .social-card {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        background: white;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        height: 100%;
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .social-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.1);
    }
    
    .social-icon {
        width: 30px;
        height: 30px;
        margin-bottom: 0.5rem;
    }
    
    .contact-header {
        color: var(--primary);
        border-bottom: 2px solid var(--accent);
        padding-bottom: 0.5rem;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    
    .phone-card {
        display: flex;
        flex-direction: column;
        align-items: center;
        background: white;
        border-radius: 8px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        text-align: center;
    }
    
    .phone-number {
        font-weight: 600;
        color: var(--primary);
        font-size: 1rem;
        margin: 0.5rem 0;
    }
    
    .contact-label {
        font-weight: 600;
        margin-bottom: 0.5rem;
        color: var(--text);
    }
    
    .contact-detail {
        margin: 0;
        color: #555;
        font-size: 0.9rem;
    }
    
    .availability {
        font-size: 0.85rem;
        color: #6c757d;
        margin-top: 1.5rem;
        text-align: center;
    }
    
    .columns-container {
        display: flex;
        justify-content: center;
        gap: 1rem;
        flex-wrap: wrap;
    }
    
    .column-item {
        flex: 1;
        min-width: 180px;
        max-width: 220px;
    }
</style>
""", unsafe_allow_html=True)

# === Support Info Blocks ===
support_info = """
As per the calculations, there is a low chance that you're being exploited. Still, if you have any concerns, you may look at the following steps:

✅ Recommended Actions:
- Approach other buyers or reputed aartis who offer better prices.
- Document everything: Keep records of mandi slips, price offers, and buyer details.
- Visit the nearest APMC office to file a complaint or raise concerns.
- If you believe fraud has occurred, you may initiate legal action at your local police station or magistrate’s office.

🌾 Check MSP (Minimum Support Price):
📎 [Vikaspedia MSP Portal](https://agriculture.vikaspedia.in/viewcontent/agriculture/market-information/minimum-support-price?lgn=en)

📞 Helpline Numbers:
- Kisan Call Centre: 1800-180-1551
- PM-KISAN Helpdesk: 011-24300606

📋 Popular Government Schemes for Farmers:
1. PM-KISAN – This scheme gives you ₹6000 per year directly into their bank account. The money is sent in 3 equal installments of ₹2000 every 4 months. It helps cover basic farming expenses: [pmkisan.gov.in](https://pmkisan.gov.in)
2. PMFBY (Crop Insurance) – This is a crop insurance scheme that protects you if your crops get damaged due to floods, droughts, or other natural disasters. You pay a small premium, and the government pays the rest. If your crop fails, you get compensation.: [pmfby.gov.in](https://pmfby.gov.in)
3. e-NAM – e-NAM is an online platform where you can sell your crops to buyers across India. It increases competition, so you get better prices. It connects many mandis in one place online.: [enam.gov.in](https://enam.gov.in/web/)
4. Soil Health Card – This gives you a free report about your soil’s health — like what nutrients it has or lacks. Based on the report, you’ll know what kind of fertilizer to use. This helps grow better crops and save money.: [soilhealth.dac.gov.in](https://soilhealth.dac.gov.in)
5. Agri Infra Fund – This scheme gives you loans at low interest to build things like warehouses, cold storages, or packhouses. It helps store your crops safely and sell them later when prices are better.: [agriinfra.dac.gov.in](https://agriinfra.dac.gov.in)
"""

support_info_farmer = """
🔍 As per the calculations, there is a chance that you're being exploited. You are suggested to look at following steps:

✅ Recommended Actions:
- Approach other buyers or reputed aartis who offer better prices.
- Document everything: Keep records of mandi slips, price offers, and buyer details.
- Visit the nearest APMC office to file a complaint or raise concerns.
- If you believe fraud has occurred, you may initiate legal action at your local police station or magistrate’s office.

🌾 Check MSP (Minimum Support Price):
📎 [Vikaspedia MSP Portal](https://agriculture.vikaspedia.in/viewcontent/agriculture/market-information/minimum-support-price?lgn=en)

📞 Helpline Numbers:
- Kisan Call Centre: 1800-180-1551
- PM-KISAN Helpdesk: 011-24300606

📋 Popular Government Schemes for Farmers:
1. PM-KISAN – This scheme gives you ₹6000 per year directly into their bank account. The money is sent in 3 equal installments of ₹2000 every 4 months. It helps cover basic farming expenses: [pmkisan.gov.in](https://pmkisan.gov.in)
2. PMFBY (Crop Insurance) – This is a crop insurance scheme that protects you if your crops get damaged due to floods, droughts, or other natural disasters. You pay a small premium, and the government pays the rest. If your crop fails, you get compensation.: [pmfby.gov.in](https://pmfby.gov.in)
3. e-NAM – e-NAM is an online platform where you can sell your crops to buyers across India. It increases competition, so you get better prices. It connects many mandis in one place online.: [enam.gov.in](https://enam.gov.in/web/)
4. Soil Health Card – This gives you a free report about your soil’s health — like what nutrients it has or lacks. Based on the report, you’ll know what kind of fertilizer to use. This helps grow better crops and save money.: [soilhealth.dac.gov.in](https://soilhealth.dac.gov.in)
5. Agri Infra Fund – This scheme gives you loans at low interest to build things like warehouses, cold storages, or packhouses. It helps store your crops safely and sell them later when prices are better.: [agriinfra.dac.gov.in](https://agriinfra.dac.gov.in)
"""

support_info_bsdk = """
However, you can look at the following information:

✅ Recommended Actions:
- Approach other buyers or reputed aartis who offer better prices.
- Document everything: Keep records of mandi slips, price offers, and buyer details.
- Visit the nearest APMC office to file a complaint or raise concerns.
- If you believe fraud has occurred, you may initiate legal action at your local police station or magistrate's office.

🌾 Check MSP (Minimum Support Price):
📎 [Vikaspedia MSP Portal](https://agriculture.vikaspedia.in/viewcontent/agriculture/market-information/minimum-support-price?lgn=en)

📞 Helpline Numbers:
- Kisan Call Centre: 1800-180-1551
- PM-KISAN Helpdesk: 011-24300606

📋 Popular Government Schemes for Farmers:
1. PM-KISAN – This scheme gives you ₹6000 per year directly into their bank account. The money is sent in 3 equal installments of ₹2000 every 4 months. It helps cover basic farming expenses: [pmkisan.gov.in](https://pmkisan.gov.in)
2. PMFBY (Crop Insurance) – This is a crop insurance scheme that protects you if your crops get damaged due to floods, droughts, or other natural disasters. You pay a small premium, and the government pays the rest. If your crop fails, you get compensation.: [pmfby.gov.in](https://pmfby.gov.in)
3. e-NAM – e-NAM is an online platform where you can sell your crops to buyers across India. It increases competition, so you get better prices. It connects many mandis in one place online.: [enam.gov.in](https://enam.gov.in/web/)
4. Soil Health Card – This gives you a free report about your soil's health — like what nutrients it has or lacks. Based on the report, you'll know what kind of fertilizer to use. This helps grow better crops and save money.: [soilhealth.dac.gov.in](https://soilhealth.dac.gov.in)
5. Agri Infra Fund – This scheme gives you loans at low interest to build things like warehouses, cold storages, or packhouses. It helps store your crops safely and sell them later when prices are better.: [agriinfra.dac.gov.in](https://agriinfra.dac.gov.in)
"""

# === Logo Handling ===
def get_image_base64(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except:
        return None

logo_base64 = get_image_base64("logo.png")

# Load and encode logo image as Base64
def load_logo_base64(path):
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        st.error(f"❌ Logo image not found at: {path}")
        return None

# === Load logo ===
logo_base64 = load_logo_base64("logo.png")  # ✅ Adjust path if needed

# === App Header ===
if logo_base64:
    st.markdown(f"""
    <div style="
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 15px 25px;
        background-color: #5D4037;  /* Earth & Soil Primary */
        border-radius: 12px;
        margin-bottom: 30px;  /* 👈 Space after header */
    ">
        <img src="data:image/png;base64,{logo_base64}" alt="Logo" style="height: 50px;">
        <h1 style="color: white; margin: 0;">Kisaan Saathi</h1>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div style="
        background-color: #5D4037;
        padding: 15px 25px;
        border-radius: 12px;
        margin-bottom: 30px;
    ">
        <h1 style="color: white; margin: 0;">Kisaan Saathi</h1>
    </div>
    """, unsafe_allow_html=True)



# === Main App Functionality ===
FALLBACK_CSV_PATH = "mandi_prices.csv"

@st.cache_data
def load_fallback_csv():
    if os.path.exists(FALLBACK_CSV_PATH):
        df = pd.read_csv(FALLBACK_CSV_PATH)
        return clean_columns(df)
    else:
        st.error(f"")
        return pd.DataFrame()

def clean_columns(df):
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace('x0020', '_', regex=False)
        .str.replace(' ', '_')
        .str.replace(r'_+', '_', regex=True)
    )
    return df

csv_df = load_fallback_csv()

if not csv_df.empty:

    # === Dropdown helpers ===
    def get_unique(col, df=csv_df, filters=None):
        if filters:
            for key, val in filters.items():
                df = df[df[key] == val]
        return sorted(df[col].dropna().unique().tolist())

    # === Input Section ===
    with st.container():
        st.markdown("""
        <div class="custom-card">
            <h3 style="color: var(--primary); margin-top:0;">Location & Crop Details</h3>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            state = st.selectbox("State:", get_unique("state"))
            district = st.selectbox("District:", get_unique("district", filters={"state": state}))
            market = st.selectbox("Market:", get_unique("market", filters={"state": state, "district": district}))
        
        with col2:
            commodity = st.selectbox("Commodity:", get_unique("commodity"))
            variety = st.selectbox("Variety:", get_unique("variety", filters={"commodity": commodity}))
            grade = st.selectbox("Grade:", get_unique("grade", filters={"commodity": commodity, "variety": variety}))
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # === Price Input ===
    with st.container():
        st.markdown("""
        <div class="custom-card">
            <h3 style="color: var(--primary); margin-top:0;">Price Information</h3>
        """, unsafe_allow_html=True)
        
        price_input = st.number_input("Your Price ₹:", min_value=0.0, step=0.5)
        
        st.markdown("</div>", unsafe_allow_html=True)

    # === Submit Button ===
    if st.button("🔍 Get Mandi Price"):
        with st.spinner("Fetching from API..."):
            filters = {
                "state": state,
                "district": district,
                "market": market,
                "commodity": commodity,
                "variety": variety,
                "grade": grade
            }

            def filter_df(df):
                for key, val in filters.items():
                    if key not in df.columns:
                        return pd.DataFrame()
                    df = df[df[key] == val]
                return df

            try:
                response = requests.get(
                    "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070",
                    params={
                        "api-key": "579b464db66ec23bdd000001089af88d80f341a5419926f10f17f9a0",
                        "format": "json",
                        "limit": 200000
                    }
                )
                api_df = pd.DataFrame(response.json().get("records", []))
                api_df = clean_columns(api_df)
            except:
                api_df = pd.DataFrame()

            result = pd.DataFrame()
            source = ""

            if not api_df.empty:
                result = filter_df(api_df)
                if not result.empty:
                    source = "API"

            if result.empty:
                st.warning("🔁 Falling back to local CSV...")
                result = filter_df(csv_df)
                source = "CSV"

            if result.empty:
                st.error("❌ No matching record found.")
                st.markdown(support_info_bsdk, unsafe_allow_html=True)
            else:
                row = result.iloc[0]

                # Display results in styled cards
                st.markdown(f"""
                <div class="custom-card">
                    <h3 style="color: var(--primary); margin-top:0;">📄 Record from {source}</h3>
                    <p style="color: var(--text);">{row.get('state', '')} > {row.get('district', '')} > {row.get('market', '')}</p>
                    <p style="color: var(--text);">{row.get('commodity', '')} ({row.get('variety', '')} - Grade {row.get('grade', '')})</p>
                    {'<p style="color: var(--text);">📅 Date: ' + row['arrival_date'] + '</p>' if 'arrival_date' in row else ''}
                </div>
                """, unsafe_allow_html=True)

                try:
                    min_price = float(row.get("min_price", 0))
                    max_price = float(row.get("max_price", 0))
                    modal_price = float(row.get("modal_price", 0))
                except:
                    min_price = max_price = modal_price = 0.0

                # Price comparison cards
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.markdown(f"""
                    <div class="price-card">
                        <p>Min Price</p>
                        <p style="color: var(--primary); font-weight:600; font-size:1.2rem;">₹{min_price:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f"""
                    <div class="price-card">
                        <p>Max Price</p>
                        <p style="color: var(--primary); font-weight:600; font-size:1.2rem;">₹{max_price:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with col3:
                    st.markdown(f"""
                    <div class="price-card">
                        <p>Modal Price</p>
                        <p style="color: var(--primary); font-weight:600; font-size:1.2rem;">₹{modal_price:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with col4:
                    st.markdown(f"""
                    <div class="price-card" style="background: #f0f7f0;">
                        <p>Your Price</p>
                        <p style="color: var(--text); font-weight:600; font-size:1.2rem;">₹{price_input:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)

                if modal_price > 0 and max_price > min_price:
                    deviation = (modal_price - price_input) / modal_price
                    position = (price_input - min_price) / (max_price - min_price)
                    deviation_score = max(0, deviation)
                    position_score = max(0, min(position, 1))
                    exploitation_coefficient = round((deviation_score + (1 - position_score)) / 2, 2)

                    # Display coefficient with original Hindi text
                    if exploitation_coefficient > 0.75:
                        st.markdown(f"""
                        <div class="exploitation-high">
                            <p>📉 Deviation: {deviation:.2%}</p>
                            <p>📊 Position in Price Band: {position:.2f}</p>
                            <p>⚖ Exploitation Coefficient: {exploitation_coefficient}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.error("🔴 आपका बहुत बुरी तरह से शोषण किया जा रहा है")
                        st.markdown(support_info_farmer, unsafe_allow_html=True)
                    elif exploitation_coefficient > 0.5:
                        st.markdown(f"""
                        <div class="exploitation-medium">
                            <p>📉 Deviation: {deviation:.2%}</p>
                            <p>📊 Position in Price Band: {position:.2f}</p>
                            <p>⚖ Exploitation Coefficient: {exploitation_coefficient}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.warning("🟠 आपका शोषण किया जा रहा है.")
                        st.markdown(support_info_farmer, unsafe_allow_html=True)
                    elif exploitation_coefficient > 0.25:
                        st.markdown(f"""
                        <div class="exploitation-low">
                            <p>📉 Deviation: {deviation:.2%}</p>
                            <p>📊 Position in Price Band: {position:.2f}</p>
                            <p>⚖ Exploitation Coefficient: {exploitation_coefficient}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.info("🟡 शायद से आपका शोषण किया जा रहा है")
                        st.markdown(support_info_farmer, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="exploitation-none">
                            <p>📉 Deviation: {deviation:.2%}</p>
                            <p>📊 Position in Price Band: {position:.2f}</p>
                            <p>⚖ Exploitation Coefficient: {exploitation_coefficient}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.success("✅ निष्पक्ष व्यापार.")
                        st.markdown(support_info, unsafe_allow_html=True)
                else:
                    st.warning("⚠ Cannot calculate exploitation coefficient due to missing price data.")
                    st.markdown(support_info_bsdk, unsafe_allow_html=True)

# === Contact Us Section ===
# === Contact Us Section ===
st.markdown("""
<style>
    .contact-container {
        background-color: #F5F5DC;
        border-radius: 12px;
        padding: 2rem;
        margin-top: 3rem;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.08);
        font-family: 'Segoe UI', sans-serif;
    }
    .social-card {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        background: white;
        border-radius: 10px;
        padding: 1.5rem 1rem;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
        height: 100%;
        text-align: center;
        transition: transform 0.3s ease;
    }
    .social-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 6px 12px rgba(76, 175, 80, 0.2);
    }
    .social-icon {
        width: 50px;
        height: 50px;
        margin-bottom: 0.8rem;
    }
    .contact-header {
        color: #4CAF50;
        border-bottom: 2px solid #4CAF50;
        padding-bottom: 0.5rem;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    .phone-card {
        display: flex;
        flex-direction: column;
        align-items: center;
        background: white;
        border-radius: 10px;
        padding: 1.5rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        text-align: center;
    }
    .phone-number {
        font-weight: 600;
        color: #4CAF50;
        font-size: 1.15rem;
        margin: 0.5rem 0;
    }
    .contact-label {
        font-weight: 600;
        color: #333333;
        margin-bottom: 0.5rem;
    }
    .contact-detail {
        margin: 0;
        color: #555555;
    }
    .availability {
        font-size: 0.9rem;
        color: #666666;
        margin-top: 1.5rem;
        text-align: center;
    }
    .columns-container {
        display: flex;
        justify-content: center;
        gap: 1rem;
        flex-wrap: wrap;
    }
    .column-item {
        flex: 1;
        min-width: 200px;
        max-width: 250px;
    }
</style>
""", unsafe_allow_html=True)


# Load and convert the image to base64
def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Get Base64 string of the image
img_base64 = get_base64_image("logo.png")  # Adjust path

# Create HTML with embedded image
html_code = f"""
<h3 class="contact-header">
    <img src="data:image/png;base64,{img_base64}" alt="icon" style="height:24px; vertical-align:middle; margin-right:8px;">
    Connect With Us
</h3>
"""

# Display in Streamlit
st.markdown(html_code, unsafe_allow_html=True)


cols = st.columns(4)
platforms = [
    {
        "name": "LinkedIn",
        "icon": "https://cdn-icons-png.flaticon.com/512/174/174857.png",
        "handle": "@किसानSaathi",
        "url": "https://www.linkedin.com/company/kisaansaathi/"
    },
    {
        "name": "Twitter/X",
        "icon": "https://cdn-icons-png.flaticon.com/512/733/733579.png",
        "handle": "@kisaansaathi",
        "url": "https://x.com/kisaansaathi"
    },
    {
        "name": "Instagram",
        "icon": "https://cdn-icons-png.flaticon.com/512/2111/2111463.png",
        "handle": "@kisaan_saathi",
        "url": "https://www.instagram.com/kisaan_saathi/"
    },
    {
        "name": "Email",
        "icon": "https://cdn-icons-png.flaticon.com/512/732/732200.png",
        "handle": "support@kisaansaathi.in",
        "url": "mailto:help@kisaansaathi.in"
    }
]

for i, platform in enumerate(platforms):
    with cols[i]:
        st.markdown(f"""
        <div class="social-card">
            <a href="{platform['url']}" target="_blank">
                <img class="social-icon" src="{platform['icon']}" alt="{platform['name']}">
            </a>
            <p class="contact-label">{platform['name']}</p>
            <p class="contact-detail">{platform['handle']}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("""
<div style="margin: 2rem 0;">
    <h4 style="color: #4CAF50; text-align: center;">☎️ Direct Helpline</h4>
    <div class="columns-container" style="margin-top: 1rem;">
        <div class="column-item">
            <div class="phone-card">
                <p class="contact-label">Customer Support</p>
                <p class="phone-number">+91 97111 11151</p>
                <p class="contact-detail">For general queries</p>
            </div>
        </div>
        <div class="column-item">
            <div class="phone-card">
                <p class="contact-label">Technical Support</p>
                <p class="phone-number">+91 98119 15851</p>
                <p class="contact-detail">For app issues</p>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="availability">
    <p><b>🕒 Available:</b> Mon-Sat, 9AM–6PM IST</p>
    <p><b>📧 Response Time:</b> Within 24 hours</p>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
