import streamlit as st, pandas as pd, numpy as np
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
st.title("PCA Explorer")
d = load_wine(as_frame=True)
X = StandardScaler().fit_transform(d.data)
n = st.sidebar.slider("Components", 2, 13, 2)
p = PCA(n)
Z = p.fit_transform(X)
df = pd.DataFrame(Z[:, :2], columns=["PC1", "PC2"])
df["class"] = d.target.astype(str)
st.scatter_chart(df, x="PC1", y="PC2", color="class")
ev = pd.Series(p.explained_variance_ratio_, index=[f"PC{i+1}" for i in range(n)])
st.bar_chart(ev)
st.metric("Variance kept", f"{ev.sum():.1%}")
