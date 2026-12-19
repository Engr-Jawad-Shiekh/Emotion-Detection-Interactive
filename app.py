import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC

# ------------------- PAGE CONFIG -------------------
st.set_page_config(page_title="🎭 Emotion Classification", layout="wide")

# ------------------- TOP TITLE BAR -------------------
st.markdown("""
    <div style="background-color:#4B8BBE;padding:12px;border-radius:10px;text-align:center">
        <h1 style="color:white;">🎭 Emotion Classification using Machine Learning</h1>
    </div>
    """, unsafe_allow_html=True)

# Navigation Tabs
tabs = st.tabs(["🏠 Home", "📂 Upload & Train", "💬 Online Predictor"])


# ------------------- HELPER FUNCTIONS -------------------
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Emotion Mapping (English + Urdu + Emoji)
EMOTIONS = {
    "happy": {"emoji": "😊", "urdu": "خوش"},
    "sad": {"emoji": "😢", "urdu": "اداس"},
    "angry": {"emoji": "😠", "urdu": "غصہ"},
    "fear": {"emoji": "😨", "urdu": "خوف"},
    "surprise": {"emoji": "😮", "urdu": "حیرت"},
    "neutral": {"emoji": "😐", "urdu": "غیر جانبدار"}
}

# ML Algorithms
ALGORITHMS = {
    "Random Forest": RandomForestClassifier(random_state=42),
    "Gradient Boosting": GradientBoostingClassifier(random_state=42),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "Linear SVM": LinearSVC(max_iter=10000, random_state=42)
}

# ------------------- HOME TAB -------------------
with tabs[0]:
    st.markdown("### 📘 Project Overview")
    st.write("""
    This project detects **emotions from text** using Natural Language Processing (NLP)
    and five classic Machine Learning algorithms.

    #### ⚙️ Features:
    - Upload CSV dataset (`text`, `label` columns)
    - Visualize data distribution
    - Choose from 5 ML algorithms
    - Adjust test/train split ratio
    - View Classification Report & Confusion Matrix
    - Predict Emotion from custom text input  
    - Shows Result in **English + Urdu + Emoji**
    """)
    st.image("https://cdn-icons-png.flaticon.com/512/1055/1055646.png", width=150)
    st.info("Use the next tab (📂 Upload & Train) to upload your dataset and train your model.")

# ------------------- UPLOAD & TRAIN TAB -------------------
with tabs[1]:
    st.header("📂 Upload Dataset and Train Model")

    uploaded_file = st.file_uploader("Upload CSV file (must have 'text' and 'label' columns)", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        if 'text' not in df.columns or 'label' not in df.columns:
            st.error("❌ CSV must contain 'text' and 'label' columns!")
        else:
            df['clean_text'] = df['text'].apply(clean_text)
            st.success(f"✅ Dataset Loaded Successfully! Total Records: {len(df)}")
            st.dataframe(df.head())

            if st.button("📊 Visualize Dataset"):
                st.subheader("Class Distribution")
                fig, ax = plt.subplots(figsize=(6, 4))
                sns.countplot(x='label', data=df, palette='Set2', ax=ax)
                plt.xticks(rotation=45)
                st.pyplot(fig)

            st.markdown("---")
            algo_name = st.selectbox("🧩 Select Algorithm", list(ALGORITHMS.keys()))
            test_split = st.slider("Select Test Split (%)", 10, 50, 20)
            test_size = test_split / 100.0

            if st.button("🚀 Train Model"):
                X = df['clean_text']
                y = df['label']
                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=test_size, random_state=42, stratify=y
                )

                model = Pipeline([
                    ('tfidf', TfidfVectorizer(max_features=5000, ngram_range=(1, 2))),
                    ('clf', ALGORITHMS[algo_name])
                ])

                with st.spinner("Training model... Please wait..."):
                    model.fit(X_train, y_train)

                y_pred = model.predict(X_test)
                acc = accuracy_score(y_test, y_pred)
                st.success(f"🎉 Model Trained Successfully! | Accuracy: {acc:.2f}")

                st.subheader("📄 Classification Report")
                st.dataframe(pd.DataFrame(classification_report(y_test, y_pred, output_dict=True)).transpose())

                st.subheader("📈 Confusion Matrix")
                cm = confusion_matrix(y_test, y_pred)
                fig, ax = plt.subplots(figsize=(6, 4))
                sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=ax)
                ax.set_xlabel("Predicted")
                ax.set_ylabel("Actual")
                st.pyplot(fig)

                joblib.dump(model, "trained_emotion_model.joblib")
                st.success("💾 Model saved successfully (trained_emotion_model.joblib)")

                st.session_state['model_trained'] = True

    else:
        st.info("📁 Please upload a dataset to start training.")

# ------------------- ONLINE PREDICTOR TAB -------------------
with tabs[2]:
    st.header("💬 Online Text Emotion Predictor")

    if 'model_trained' not in st.session_state:
        st.warning("⚠️ Please train a model first (go to 📂 Upload & Train tab).")
    else:
        model = joblib.load("trained_emotion_model.joblib")
        user_text = st.text_area("✏️ Enter text here:", height=120)

        if st.button("🔍 Predict Emotion"):
            if user_text.strip() == "":
                st.warning("Please enter some text first!")
            else:
                clean = clean_text(user_text)
                pred = model.predict([clean])[0]
                emoji = EMOTIONS.get(pred, {}).get("emoji", "❓")
                urdu = EMOTIONS.get(pred, {}).get("urdu", "نامعلوم")
                st.markdown(f"### Prediction: {emoji} **{pred.capitalize()}** ({urdu})")

                try:
                    probs = model.predict_proba([clean])[0]
                    classes = model.classes_
                    prob_df = pd.DataFrame({
                        "Class": classes,
                        "Probability": probs
                    }).sort_values("Probability", ascending=False)
                    st.dataframe(prob_df)
                except Exception:
                    st.info("This model does not support probability output.")

# ------------------- FOOTER -------------------
st.markdown("""
---
<div style="text-align:center; color:gray;">
Developed with ❤️ using Streamlit | 5 ML Algorithms | Emotion Detection (Urdu + English)
</div>
""", unsafe_allow_html=True)
