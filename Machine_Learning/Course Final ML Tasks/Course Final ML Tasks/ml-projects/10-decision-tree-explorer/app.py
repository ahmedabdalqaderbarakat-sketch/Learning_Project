import streamlit as st, matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
st.title("Decision Tree Explorer")
d = load_wine(as_frame=True)
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, random_state=0)
md = st.sidebar.slider("Max depth", 1, 6, 3)
m = DecisionTreeClassifier(max_depth=md, random_state=0).fit(Xtr, ytr)
st.metric("Train / Test accuracy", f"{m.score(Xtr, ytr):.3f} / {m.score(Xte, yte):.3f}")
f, ax = plt.subplots(figsize=(14, 7))
plot_tree(m, feature_names=list(d.data.columns), class_names=list(d.target_names), filled=True, ax=ax)
st.pyplot(f)
