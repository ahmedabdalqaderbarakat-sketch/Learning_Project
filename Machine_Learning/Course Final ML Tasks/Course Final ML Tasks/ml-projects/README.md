# 10 Classic ML Projects (Streamlit + Docker)

All use scikit-learn built-in or synthetic data, so no downloads are needed.

| # | Project | Algorithm | Port |
|---|---------|-----------|------|
| 1 | iris-classifier | see app.py | 8501 |
| 2 | diabetes-regression | see app.py | 8502 |
| 3 | breast-cancer-rf | see app.py | 8503 |
| 4 | wine-svm | see app.py | 8504 |
| 5 | digit-recognizer | see app.py | 8505 |
| 6 | customer-segmentation | see app.py | 8506 |
| 7 | spam-detector | see app.py | 8507 |
| 8 | pca-explorer | see app.py | 8508 |
| 9 | anomaly-detection | see app.py | 8509 |
| 10 | decision-tree-explorer | see app.py | 8510 |

## Run one
    cd 01-iris-classifier
    docker build -t iris . && docker run -p 8501:8501 iris

## Run all
    docker compose up --build   # then open localhost:8501 ... 8510

## Run without Docker
    pip install -r requirements.txt && streamlit run app.py
