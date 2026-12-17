import streamlit as st, pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest
st.title("Anomaly Detection (Isolation Forest)")
c = st.sidebar.slider("Contamination", 0.01, 0.3, 0.05)
r = np.random.RandomState(0)
X = np.r_[r.normal(0, 1, (300, 2)), r.uniform(-6, 6, (20, 2))]
m = IsolationForest(contamination=c, random_state=0).fit(X)
df = pd.DataFrame(X, columns=["x", "y"])
df["label"] = np.where(m.predict(X) == -1, "anomaly", "normal")
st.scatter_chart(df, x="x", y="y", color="label")
x = st.number_input("x", -10.0, 10.0, 0.0)
y = st.number_input("y", -10.0, 10.0, 5.0)
st.write("Anomaly" if m.predict([[x, y]])[0] == -1 else "Normal ✅")
