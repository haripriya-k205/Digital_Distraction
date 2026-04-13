import streamlit as st
import pandas as pd

from modules.preprocess import load_data
from modules.feature_engineering import create_features
from modules.prediction import train_model, load_model, predict
from modules.insights import generate_insights
from modules.input_module import add_user_data
from modules.analysis import analyze_behavior

st.title("🧠 Digital Distraction Analyzer")

# Load & train model
df = load_data()
df = create_features(df)

try:
    model = load_model()
except:
    model = train_model(df)

st.header("Enter Your Daily Data")

study = st.number_input("Study Hours", 0, 24)
social = st.number_input("Social Media Hours", 0, 24)
entertainment = st.number_input("Entertainment Hours", 0, 24)
sleep = st.number_input("Sleep Hours", 0, 24)
break_time = st.number_input("Break Time", 0, 10)

time_of_day = st.selectbox("Time of Day", ["morning", "afternoon", "night"])

if st.button("Analyze"):

    time_map = {"morning": 0, "afternoon": 1, "night": 2}

    input_dict = {
        "study_hours": study,
        "social_media_hours": social,
        "entertainment_hours": entertainment,
        "sleep_hours": sleep,
        "break_time": break_time,
        "time_of_day": time_map[time_of_day]
    }

    input_df = pd.DataFrame([input_dict])
    input_df = create_features(input_df)

    score = predict(model, input_df.iloc[0])

    st.subheader(f"🎯 Productivity Score: {score}")

    insights = generate_insights(input_dict, score)

    st.subheader("🧠 Insights")
    for i in insights:
        st.write(i)