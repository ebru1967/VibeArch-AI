import streamlit as st
import google.generativeai as genai
from PIL import Image
import base64
import re

st.set_page_config(page_title="AI Etkinlik Arşivi", page_icon="📸", layout="centered")

st.markdown("""
<style>
    .stButton>button { background-color: #2563EB !important; color: white !important; font-weight: 600 !important; border-radius: 8px !important; }
    .download-btn { display: block; padding: 12px; background-color: #059669; color: white !important; text-align: center; text-decoration: none; border-radius: 8px; font-weight: bold; margin-top: 15px; }
    .stMetric { background-color: #f8fafc; padding: 10px; border-radius: 10px; border: 1px solid #e2e8f0; }
   .social-box { 
    background-color: #f1f5f9; 
    padding: 20px; 
    border-radius: 10px; 
    border-left: 5px solid #64748b; 
    margin-top: 10px; 
    color: #1e293b !important; 
}
    .recommendation-box { background-color: #fffbeb; padding: 15px; border-radius: 10px; border-left: 5px solid #f59e0b; color: #92400e; margin-top: 10px; }
</style>
""", unsafe_allow_html=True)

st.title("📸 AI Etkinlik Arşivi v3.0")
st.sidebar.title("Proje Detayları")
st.sidebar.write(f"**Geliştiren:** Ebru Yaşar")
st.sidebar.write(f"**Bölüm:** Bilgisayar Mühendisliği")
api_key = st.sidebar.text_input("Gemini API Key:", type="password")

uploaded_file = st.file_uploader("Bir etkinlik fotoğrafı seçin...", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, use_column_width=True)
    
    if st.button("🚀 Akıllı Analizi Başlat", type="primary", use_container_width=True):
        if not api_key:
            st.warning("Lütfen sidebar'a bir API anahtarı girin.")
        else:
            try:
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-2.5-flash') 
                
                with st.spinner('Yapay zeka analiz ediyor...'):
                    prompt = """
                    Sen profesyonel bir etkinlik analiz uzmanısın. Bu fotoğrafı analiz et ve tam olarak şu formatta yanıt ver:
                    KATEGORİ: (Tür)
                    ENERJİ: (Sayı)
                    DUYGU: (Kelime)
                    SARKI: (Şarkı - Sanatçı)
                    SOSYAL_MEDYA: (Açıklama ve hashtagler)
                    TAVSİYE: (1 cümlelik tavsiye)
                    """
                    response = model.generate_content([prompt, image])
                    ai_cikti = response.text
                    
                    # Regex ile tertemiz ayıklama
                    kat = re.search(r'KATEGORİ:\s*(.*)', ai_cikti).group(1).strip()
                    enerji = int(re.search(r'ENERJİ:\s*(\d+)', ai_cikti).group(1))
                    duygu = re.search(r'DUYGU:\s*(.*)', ai_cikti).group(1).strip()
                    sarki = re.search(r'SARKI:\s*(.*)', ai_cikti).group(1).strip()
                    sosyal = re.search(r'SOSYAL_MEDYA:\s*(.*)', ai_cikti).group(1).strip()
                    tavsiye = re.search(r'TAVSİYE:\s*(.*)', ai_cikti).group(1).strip()

                    st.markdown(f"### 🏷️ Etkinlik Türü: {kat}")
                    
                    c1, c2, c3 = st.columns(3)
                    c1.metric("🌟 Enerji", f"%{enerji}")
                    c2.metric("🎭 Duygu", duygu)
                    c3.metric("🎧 Vibe", "Eşleşti")
                    
                    st.progress(enerji / 100)

                    st.markdown(f"""<div style="background-color: #1DB954; color: white; padding: 12px; border-radius: 8px; margin-bottom: 10px;">
                        🎵 <b>Şarkı Önerisi:</b> {sarki}</div>""", unsafe_allow_html=True)

                    st.markdown(f"""<div class="recommendation-box">
                        💡 <b>AI Organizatör Tavsiyesi:</b><br>{tavsiye}</div>""", unsafe_allow_html=True)

                    st.markdown("#### 📱 Sosyal Medya Taslağı")
                    st.markdown(f"""<div class="social-box">{sosyal}</div>""", unsafe_allow_html=True)

                    rapor = f"Kategori: {kat}\nEnerji: %{enerji}\nDuygu: {duygu}\nŞarkı: {sarki}\nTavsiye: {tavsiye}\n\nSosyal Medya: {sosyal}"
                    b64 = base64.b64encode(rapor.encode()).decode()
                    href = f'<a href="data:file/txt;base64,{b64}" download="etkinlik_raporu.txt" class="download-btn">📥 Analiz Raporunu İndir (.txt)</a>'
                    st.markdown(href, unsafe_allow_html=True)
                    
            except Exception:
                st.error("Formatlama hatası! Lütfen tekrar deneyin.")