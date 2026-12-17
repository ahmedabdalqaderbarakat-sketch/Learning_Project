import streamlit as st, pandas as pd
from sklearn.datasets import load_wine
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
st.title("Wine Cultivar Classifier (SVM)")
d = load_wine(as_frame=True)
C = st.sidebar.slider("C", 0.1, 10.0, 1.0)
m = make_pipeline(StandardScaler(), SVC(C=C, probability=True)).fit(d.data, d.target)
v = [st.sidebar.slider(c, float(d.data[c].min()), float(d.data[c].max()), float(d.data[c].mean())) for c in d.data.columns]
p = m.predict_proba(pd.DataFrame([v], columns=d.data.columns))[0]
st.success(d.target_names[p.argmax()])
st.bar_chart(pd.Series(p, index=d.target_names))
