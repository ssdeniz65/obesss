
# 🧮 Geri Kilo Alma Riski Tahmin Uygulaması

Bu uygulama, obezite tedavisi gören bireylerin 1. yıl sonunda geri kilo alma riskini tahmin eder.

## 🔧 Kurulum

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📁 Dosyalar

- `app.py` – Streamlit tabanlı kullanıcı arayüzü
- `xgb_risk_model.pkl` – Eğitilmiş XGBoost modeli
- `requirements.txt` – Gerekli Python paketleri

## 🚀 Özellikler

- Yaş, cinsiyet, BMI, depresyon skoru gibi verilerle tahmin
- % olarak geri kilo alma riski çıktısı
