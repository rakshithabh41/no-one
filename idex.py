import streamlit as st
import pandas as pd
import requests
import xml.etree.ElementTree as ET

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="iDEX News Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
body {background-color: #f4f6fb;}
.title {font-size: 42px; font-weight: 800; text-align: center; color: #1c2b4a;}
.subtitle {font-size: 18px; text-align: center; color: #555;}
.card {
    background: white;
    padding: 18px;
    border-radius: 15px;
    box-shadow: 0 6px 16px rgba(0,0,0,0.08);
    margin-bottom: 16px;
}
.footer {
    text-align: center;
    color: gray;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<div class='title'>iDEX – Innovations for Defence Excellence</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Live Defence Innovation News Dashboard</div>", unsafe_allow_html=True)
st.markdown("---")

# ---------------- LOGOS (UPDATED) ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.image(
        "https://images.seeklogo.com/logo-png/25/3/government-of-india-logo-png_seeklogo-254007.png",
        width=150
    )

with col2:
    st.image(
        "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj6zp9x4-u0lb-czG-9bXNYp5-4IUF_42RwRHYzEecqoM1wBg-Ao-w8hjuRMr4IMWVdCU8bWzkW5ldK79pbsqW2yubFLfeiXkY8by5X7Sa-GD33oRm-FLNNFgHMkmLDFZAPxcgVq0VKAg4/w640-h164/iDEX-Final-Logo-03.jpg",
        width=260
    )

with col3:
    st.image(
        "https://images.seeklogo.com/logo-png/40/1/the-karnataka-government-kannada-logo-png_seeklogo-407164.png",
        width=150
    )

st.markdown("---")

# ---------------- FETCH NEWS ----------------
@st.cache_data
def fetch_idex_news():
    rss_url = "https://news.google.com/rss/search?q=iDEX+India+defence&hl=en-IN&gl=IN&ceid=IN:en"
    response = requests.get(rss_url)
    root = ET.fromstring(response.content)

    news = []
    for item in root.findall(".//item"):
        news.append({
            "Title": item.find("title").text,
            "Date": item.find("pubDate").text,
            "Link": item.find("link").text
        })

    return pd.DataFrame(news)

# ---------------- NEWS SECTION ----------------
st.subheader("📰 All iDEX Related News")

news_df = fetch_idex_news()

for _, row in news_df.iterrows():
    st.markdown(f"""
    <div class="card">
        <h4>{row['Title']}</h4>
        <p><b>Date:</b> {row['Date']}</p>
        <a href="{row['Link']}" target="_blank">Read full article</a>
    </div>
    """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
© 2026 | iDEX News Dashboard <br>
Python • Streamlit • Google News RSS
</div>
""", unsafe_allow_html=True)
