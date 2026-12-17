import streamlit as st, pandas as pd
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
st.title("Iris Species Classifier (KNN)")
d = load_iris(as_frame=True)
k = st.sidebar.slider("k neighbors", 1, 15, 5)
m = KNeighborsClassifier(k).fit(d.data, d.target)
v = [st.slider(c, float(d.data[c].min()), float(d.data[c].max()), float(d.data[c].mean())) for c in d.data.columns]
p = m.predict_proba(pd.DataFrame([v], columns=d.data.columns))[0]
st.success(d.target_names[p.argmax()])
st.bar_chart(pd.Series(p, index=d.target_names))
