import streamlit as st
import pandas as pd
import joblib

# 모델 불러오기
rf_model = joblib.load("tomato_model.pkl")

st.title("🍅 방울토마토 열매수 예측")

# 사용자 입력
temp = st.number_input("내부온도", value=25.0)
humidity = st.number_input("내부습도", value=70.0)
soil_temp = st.number_input("지온", value=22.0)
flower_clusters = st.number_input("개화군", value=5.0)
fruiting_rate = st.number_input("착과율", value=80.0)

if st.button("예측하기"):
    input_data = pd.DataFrame(
        [[temp, humidity, soil_temp, flower_clusters, fruiting_rate]],
        columns=["내부온도", "내부습도", "지온", "개화군", "착과율"]
    )

    predicted = rf_model.predict(input_data)

    st.success(f"예측 열매수: {predicted[0]:.1f}개")