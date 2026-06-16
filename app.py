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
जैसा कि गणनाओं के अनुसार दिखता है, **आपके शोषित होने की संभावना कम है**। फिर भी, **यदि आपको कोई चिंता है**, तो आप **निम्नलिखित कदम** उठा सकते हैं:

✅ **सुझावित कदम**:

- अन्य खरीदारों या प्रतिष्ठित आढ़तियों से संपर्क करें जो बेहतर दाम देते हों।

- सब कुछ दस्तावेज़ करें: मंडी स्लिप्स, मूल्य प्रस्ताव और खरीदारों का विवरण सुरक्षित रखें।

- नज़दीकी APMC कार्यालय जाएँ और शिकायत या चिंता दर्ज कराएँ।

- यदि आपको लगता है कि आपके साथ धोखा हुआ है, तो अपने स्थानीय पुलिस स्टेशन या मजिस्ट्रेट के पास कानूनी कार्रवाई शुरू कर सकते हैं।

🌾 **MSP (न्यूनतम समर्थन मूल्य) जाँचें**:  
📎 [Vikaspedia MSP Portal](https://en.vikaspedia.in/viewcontent/agriculture/market-information/minimum-support-price)

📞 **हेल्पलाइन नंबर**:

**किसान कॉल सेंटर**: 1800-180-1551  
**PM-KISAN हेल्पडेस्क**: 011-24300606

📋 किसानों के लिए सरकारी योजनाएँ:

**1. PM-KISAN** – यह योजना किसानों के बैंक खाते में सीधे ₹6000 प्रति वर्ष देती है। यह राशि 4 महीने में ₹2000 की तीन बराबर किस्तों में भेजी जाती है। इससे बुनियादी खेती खर्चों में मदद मिलती है: [pmkisan.gov.in](https://pmkisan.gov.in)

**2. PMFBY (फसल बीमा)** – यह फसल बीमा योजना है जो बाढ़, सूखा या अन्य प्राकृतिक आपदाओं से फसल के नुकसान की स्थिति में सुरक्षा देती है। किसान थोड़ा प्रीमियम देते हैं और बाकी सरकार देती है। फसल खराब होने पर मुआवजा मिलता है: [pmfby.gov.in](https://pmfby.gov.in)

**3. e-NAM** – e-NAM एक ऑनलाइन प्लेटफॉर्म है जहाँ आप अपनी फसल पूरे भारत के खरीदारों को बेच सकते हैं। इससे प्रतिस्पर्धा बढ़ती है और बेहतर दाम मिलते हैं। यह कई मंडियों को एक जगह जोड़ता है: [enam.gov.in](https://enam.gov.in)

**4. सॉयल हेल्थ कार्ड** – यह आपके खेत की मिट्टी की सेहत की रिपोर्ट मुफ्त देता है — जैसे कौन से पोषक तत्व मौजूद या कम हैं। इस रिपोर्ट के आधार पर सही उर्वरक का चयन कर सकते हैं, जिससे फसल बेहतर होती है और पैसे की बचत होती है: [soilhealth.dac.gov.in](https://soilhealth.dac.gov.in)

**5. एग्री इंफ्रा फंड** – इस योजना के तहत आप वेयरहाउस, कोल्ड स्टोरेज या पैकहाउस बनाने के लिए कम ब्याज दर पर ऋण ले सकते हैं। इससे आप अपनी फसल सुरक्षित रखकर बेहतर दाम मिलने पर बेच सकते हैं: [agriinfra.dac.gov.in](https://agriinfra.dac.gov.in)
"""


support_info_farmer = """
🔍 गणनाओं के अनुसार, ऐसा हो सकता है कि **आपके साथ धोखा हो रहा है**। कृपया **निम्नलिखित कदम** अपनाएँ:

✅ **सुझावित कदम**:

- अन्य खरीदारों या प्रतिष्ठित आढ़तियों से संपर्क करें जो बेहतर दाम दे सकें।

- हर चीज़ का रिकॉर्ड रखें: मंडी की पर्चियां, मूल्य प्रस्ताव और खरीदारों की जानकारी संभालकर रखें।

- नज़दीकी APMC कार्यालय जाएँ और वहाँ शिकायत या अपनी समस्या दर्ज कराएँ।

- अगर आपको लगता है कि धोखाधड़ी हुई है, तो अपने स्थानीय पुलिस थाने या मजिस्ट्रेट कार्यालय में कानूनी कार्रवाई शुरू कर सकते हैं।

🌾 **MSP (न्यूनतम समर्थन मूल्य) देखें**:  
📎 [Vikaspedia MSP Portal](https://en.vikaspedia.in/viewcontent/agriculture/market-information/minimum-support-price)

📞 **हेल्पलाइन नंबर**:

**किसान कॉल सेंटर**: 1800-180-1551  
**PM-KISAN हेल्पडेस्क**: 011-24300606

📋 **किसानों के लिए सरकारी योजनाएँ**:

1. **PM-KISAN** – इस योजना में हर साल सीधे आपके बैंक खाते में ₹6000 दिए जाते हैं। यह राशि 4 महीने में ₹2000 की तीन बराबर किस्तों में भेजी जाती है, जिससे बुनियादी खेती खर्चों में मदद मिलती है: [pmkisan.gov.in](https://pmkisan.gov.in)

2. **PMFBY (फसल बीमा)** – यह योजना बाढ़, सूखा या अन्य प्राकृतिक आपदाओं से फसल के नुकसान पर सुरक्षा देती है। किसान थोड़ा प्रीमियम देते हैं और बाकी सरकार देती है। फसल खराब होने पर मुआवजा मिलता है: [pmfby.gov.in](https://pmfby.gov.in)

3. **e-NAM** – यह एक ऑनलाइन प्लेटफॉर्म है जहाँ आप अपनी फसल देशभर के खरीदारों को बेच सकते हैं। इससे प्रतिस्पर्धा बढ़ती है और दाम भी बेहतर मिलते हैं। यह कई मंडियों को एक साथ जोड़ता है: [enam.gov.in](https://enam.gov.in)

4. **सॉयल हेल्थ कार्ड** – यह आपके खेत की मिट्टी की रिपोर्ट मुफ्त देता है – जैसे मिट्टी में कौन से पोषक तत्व कम हैं। इससे आप सही उर्वरक चुन सकते हैं, फसल बेहतर होगी और पैसा भी बचेगा: [soilhealth.dac.gov.in](https://soilhealth.dac.gov.in)

5. **एग्री इन्फ्रा फंड** – इसके तहत कम ब्याज पर ऋण मिलता है, जिससे गोदाम, कोल्ड स्टोरेज या पैकहाउस बनाए जा सकते हैं। इससे फसल को सुरक्षित रखकर अच्छे दाम पर बेचा जा सकता है: [agriinfra.dac.gov.in](https://agriinfra.dac.gov.in)
"""

support_info_bsdk = """
यहाँ कुछ **महत्वपूर्ण जानकारी** देख सकते हैं:

✅ **अनुशंसित कदम**:

- अन्य खरीदारों या प्रतिष्ठित आढ़तियों से संपर्क करें, जो बेहतर दाम दे सकते हैं।

- हर चीज़ का रिकॉर्ड रखें: मंडी स्लिप्स, मूल्य प्रस्ताव और खरीदार की जानकारी सुरक्षित रखें।

- नज़दीकी APMC कार्यालय जाकर शिकायत दर्ज करें या अपनी समस्या साझा करें।

- अगर आपको लगता है कि धोखाधड़ी हुई है, तो अपने स्थानीय पुलिस स्टेशन या मजिस्ट्रेट कार्यालय में कानूनी कार्रवाई शुरू करें।

🌾 **MSP (न्यूनतम समर्थन मूल्य) देखें**:  
📎 [Vikaspedia MSP Portal](https://en.vikaspedia.in/viewcontent/agriculture/market-information/minimum-support-price)

📞 **हेल्पलाइन नंबर**:

**किसान कॉल सेंटर**: 1800-180-1551  
**PM-KISAN हेल्पडेस्क**: 011-24300606

📋 **किसानों के लिए सरकारी योजनाएँ:**

**1. PM-KISAN** – इस योजना के तहत हर साल सीधे आपके बैंक खाते में ₹6000 मिलते हैं। यह रकम 4 महीने में ₹2000 की 3 बराबर किस्तों में आती है, जिससे खेती के बुनियादी खर्चों में मदद मिलती है: [pmkisan.gov.in](https://pmkisan.gov.in)

**2. PMFBY (फसल बीमा)** – यह योजना बाढ़, सूखा या प्राकृतिक आपदाओं से फसल के नुकसान पर सुरक्षा देती है। इसमें किसान थोड़ा प्रीमियम देते हैं, बाकी सरकार देती है। फसल खराब होने पर मुआवजा मिलता है: [pmfby.gov.in](https://pmfby.gov.in)

**3. e-NAM** – यह एक ऑनलाइन प्लेटफ़ॉर्म है जहाँ आप देशभर के खरीदारों को अपनी फसल बेच सकते हैं। इससे प्रतियोगिता बढ़ती है और बेहतर दाम मिलते हैं। यह कई मंडियों को एक साथ जोड़ता है: [enam.gov.in](https://enam.gov.in)

**4. सॉयल हेल्थ कार्ड** – यह मिट्टी की सेहत की मुफ्त रिपोर्ट देता है — जैसे इसमें कौन से पोषक तत्व कम हैं। इस आधार पर सही उर्वरक चुन सकते हैं, जिससे फसल अच्छी होगी और खर्च भी कम होगा: [soilhealth.dac.gov.in](https://soilhealth.dac.gov.in)

**5. एग्री इन्फ्रा फंड** – इसके तहत कम ब्याज पर ऋण मिलता है, जिससे गोदाम, कोल्ड स्टोरेज या पैकहाउस बना सकते हैं। इससे फसल सुरक्षित रखकर अच्छे दाम मिलने पर बेच सकते हैं: [agriinfra.dac.gov.in](https://agriinfra.dac.gov.in)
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

# === ABOUT US SECTION ===
st.markdown("""
<style>
.about-container {
    display: flex;
    flex-wrap: wrap;
    background-color: #FFF8E1;
    border-radius: 12px;
    padding: 2rem;
    margin-bottom: 2rem;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    align-items: center;
    justify-content: center;
    gap: 2rem;
}
.about-left {
    flex: 1;
    min-width: 200px;
    text-align: center;
}
.about-left img {
    max-width: 320px;
    width: 100%;
    height: auto;
    border: 3px solid #5D4037;
    border-radius: 12px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
}

.about-right {
    flex: 2;
    min-width: 300px;
}
.about-right h2 {
    color: #5D4037;
    margin-bottom: 1rem;
}
.about-right p {
    color: #4E342E;
    font-size: 1.1rem;
    line-height: 1.6;
}

.about-description {
    background-color: #FFFFFF;
    padding: 2rem;
    border-radius: 12px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.07);
    margin-bottom: 2.5rem;
    text-align: center;
}
.about-description h3 {
    color: #2E7D32;
    margin-bottom: 1rem;
}
.about-description p {
    font-size: 1.1rem;
    color: #555;
    line-height: 1.7;
    max-width: 800px;
    margin: 0 auto;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    """
    <div style="
        color: red;
        font-size: 36px;
        font-weight: bold;
        text-align: center;
        padding: 20px;
        border: 3px solid red;
        border-radius: 10px;
        background-color: #fff0f0;
    ">
        DISCLAIMER:<br>
        Vivaan Kandhari and Agastya Jain are the only founders of किसानSaathi.<br>
        Any other claims are false. If observed, kindly report to
        9711111151 or 9811915851.
    </div>
    """,
    unsafe_allow_html=True
)


# Top About Section with Logo and Heading
st.markdown(f"""
<div class="about-container">
    <div class="about-left">
        <img src="data:image/png;base64,{logo_base64}" alt="Kisaan Saathi Logo">
    </div>
    <div class="about-right">
        <h2>🌾 About Us / हमारे बारे में  🌾</h2>
        <p>
           <b>किसानSaathi</b> एक सामाजिक संस्था है, जिसका लक्ष्य है भारत के किसानों को सशक्त बनाना और मंडियों में शोषण से बचाना। हम मानते हैं कि हर किसान को उसकी मेहनत का उचित दाम मिलना चाहिए।

<b>हमारी पहल के माध्यम से किसान आसानी से मंडी के दाम, न्यूनतम समर्थन मूल्य (MSP) और अन्य महत्वपूर्ण जानकारी जान सकते हैं </b>, ताकि वे बेहतर निर्णय ले सकें। इसके साथ-साथ हम किसानों को सरकारी योजनाओं, बीमा और तकनीकी सहायता की भी जानकारी देते हैं।

<b>हमारा उद्देश्य सिर्फ जानकारी देना नहीं, बल्कि किसानों को एक मज़बूत साथी बनकर उनका आत्मविश्वास बढ़ाना है </b>, ताकि वे किसी भी मुश्किल का सामना कर सकें और अपने हक के लिए आवाज़ उठा सकें।किसानSaathi पर हमें गर्व है कि हम देश के लाखों किसानों के साथ जुड़कर एक ईमानदार, पारदर्शी और आत्मनिर्भर कृषि व्यवस्था की ओर कदम बढ़ा रहे हैं।

क्योंकि हम मानते हैं - <b>जब किसान मज़बूत होगा, तभी देश भी मज़बूत होगा। 🌱</b>
        </p>
    </div>
</div>
""", unsafe_allow_html=True)

# Heading and center-aligned text
st.markdown("""
<div style="text-align: center; max-width: 800px; margin: auto;">
    <h3>🌾 About the Programme / हमारे ऐप के बारे में</h3>
    <p>
       <b>किसानSaathi एक ऐसा डिजिटल ऐप है जो किसानों को मंडी में फसलों की सही कीमत जानने, अपनी कीमत की तुलना करने और संभावित शोषण की पहचान करने में मदद करता है। </b> हमारा मकसद किसानों को सशक्त बनाना है, ताकि वे सही जानकारी के आधार पर अपने उत्पाद बेच सकें और अच्छा दाम प्राप्त कर सकें।
    </p>
    <p><b>✅ इस ऐप के ज़रिए किसान:</b></p>

</div>
""", unsafe_allow_html=True)

# Bullet list (left-aligned)
st.markdown("""
<div style="text-align: left; max-width: 800px; margin: auto;">
    <ul>
        <li>अपनी फसल का राज्य, ज़िला, मंडी, किस्म और ग्रेड चुनकर ताज़ा मंडी भाव देख सकते हैं।</li>
        <li>अपना बेचा हुआ दाम डालकर, मॉडल प्राइस और मार्केट रेंज से तुलना कर सकते हैं।</li>
        <li>सिस्टम उन्हें बताएगा कि उनकी कीमत औसत कीमत से कितनी अलग है और क्या कहीं शोषण हो रहा है।</li>
        <li>अगर शोषण की आशंका हो, तो किसान को सुझाए गए कदम, सरकारी हेल्पलाइन और योजनाओं की जानकारी मिलती है।</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# Final paragraph (center-aligned again)
st.markdown("""
<div style="text-align: center; max-width: 800px; margin: auto;">
    <p>
        <b>📊 हमारा उद्देश्य सिर्फ़ डेटा देना नहीं, बल्कि किसानों को सटीक और सरल तरीके से अपनी स्थिति समझने में मदद करना है, ताकि वे मंडी में मजबूत होकर सौदा कर सकें। </b>
    </p>
    <p>
        🌱 इसके अलावा, किसानSaathi किसानों को MSP चेक करने, सरकारी स्कीम्स के लिंक, हेल्पलाइन नंबर और अन्य सहायताएँ भी एक ही जगह पर उपलब्ध कराता है।
    </p>
</div>
""", unsafe_allow_html=True)




# === App Header ===
if logo_base64:
    st.markdown(f"""
    <div style="
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
        padding: 15px 25px;
        background-color: #5D4037;  /* Earth & Soil Primary */
        border-radius: 12px;
        margin-bottom: 30px;  /* 👈 Space after header */
    ">
        <h1 style="color: white; margin: 0;">किसान Saathi</h1>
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
        <h1 style="color: white; margin: 0;">किसान Saathi</h1>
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
        <div class="custom-card" style="text-align: center;">
            <h3 style="color: var(--primary); margin-top:0; ">📍 Location & Crop Details (स्थान और फ़सल की जानकारी)</h3>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            state = st.selectbox("State (राज्य):", get_unique("state"))
            district = st.selectbox("District (ज़िला):", get_unique("district", filters={"state": state}))
            market = st.selectbox("Select Market / मंडी चुनें:", get_unique("market", filters={"state": state, "district": district}))
        
        with col2:
            commodity = st.selectbox("Select Commodity / फ़सल चुनें:", get_unique("commodity"))
            variety = st.selectbox("Select Variety / किस्म चुनें:", get_unique("variety", filters={"commodity": commodity}))
            grade = st.selectbox("Select Grade / ग्रेड चुनें:", get_unique("grade", filters={"commodity": commodity, "variety": variety}))
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # === Price Input ===
    with st.container():
        st.markdown("""
        <div class="custom-card" style="text-align: center;">
            <h3 style="color: var(--primary); margin-top:0;">Price Information / कीमत की जानकारी</h3>
        """, unsafe_allow_html=True)
        
        price_input = st.number_input("कृपया अपना मूल्य (₹ प्रति किलो) दर्ज करें / Please enter your (per KG) price ₹:", min_value=0.0, step=0.5)
        st.markdown("</div>", unsafe_allow_html=True)

    # === Submit Button ===
    if st.button("🔍 मंडी भाव देखें"):
        with st.spinner("Loading...."):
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
                st.warning("**🔁 कल के मंडी भाव देख रहे हैं… कृपया प्रतीक्षा करें…**")
                result = filter_df(csv_df)
                source = "CSV"

            if result.empty:
                st.error("❌ **माफ़ कीजिए, इस समय आपके चुने हुए मंडी जानकारी का रिकॉर्ड नहीं है**")
                st.markdown(support_info_bsdk, unsafe_allow_html=True)
            else:
                row = result.iloc[0]

                # Display results in styled cards
                st.markdown(f"""
                <div class="custom-card">
                    <h3 style="color: var(--primary); margin-top:0;">📄 रिकॉर्ड मिल गया:</h3>
                    <p style="color: var(--text);">{row.get('state', '')} > {row.get('district', '')} > {row.get('market', '')}</p>
                    <p style="color: var(--text);">{row.get('commodity', '')} ({row.get('variety', '')} - Grade (ग्रेड): {row.get('grade', '')})</p>
                    {'<p style="color: var(--text);">📅 तिथि (Date): ' + row['arrival_date'] + '</p>' if 'arrival_date' in row else ''}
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
                        <p> <b>सबसे कम भाव (प्रति किलो) </b></p>
                        <p style="color: var(--primary); font-weight:600; font-size:1.2rem;">₹{min_price/100:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    st.markdown(f"""
                    <div class="price-card">
                        <p><b>अधिकतम मूल्य (प्रति किलो)</b></p>
                        <p style="color: var(--primary); font-weight:600; font-size:1.2rem;">₹{max_price/100:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with col3:
                    st.markdown(f"""
                    <div class="price-card">
                        <p> <b>मॉडल प्राइस (प्रति किलो)</b> [ यह वह औसत भाव है जिस पर उस दिन ज़्यादातर किसानों की फसल बिकी होती है। इससे किसान को पता चलता है कि उस दिन मंडी में फसल का मुख्य या सामान्य रेट क्या था। ]</p>
                        <p style="color: var(--primary); font-weight:600; font-size:1.2rem;">₹{modal_price/100:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with col4:
                    st.markdown(f"""
                    <div class="price-card" style="background: #f0f7f0;">
                        <p><b>आपका मूल्य</b></p>
                        <p style="color: var(--text); font-weight:600; font-size:1.2rem;">₹{price_input:.2f}</p>
                    </div>
                    """, unsafe_allow_html=True)

                if modal_price/100 > 0 and max_price/100 > min_price/100:
                    deviation = ((modal_price/100) - price_input) / (modal_price/100)
                    position = (price_input - (min_price/100)) / ((max_price/100) - (min_price/100))
                    deviation_score = max(0, deviation)
                    position_score = max(0, min(position, 1))
                    exploitation_coefficient = round((deviation_score + (1 - position_score)) / 2, 2)

                    # Display coefficient with original Hindi text
                    if exploitation_coefficient > 0.75:
                        st.markdown(f"""
                        <div class="exploitation-high">
                            <p>📉 आपका दिया गया मूल्य मॉडल प्राइस से इस प्रतिशत से भिन्न है: {deviation:.2%}</p>
                            <p>📊 आपके दिए गए मुल्य का मूल्य सीमा में स्थान: {position:.2f}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.error("🔴 **आपका बहुत बुरी तरह से शोषण किया जा रहा है**")
                        st.markdown(support_info_farmer, unsafe_allow_html=True)
                    elif exploitation_coefficient > 0.5:
                        st.markdown(f"""
                        <div class="exploitation-medium">
                            <p>📉 आपका दिया गया मूल्य मॉडल प्राइस से <b>इस प्रतिशत से भिन्न है </b>: {deviation:.2%}</p>
                            <p>📊 आपके दिए गए मुल्य का <b>मूल्य सीमा में स्थान</b>: {position:.2f}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.warning("🟠 **आपका शोषण किया जा रहा है**")
                        st.markdown(support_info_farmer, unsafe_allow_html=True)
                    elif exploitation_coefficient > 0.25:
                        st.markdown(f"""
                        <div class="exploitation-low">
                            <p>📉 आपका दिया गया मूल्य मॉडल प्राइस से <b>इस प्रतिशत से भिन्न है</b>: {deviation:.2%}</p>
                            <p>📊 आपके दिए गए मुल्य का <b>मूल्य सीमा में स्थान</b>: {position:.2f}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.info("🟡 **शायद से आपका शोषण किया जा रहा है**")
                        st.markdown(support_info_farmer, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="exploitation-none">
                            <p>📉 आपका दिया गया मूल्य मॉडल प्राइस से <b>इस प्रतिशत से भिन्न है</b>: {deviation:.2%}</p>
                            <p>📊 आपके दिए गए मुल्य का <b>मूल्य सीमा में स्थान</b>: {position:.2f}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        st.success("✅ **निष्पक्ष व्यापार**")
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
    हमसे जुड़ें / Connect With Us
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
        "handle": "office@kisaansaathi.org",
        "url": "mailto:office@kisaansaathi.org"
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
    <h4 style="color: #4CAF50; text-align: center;">☎️ प्रत्यक्ष हेल्पलाइन / Direct Helpline</h4>
    <div class="columns-container" style="margin-top: 1rem;">
        <div class="column-item">
            <div class="phone-card">
                <p class="contact-label">आपकी सहायता के लिए / Customer Support</p>
                <p class="phone-number">+91 97111 11151</p>
                <p class="contact-detail">सामान्य पूछताछ के लिए / For general queries</p>
            </div>
        </div>
        <div class="column-item">
            <div class="phone-card">
                <p class="contact-label">अगर ऐप काम ना कर रहा हो / Technical Support</p>
                <p class="phone-number">+91 98119 15851</p>
                <p class="contact-detail">ऐप से संबंधित सहायता के लिए / For app issues</p>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="availability">
    <p><b>🕒 हमारी सेवा का समय / Availability:</b>प्रति दिन, सुबह के नौ बजे से रात के दस बजे तक / Daily, 9:00 AM – 10:00 PM IST</p>
    <p><b>📧 प्रतिक्रिया समय / Response Time:</b>चौबीस घंटे के भीतर / Within 24 hours</p>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
