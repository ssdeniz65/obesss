
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("xgb_risk_model.pkl")

st.set_page_config(page_title="Geri Kilo Alma Riski", page_icon="🧮")
st.title("🧮 Geri Kilo Alma Riski Tahmin Aracı")
st.write("1. yıl sonunda geri kilo alma riskinizi hesaplayın.")

with st.form("risk_form"):
    age = st.number_input("Yaş", min_value=10, max_value=90, value=35)
    gender = st.radio("Cinsiyet", ["Kadın", "Erkek"])
    base_weight = st.number_input("Başlangıç Kilosu (kg)", value=100.0)
    bmi = st.number_input("BMI", value=35.0)
    bdi = st.slider("Beck Depresyon Skoru", 0, 63, 10)
    eating = st.slider("Yeme Davranışı Skoru", 0, 100, 50)
    activity = st.slider("Fiziksel Aktivite Skoru", 0, 100, 50)
    treatment = st.radio("Tedavi Türü", ["Medical/Diet", "Bariatric", "Gastric"])
    nadir = st.number_input("En düşük kilo (kg)", value=80.0)
    weight_1y = st.number_input("1. yıl kilo (kg)", value=85.0)
    weight_11m = st.number_input("11. ay kilo (kg)", value=87.0)
    wrr = st.number_input("1. yıl kilo geri alım oranı", min_value=0.0, max_value=1.0, value=0.2)

    submitted = st.form_submit_button("Hesapla")

if submitted:
    gender_val = 1 if gender == "Erkek" else 0
    treatment_val = {"Medical/Diet": 0, "Bariatric": 1, "Gastric": 2}[treatment]

    input_df = pd.DataFrame([[
        age, gender_val, base_weight, bmi, bdi,
        eating, activity, treatment_val,
        nadir, weight_1y, weight_11m, wrr
    ]], columns=[
        'AGE', 'GENDER', 'BASE_LINE_WEIGHT', 'BMI',
        'BECK_DEPRESSION_SCALE', 'EATING_BEHAVIOR_SCORE',
        'PHYSICAL_ACTIVITY_SCORE', 'OBESITY_TREATMENT_INTERVATION',
        'W_NADIR', 'FIRST_YEAR_WEIGHT', 'ELEVEN_MONTH_WEIGHT',
        'WRR_1Y'
    ])

    risk = model.predict_proba(input_df)[0][1]
    st.success(f"📊 Geri kilo alma riski: %{round(risk * 100, 2)}")
