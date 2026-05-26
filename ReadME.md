# Basit Chatbot Asistan

## Amaç
OpenAI API kullanarak geliştirilen, sistem promptu özelleştirilebilen
basit bir sohbet botu.

## Teknolojiler
- Python
- OpenAI
- python-dotenv
- Streamlit

## Nasıl Çalıştırılır
1. Kütüphaneleri kur:
pip install openai python-dotenv streamlit
2. `.env` dosyası oluştur ve API key'ini ekle:
OPENAI_API_KEY=sk-...
3. Uygulamayı başlat:
streamlit run app.py

## Öğrendiklerim
- OpenAI API ile LLM entegrasyonu
- System, user, assistant rolleri ve prompt mühendisliği
- Context window mantığı — geçmişi kendimiz taşıyoruz
- st.session_state ile Streamlit'te hafıza yönetimi
- .env ile API key güvenliği