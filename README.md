# 🧠 Digital Distraction Analyzer & Productivity Predictor

## 📌 Overview

The **Digital Distraction Analyzer & Productivity Predictor** is a data science project that analyzes a user’s daily digital activity and predicts their productivity level.

This system helps users understand how their habits—such as study time, social media usage, and entertainment—impact their overall efficiency. It also provides intelligent suggestions to reduce distractions and improve focus.

---

## 🎯 Objectives

* Analyze user digital behavior
* Predict productivity score using machine learning
* Identify distraction patterns
* Provide personalized recommendations
* Help users improve time management and focus

---

## 🚀 Features

* 📊 **Productivity Score Prediction** (0–100 scale)
* ⚠️ **Distraction Detection** (high social media / entertainment usage)
* 🧠 **Smart Insights & Suggestions**
* 📈 **Behavior Analysis** (usage trends and patterns)
* 💻 **Interactive Dashboard using Streamlit**

---

## 🏗️ Project Structure

```
digital_distraction_project/
│
├── data/
│   └── usage_data.csv
│
├── models/
│   └── productivity_model.pkl
│
├── modules/
│   ├── input_module.py
│   ├── preprocess.py
│   ├── feature_engineering.py
│   ├── prediction.py
│   ├── analysis.py
│   ├── insights.py
│
├── app.py
└── requirements.txt
```

---

## ⚙️ Technologies Used

* Python
* Pandas
* Scikit-learn
* Streamlit
* Joblib

---

## 🧠 Machine Learning Model

* Algorithm: **Random Forest Regressor**
* Type: Supervised Learning (Regression)
* Output: Productivity Score

---

## 🔄 Workflow

1. User enters daily activity data
2. Data is preprocessed and cleaned
3. Feature engineering is applied
4. Machine learning model predicts productivity score
5. Insights are generated based on behavior
6. Results are displayed in a user-friendly interface

---

## 📊 Input Parameters

* Study Hours
* Social Media Usage
* Entertainment Time
* Sleep Hours
* Break Time
* Time of Day

---

## 📈 Output

* Productivity Score
* Behavioral Insights
* Suggestions to improve productivity

---

## ▶️ How to Run the Project

### 1. Clone the repository

```
git clone https://github.com/your-username/digital-distraction-analyzer.git
cd digital-distraction-analyzer
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
streamlit run app.py
```

---

## 💡 Example Use Case

A user inputs their daily routine:

* Study: 2 hours
* Social Media: 5 hours

The system predicts:

* Productivity Score: 40
* Suggestion: Reduce social media usage and increase study time

---

## 🔥 Key Innovations

* Combines **machine learning + behavioral analysis**
* Provides **personalized recommendations**
* Detects **digital distraction patterns**
* Helps users improve productivity in real life

---

## 🎯 Future Enhancements

* Mobile app integration
* Real-time activity tracking
* Advanced NLP-based input
* User authentication system
* Data visualization improvements

---

## 🙌 Conclusion

This project demonstrates how data science can be used to solve real-world problems like digital distraction. It not only predicts productivity but also guides users to build better habits and improve their daily performance.

---

## 📌 Author

**Haripriya**
AIML Student

---
