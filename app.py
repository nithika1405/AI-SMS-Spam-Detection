import streamlit as st
import joblib
import re
import nltk

from nltk.corpus import stopwords

nltk.download('stopwords')

# Load files
model = joblib.load("models/spam_model.pkl")
tfidf = joblib.load("models/tfidf.pkl")

# Cleaning
def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z ]', '', text)

    words = text.split()

    words = [
        word for word in words
        if word not in stopwords.words('english')
    ]

    return " ".join(words)

# Page
st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

st.title("📩 AI SMS Spam Detector")

st.write(
    "Detect whether an SMS is Spam or Legitimate using Machine Learning."
)

message = st.text_area(
    "Enter SMS Message"
)

if st.button("Predict"):

    cleaned = clean_text(message)

    vector = tfidf.transform([cleaned])

    prediction = model.predict(vector)[0]

    if prediction == 1:

        st.error("🚨 SPAM MESSAGE")

    else:

        st.success("✅ LEGITIMATE MESSAGE")