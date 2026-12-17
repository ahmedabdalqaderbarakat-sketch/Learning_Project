import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
S = ["win free prize now", "claim your free reward", "urgent cash offer click here",
     "free entry in contest", "limited offer buy now", "you won a lottery"]
H = ["meeting at 10 tomorrow", "please review the report", "lunch today?",
     "project deadline moved", "see you at class", "can you send the notes"]
m = make_pipeline(TfidfVectorizer(), MultinomialNB()).fit(S + H, [1] * 6 + [0] * 6)
st.title("Spam Detector (Naive Bayes + TF-IDF)")
st.caption("Tiny demo corpus: swap in the SMS Spam Collection for real use.")
t = st.text_area("Message", "free prize, click now")
p = m.predict_proba([t])[0][1]
st.metric("Spam probability", f"{p:.0%}")
st.write("Spam" if p > 0.5 else "Not spam")
