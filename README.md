<div align="center">

# 🏠 House Price Prediction

### End-to-end Machine Learning project — from raw data to a containerized, cloud-deployed web app

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)](https://house-price-pridection-ai-1.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-HistGradientBoosting-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/kartik-lokare/House_Price_Pridection_AI_/actions)

**[🚀 Try the Live App](https://house-price-pridection-ai-1.onrender.com)** &nbsp;|&nbsp; **[📂 GitHub Repository](https://github.com/kartik-lokare/House_Price_Pridection_AI_)**

</div>

---

## 🎯 Objective

> Predict the sale price of a Melbourne property from a few easy-to-enter details (suburb, type, rooms, bathrooms, car spaces, land size, building area, year built) and serve the model as a real, live web application.

---

## 📌 Overview

This project predicts the **sale price (in AUD) of a house, unit or townhouse in Melbourne, Australia**.

It covers the **complete ML lifecycle**, not just model training:

1. **Data cleaning** on 34,857 real property listings
2. **Outlier handling and feature selection** using correlation analysis and Random Forest feature importance
3. **Model comparison and hyperparameter tuning** (Ridge, Decision Tree, Random Forest, HistGradientBoosting)
4. **Serialization** of the best model as a single scikit-learn `Pipeline`
5. **REST API** built with FastAPI to serve predictions
6. **Interactive web UI** built with Streamlit
7. **Containerization** with Docker and Docker Compose
8. **Automated testing** with pytest and **CI** with GitHub Actions
9. **Cloud deployment** on Render

> ⏳ **Note:** The app runs on Render's free tier, so the first request after a period of inactivity can take **30–60 seconds** while the services wake up.

---

## ❓ Problem Statement

Property prices depend on many factors at once: location, size, type, age and more. Buyers, sellers and agents often have no quick, data-driven way to estimate what a property is worth.

**Goal:** build a machine learning model that learns from historical Melbourne sales and gives an instant, reasonable price estimate from basic property details, then make it accessible to anyone through a web app.

This is a **supervised regression** problem: the target is `Price` (AUD).

---

## 📊 About the Dataset

| Property | Details |
| --- | --- |
| **Name** | Melbourne Housing Market dataset (`House_Price_Pridection_Dataset.csv`) |
| **Size** | 34,857 rows × 21 columns |
| **Rows with a known price** | 27,247 |
| **Rows after cleaning and outlier removal** | **8,899** |
| **Target** | `Price` (AUD) |
| **Train / Test split** | 80% / 20% (`random_state=42`) |

**Main columns:** `Suburb`, `Address`, `Rooms`, `Type`, `Price`, `Method`, `SellerG`, `Date`, `Distance`, `Postcode`, `Bedroom2`, `Bathroom`, `Car`, `Landsize`, `BuildingArea`, `YearBuilt`, `CouncilArea`, `Lattitude`, `Longtitude`, `Regionname`, `Propertycount`.

**Cleaning steps applied**

- Dropped rows with a missing `Price` (7,610 rows)
- Checked for and removed duplicates (none found)
- Mapped `Type` codes: `h → House`, `u → Unit`, `t → Townhouse`
- Removed unrealistic outliers: `Landsize < 5000`, `10 < BuildingArea < 1000`, `1800 < YearBuilt ≤ 2018`, `Bedroom2 < 15`

---

## 🛠️ Tools and Technologies

| Category | Tools |
| --- | --- |
| **Language** | Python 3.12 |
| **Data & ML** | Pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Joblib |
| **Backend** | FastAPI, Uvicorn, Pydantic |
| **Frontend** | Streamlit, Requests |
| **Testing** | Pytest, HTTPX (FastAPI `TestClient`) |
| **DevOps** | Docker, Docker Compose, GitHub Actions (CI) |
| **Cloud** | Render |
| **Version Control** | Git and GitHub |

---

## 🔍 Key Insights

### Feature correlation with Price

| Feature | Correlation |
| --- | --- |
| **BuildingArea** | **+0.555** |
| Rooms | +0.471 |
| Bathroom | +0.461 |
| Bedroom2 | +0.456 |
| Longtitude | +0.212 |
| Car | +0.207 |
| Landsize | +0.202 |
| Postcode | +0.047 |
| Propertycount | −0.060 |
| Lattitude | −0.225 |
| Distance (from CBD) | −0.237 |
| YearBuilt | −0.324 |

### Feature importance (Random Forest)

| Feature | Importance |
| --- | --- |
| **BuildingArea** | **0.361** |
| Distance | 0.156 |
| YearBuilt | 0.127 |
| Lattitude | 0.095 |
| Longtitude | 0.093 |
| Postcode | 0.061 |
| Landsize | 0.050 |
| Rooms | 0.020 |

### Top 10 most expensive suburbs (median price)

| Suburb | Median Price (AUD) |
| --- | --- |
| Kooyong | 3,080,000 |
| Canterbury | 2,391,500 |
| Deepdene | 2,380,000 |
| Malvern | 2,150,000 |
| Balwyn | 2,050,000 |
| Middle Park | 2,050,000 |
| Brighton | 2,000,000 |
| Camberwell | 1,987,000 |
| Albert Park | 1,960,000 |
| Kew East | 1,935,000 |

**What this tells us**

- 🏗️ **Building area is the strongest driver** of price, followed by distance from the CBD.
- 📍 **Location matters a lot:** prices fall as distance from the city centre increases, and a handful of premium suburbs sit far above the rest.
- 🕰️ **`YearBuilt` has a negative correlation with price** in this data, meaning older construction years are associated with lower prices (newer homes tend to sell for more).

---

## 🧠 Output / Model

### Model pipeline

```
ColumnTransformer
 ├── Numeric (Rooms, Bathroom, Car, Landsize, Distance,
 │            BuildingArea, YearBuilt, Lattitude, Longtitude)
 │     → SimpleImputer(median, add_indicator=True)
 ├── Type    → OneHotEncoder(handle_unknown="ignore")
 └── Suburb  → TargetEncoder()
          ↓
HistGradientBoostingRegressor (tuned with RandomizedSearchCV)
```

Everything is saved as **one `Pipeline`** (`house_price_model.pkl`), so preprocessing at prediction time is identical to training (no train/serve skew).

### Model comparison (3-fold cross-validation, R²)

| Model | CV R² |
| --- | --- |
| Ridge Regression | 0.793 |
| Decision Tree (max_depth=12) | 0.801 |
| Random Forest (60 trees) | 0.874 |
| **HistGradientBoosting** ✅ | **0.890** |
| **HistGradientBoosting (tuned)** 🏆 | **0.895** |

### Best hyperparameters (RandomizedSearchCV)

```python
{
    "learning_rate": 0.05,
    "max_iter": 500,
    "max_leaf_nodes": 31,
    "min_samples_leaf": 10,
    "l2_regularization": 0
}
```

### Suburb lookup

For each of the **341 suburbs**, the median `Distance`, `Lattitude` and `Longtitude` are stored in `suburb_lookup.json`. The user only picks a suburb, and the API fills in the location features automatically.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U([👤 User]) -->|Browser| F[Streamlit Frontend<br/>:8501]
    F -->|GET /suburbs| B
    F -->|POST /predict<br/>JSON| B[FastAPI Backend<br/>:8000]
    B -->|loads at startup| M[(HistGradientBoosting<br/>Pipeline .pkl)]
    B -->|reads| L[(suburb_lookup.json)]
    B -->|predicted_price| F
    F -->|Displays AUD price| U
```

| Service | Tech | Responsibility |
| --- | --- | --- |
| **Frontend** | Streamlit, Requests | Collects user input, calls the API, shows the predicted price |
| **Backend** | FastAPI, Pydantic, Uvicorn | Validates input, adds suburb location data, runs the model, returns JSON |
| **Model** | scikit-learn | Preprocessing + `HistGradientBoostingRegressor` pipeline |

### Project Structure

```
House_Price_Pridection_AI_/
│
├── .github/
│   └── workflows/
│       └── ci.yml                       # GitHub Actions: test, check, build
│
├── backend/
│   ├── main.py                          # FastAPI application
│   ├── house_price_model.pkl            # Trained model pipeline
│   ├── suburb_lookup.json               # Suburb → distance / lat / long
│   ├── test_main.py                     # Pytest API tests
│   ├── requirements.txt                 # Runtime dependencies
│   ├── requirements-dev.txt             # + pytest, httpx
│   └── Dockerfile
│
├── frontend/
│   ├── app.py                           # Streamlit UI
│   ├── requirements.txt
│   └── Dockerfile
│
├── notebook/
│   └── House_Price_Pridection.ipynb     # EDA, preprocessing, training
│
├── data/
│   └── House_Price_Pridection_Dataset.csv
│
├── screenshots/
│   ├── app-home.png
│   └── app-prediction.png
│
├── docker-compose.yml                   # Run both services locally
├── .gitignore
└── README.md
```

---

## 🚀 How to Run This Project

### Option 1 — Docker Compose (recommended)

**Prerequisites:** [Docker](https://docs.docker.com/get-docker/) and Docker Compose

```bash
# 1. Clone the repository
git clone https://github.com/kartik-lokare/House_Price_Pridection_AI_.git
cd House_Price_Pridection_AI_

# 2. Build and start both services
docker compose up --build
```

| Service | URL |
| --- | --- |
| Streamlit app | http://localhost:8501 |
| API | http://localhost:8000 |
| API docs (Swagger) | http://localhost:8000/docs |

Stop everything with `docker compose down`.

### Option 2 — Run without Docker

```bash
# Backend
cd backend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

```bash
# Frontend (in a new terminal)
cd frontend
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The frontend reads the API address from the `BACKEND_URL` environment variable (default: `http://localhost:8000`).

### Run the tests

```bash
cd backend
pip install -r requirements-dev.txt
pytest -v
```

The test suite checks the health endpoint, suburb list, predictions with and without optional fields, and error handling for unknown suburbs.

---

## 🔌 API Reference

### `GET /health`

```json
{ "status": "OK", "model_loaded": true }
```

### `GET /suburbs`

Returns the sorted list of the 341 supported suburbs.

```json
{ "suburbs": ["Abbotsford", "Aberfeldie", "..."] }
```

### `POST /predict`

**Request body**

```json
{
  "suburb": "Abbotsford",
  "type": "House",
  "rooms": 3,
  "bathroom": 2,
  "car": 1,
  "landsize": 150,
  "building_area": 120,
  "year_built": 1990
}
```

`type` must be `House`, `Unit` or `Townhouse`. `building_area` and `year_built` are optional.

**Response**

```json
{
  "predicted_price": 1488428.08,
  "currency": "AUD"
}
```

**cURL example**

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"suburb":"Abbotsford","type":"House","rooms":3,"bathroom":2,"car":1,"landsize":150}'
```

---

## ☁️ Deployment (Render)

The project is deployed as **two separate Docker web services** on [Render](https://render.com), both built directly from this GitHub repository:

| Service | Root Directory | Runtime | Key Environment Variable |
| --- | --- | --- | --- |
| **Backend** (FastAPI) | `backend` | Docker | `PORT` (provided by Render) |
| **Frontend** (Streamlit) | `frontend` | Docker | `BACKEND_URL` = public URL of the backend service |

**Steps**

1. Push the repository to GitHub.
2. On Render, create a **Web Service** for `backend` (Runtime: Docker, Root Directory: `backend`).
3. Copy the backend's public URL.
4. Create a second **Web Service** for `frontend` (Runtime: Docker, Root Directory: `frontend`) and add `BACKEND_URL=<backend public URL>`.
5. Every `git push` to `main` triggers an automatic rebuild and redeploy.

🔗 **Live app:** https://house-price-pridection-ai-1.onrender.com

### ⚙️ CI Pipeline (GitHub Actions)

On every push or pull request to `main`:

| Job | What it does |
| --- | --- |
| `backend-test` | Installs dependencies and runs `pytest` |
| `frontend-check` | Installs dependencies and compiles `app.py` to catch errors |
| `docker-build` | Builds both Docker images with `docker compose build` (runs only if the first two pass) |

---

## 📸 Screenshots

| Home | Prediction |
| --- | --- |
| ![Home page](screenshots/app-home.png) | ![Prediction result](screenshots/app-prediction.png) |

---

## 🏆 Result and Conclusion

### Final performance (held-out test set)

| Metric | Value |
| --- | --- |
| **R² Score** | **0.839** |
| **Mean Absolute Error (MAE)** | **AUD 153,855** |
| **Root Mean Squared Error (RMSE)** | **AUD 274,222** |
| Best CV R² (3-fold) | 0.895 |

### Conclusion

- The tuned **HistGradientBoostingRegressor** was the best model, beating Ridge, Decision Tree and Random Forest.
- The model explains about **84% of the variance** in unseen house prices, with an average error of roughly **AUD 154K**.
- **Target-encoding the suburb** and adding location features (distance, latitude, longitude) helped capture the strong effect of location on price.
- Packaging preprocessing and the model in a single pipeline, serving it with FastAPI and wrapping it in a Streamlit UI turns the notebook into a **complete, deployed, tested product**.

> 💡 This is a fast price *estimator*, not a replacement for a professional valuation. Predictions are based on historical Melbourne data and do not account for market changes, renovations or property condition.

---

## 🔮 Future Work

- [ ] Add more features (property condition, nearby schools, transport, sale date or year) to improve accuracy
- [ ] Try LightGBM / CatBoost / XGBoost and compare with the current model
- [ ] Retain more rows by smarter imputation (the strict filtering currently keeps only 8,899 of 27,247 priced rows)
- [ ] Show a **price range / confidence interval** instead of a single number
- [ ] Add map-based input using latitude and longitude
- [ ] Experiment tracking and model versioning with MLflow
- [ ] Model monitoring and data-drift detection
- [ ] Add SHAP explanations so users see *why* a price was predicted

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome! Feel free to open an [issue](https://github.com/kartik-lokare/House_Price_Pridection_AI_/issues) or submit a pull request.

---

## 👤 Author

**Kartik Lokare**

- 💼 LinkedIn: [linkedin.com/in/kartik-lokare](https://www.linkedin.com/in/kartik-lokare)
- 🐙 GitHub: [@kartik-lokare](https://github.com/kartik-lokare)
- 📧 Email: [kartiklokare8@gmail.com](mailto:kartiklokare8@gmail.com)

---

<div align="center">

⭐ If you found this project useful, please consider giving it a star!

</div>
