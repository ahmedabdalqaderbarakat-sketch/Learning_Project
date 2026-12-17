# Machine Learning Projects

Ten small educational Streamlit applications demonstrating classic machine-learning methods.
Most projects use datasets bundled with scikit-learn or generated synthetic data; no separate dataset download is required.

## Projects

| # | Project | Main method | Data | Local port (Docker Compose) |
|---:|---|---|---|---:|
| 1 | [Iris Species Classifier](01-iris-classifier/) | K-Nearest Neighbors (KNN) | scikit-learn Iris dataset | 8501 |
| 2 | [Diabetes Progression Regressor](02-diabetes-regression/) | Ridge Regression | scikit-learn Diabetes dataset | 8502 |
| 3 | [Breast Cancer Classifier](03-breast-cancer-rf/) | Random Forest | scikit-learn Breast Cancer Wisconsin dataset | 8503 |
| 4 | [Wine Cultivar Classifier](04-wine-svm/) | Support Vector Machine (SVM) | scikit-learn Wine dataset | 8504 |
| 5 | [Digit Recognizer](05-digit-recognizer/) | Support Vector Machine (SVM) | scikit-learn Digits dataset | 8505 |
| 6 | [Customer Segmentation](06-customer-segmentation/) | K-Means clustering | Synthetic customer data | 8506 |
| 7 | [Spam Detector](07-spam-detector/) | TF-IDF + Multinomial Naive Bayes | Tiny built-in demonstration corpus (12 text examples) | 8507 |
| 8 | [PCA Explorer](08-pca-explorer/) | Principal Component Analysis (PCA) | scikit-learn Wine dataset | 8508 |
| 9 | [Anomaly Detection](09-anomaly-detection/) | Isolation Forest | Synthetic two-dimensional data | 8509 |
| 10 | [Decision Tree Explorer](10-decision-tree-explorer/) | Decision Tree Classifier | scikit-learn Wine dataset | 8510 |

## Run locally on Ubuntu

Use a virtual environment in this folder (shared by these ten apps because they use the same dependency set):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r 01-iris-classifier/requirements.txt
streamlit run 01-iris-classifier/app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`). To run a different app, replace the project folder and `app.py` path.

## Run all apps with Docker Compose

Docker Engine and the Docker Compose plugin must be installed first. From this folder run:

```bash
docker compose up --build
```

Open ports `8501` through `8510` for projects 1 through 10. Stop the apps with `Ctrl+C`, then `docker compose down`.

## Notes and limitations

- These are educational demonstrations, not production-ready services.
- The spam detector intentionally trains on only 12 toy messages; it is not suitable for real spam filtering.
- The breast-cancer example is an educational dataset demo, not a medical diagnostic tool.
- The original archive included a Windows virtual environment. It is deliberately excluded: virtual environments are machine- and operating-system-specific and should be recreated on Ubuntu.
- Each app has its own `requirements.txt` and `Dockerfile`. The shared local environment above is a convenience because the current dependency files are identical.
