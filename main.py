import streamlit as st
import requests
import pandas as pd

# Sayfa tasarımı
st.set_page_config(page_title="FocusFlow AI", page_icon="🧠")

st.title("🧠 FocusFlow AI: Akıllı Çalışma Asistanı")
st.markdown("---")

# Yan Panel (Sidebar) - Kayıt Tutma
st.sidebar.header("Çalışma Günlüğü")
date = st.sidebar.date_input("Tarih")
study_time = st.sidebar.slider("Çalışma Süresi (Dakika)", 15, 180, 45)

# Ana Ekran Girişleri
task = st.text_input("Şu an ne çalışıyorsun?", placeholder="Örn: Veri Yapıları Ödevi")
focus_level = st.select_slider("Odak Seviyen", options=["Düşük", "Orta", "Yüksek"])

if st.button("AI Analizini Başlat"):
    if task:
        with st.spinner("Mac'indeki Ollama motoru (Gemma 3) ile bağlantı kuruluyor..."):
            try:
                # Ollama'ya istek atıyoruz
                response = requests.post("http://localhost:11434/api/generate", 
                    json={
                        "model": "gemma3:1b",
                        "prompt": f"Kullanıcı {task} çalışıyor. Odak seviyesi {focus_level}. Ona Apple Silicon Mac başında çalışan bir öğrenci gibi çok kısa, zekice ve motive edici bir tavsiye ver.",
                        "stream": False
                    })
                
                advice = response.json().get('response', 'Hata: Yanıt alınamadı.')
                
                # Ekrana Yazdırma
                st.balloons() # Başarı kutlaması
                st.success("🤖 Yerel AI Tavsiyesi:")
                st.write(advice)
                
                # Basit bir grafik gösterelim (Ödevin farkı olsun)
                st.markdown("---")
                st.subheader("Odaklanma Analiz Grafiği")
                chart_data = pd.DataFrame({"Seviye": [2, 5, 8 if focus_level == "Yüksek" else 4]}, index=["Dün", "Bugün", "Hedef"])
                st.line_chart(chart_data)

            except Exception as e:
                st.error("Hata: Ollama uygulaması açık mı? Lütfen Ollama'yı başlatın.")
    else:
        st.warning("Lütfen önce ne çalıştığını yaz!")