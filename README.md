# 🧠 FocusFlow AI - Akıllı Çalışma Asistanı

Bu proje, Apple Silicon mimarisi üzerinde yerel yapay zeka (LLM) kullanarak öğrencilere çalışma motivasyonu ve analizi sağlamak amacıyla geliştirilmiştir.

## ✨ Özellikler
- **Yerel Yapay Zeka:** Veriler dışarı çıkmadan Mac üzerinde Ollama (Gemma 3) ile işlenir.
- **Odak Analizi:** Kullanıcının dersine ve odak seviyesine göre kişiselleştirilmiş tavsiyeler üretir.
- **Modern Arayüz:** Streamlit kütüphanesi kullanılarak dashboard tasarımı yapılmıştır.

## 🛠️ Gereksinimler ve Kurulum
1. Bilgisayarınızda **Ollama** kurulu olmalıdır.
2. `ollama pull gemma3:1b` komutuyla model indirilmiş olmalıdır.
3. Gerekli kütüphaneler için: `pip install -r requirements.txt`

## 🚀 Çalıştırma
Uygulamayı başlatmak için terminale şu komutu yazın:
`python3 -m streamlit run main.py`