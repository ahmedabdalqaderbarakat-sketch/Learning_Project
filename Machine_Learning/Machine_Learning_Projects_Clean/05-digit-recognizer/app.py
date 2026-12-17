import streamlit as st, numpy as np
from sklearn.datasets import load_digits
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
st.title("Digit Recognizer (SVM)")
d = load_digits()
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, random_state=0)
g = st.sidebar.select_slider("gamma", [0.0001, 0.001, 0.01], 0.001)
m = SVC(gamma=g).fit(Xtr, ytr)
st.metric("Test accuracy", round(m.score(Xte, yte), 3))
i = st.slider("Test image", 0, len(Xte) - 1, 0)
st.image(np.kron(Xte[i].reshape(8, 8) / 16, np.ones((30, 30))), clamp=True)
st.write("Predicted:", int(m.predict([Xte[i]])[0]), "| Actual:", int(yte[i]))
