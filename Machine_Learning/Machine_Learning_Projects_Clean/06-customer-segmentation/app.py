import streamlit as st, pandas as pd, numpy as np
from sklearn.cluster import KMeans
st.title("Customer Segmentation (K-Means)")
r = np.random.RandomState(1)
df = pd.DataFrame({
    "income": np.r_[r.normal(30, 5, 100), r.normal(60, 8, 100), r.normal(90, 10, 100)],
    "spending": np.r_[r.normal(70, 10, 100), r.normal(50, 10, 100), r.normal(20, 8, 100)]})
k = st.sidebar.slider("Clusters", 2, 8, 3)
km = KMeans(k, n_init=10, random_state=0).fit(df)
df["segment"] = km.labels_.astype(str)
st.scatter_chart(df, x="income", y="spending", color="segment")
inc = st.number_input("Income (k$)", 0, 150, 50)
sp = st.number_input("Spending score", 0, 100, 50)
seg = km.predict(pd.DataFrame([[inc, sp]], columns=["income", "spending"]))[0]
st.info(f"Segment: {seg}")
