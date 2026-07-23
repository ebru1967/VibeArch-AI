# 📸 AI Etkinlik Arşivi (Vibe & Energy Analyzer)

Bu proje, etkinlik fotoğraflarını yapay zeka ile analiz ederek **duygu durumu, enerji skoru ve o anın ruhuna uygun müzik (Vibe)** öneren, organizatörler için akıllı tavsiyeler üreten bir dijital asistan platformudur.

## 🚀 "Kat Üstüne Kat" (Anlatılanların Ötesinde Neler Var?)
Eğitimde sunulan temel yapıların üzerine, bir bilgisayar mühendisi vizyonuyla şu fark yaratan katmanları ekledim:

1. 🌟 **Vibe Scoring (Enerji Analizi):** Fotoğraftaki kompozisyonu analiz ederek %10-100 arası bir "Etkinlik Enerji Skoru" hesaplayan özel bir algoritma kurguladım.
2. 🎧 **Müzik Küratörlüğü:** AI modelini bir müzik uzmanı gibi konumlandırarak, anın atmosferine (vibe) en uygun şarkı ve sanatçı eşleştirmesini sağladım.
3. 💡 **Akıllı Organizatör Tavsiyesi:** Sisteme sadece "ne gördüğünü" değil, organizasyonun kalitesini artırmak için "ne yapılması gerektiğini" söyleyen bir danışman katmanı ekledim.
4. 📥 **Dijital Raporlama (Export):** Analiz sonuçlarını sadece ekranda bırakmayıp, kullanıcıların tek tıkla cihazlarına `.txt` formatında indirebilmesini sağlayan bir fonksiyon entegre ettim.
5. 🎨 **Dinamik UI/UX:** Streamlit üzerinde Custom CSS kullanarak, analiz sonuçlarını profesyonel bir "Dashboard" (gösterge paneli) yapısında sundum.

## 🛠️ Teknik Altyapı
* **AI Engine:** Google Gemini 2.5 Flash
* **Framework:** Streamlit (Python)
* **Veri İşleme:** Regex (Pattern Matching), PIL (Image Processing)
* **Deployment:** Streamlit Cloud

## 📖 Nasıl Kullanılır?
1. Kendi [Google AI Studio](https://aistudio.google.com/) üzerinden aldığınız Gemini API Key'inizi sidebar (yan menü) üzerinden girin.
2. Bir etkinlik fotoğrafı yükleyin.
3. 'Akıllı Analizi Başlat' butonuna basarak yapay zekanın raporu hazırlamasını bekleyin!