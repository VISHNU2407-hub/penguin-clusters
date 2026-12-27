# Penguins Cluster Predictor

Web app built with FastAPI and plain HTML, CSS, and JavaScript that assigns a penguin to **Cluster `0` (mostly Adelie)**, **`1` (Gentoo)**, or **`2` (mostly Chinstrap)**.

- **Model:** `penguins_model.joblib` (`KMeans` + `StandardScaler`, 4 features in saved column order)
- **Python:** `3.13`

## How to Run
```bash
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8005
```
Open `http://127.0.0.1:8005` in your browser.
