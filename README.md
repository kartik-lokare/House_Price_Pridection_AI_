<div align="center">

# 🏠 House Price Prediction AI

**An end-to-end machine learning web app that predicts house prices from property features.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)

**[🚀 Try the Live App](https://house-price-pridection-frontend.onrender.com)**

</div>

---

## 📑 Table of Contents

1. [Project Title](#-house-price-prediction-ai)
2. [Objective (One-Line Summary)](#-objective)
3. [Overview](#-overview)
4. [Problem Statement](#-problem-statement)
5. [About the Dataset](#-about-the-dataset)
6. [Tools and Technologies](#-tools-and-technologies)
7. [Methods and Key Insights](#-methods-and-key-insights)
8. [Output / Model](#-output--model)
9. [How to Run This Project](#-how-to-run-this-project)
10. [Results and Conclusion](#-results-and-conclusion)
11. [Future Work](#-future-work)
12. [Project Structure](#-project-structure)
13. [Author and Contact](#-author-and-contact)

---

## 🎯 Objective

> To build a machine learning model that accurately predicts house prices from property details, and deploy it as an easy-to-use web application that anyone can try.

---

## 📖 Overview

**House Price Prediction AI** is a full-stack machine learning project. A regression model is trained on historical housing data to estimate the market price of a property from features such as location (suburb), size, rooms, and other attributes.

The trained model is served through a **REST API (backend)** and used by an **interactive web interface (frontend)**. The whole system is **containerised with Docker**, so it runs with a single command on any machine.

**What we do in this project:**

- Clean and explore the housing data
- Engineer features, including a suburb lookup for location-based information
- Train and compare regression models and save the best one
- Serve predictions through an API
- Provide a simple UI where users enter property details and get an instant price estimate
- Automate checks with a CI workflow (GitHub Actions)

---

## ❓ Problem Statement

Buying or selling a house is one of the biggest financial decisions in a person's life, yet **pricing a property correctly is difficult**:

- Prices depend on many factors at once (location, size, rooms, land area, property type, etc.).
- Manual valuation is slow, subjective and can be inconsistent.
- Buyers risk overpaying and sellers risk underpricing.

**This project addresses that gap** by providing a data-driven, instant and consistent price estimate based on patterns learned from real historical sales.

---

## 🗂️ About the Dataset

| Item | Details |
|------|---------|
| **Source** | `<!-- UPDATE: e.g. Kaggle – Melbourne Housing Snapshot / your dataset link -->` |
| **Records** | `<!-- UPDATE: number of rows -->` |
| **Features** | `<!-- UPDATE: number of columns -->` |
| **Target variable** | `Price` (house sale price) |
| **Type** | Structured / tabular data |

**Typical features used:** suburb, number of rooms / bedrooms, bathrooms, car spaces, land size, building area, property type, distance from the city centre, and similar attributes.

> 💡 The project uses a `suburb_lookup.json` file to map each suburb to location-based information used during prediction.

---

## 🛠️ Tools and Technologies

| Category | Tools |
|----------|-------|
| **Language** | Python |
| **Data Analysis** | Pandas, NumPy |
| **Visualisation** | Matplotlib, Seaborn |
| **Machine Learning** | Scikit-learn (regression models) |
| **Model Persistence** | Pickle (`house_price_model.pkl`) |
| **Backend API** | FastAPI + Uvicorn (port `8000`) |
| **Frontend UI** | Streamlit (port `8501`) |
| **Containerisation** | Docker, Docker Compose |
| **CI/CD** | GitHub Actions |
| **Version Control** | Git and GitHub |

---

## 🔬 Methods and Key Insights

### Workflow

```
Raw Data → Cleaning → EDA → Feature Engineering → Model Training → Evaluation → Save Model → API → Web App
```

### Steps Followed

1. **Data Cleaning**: handled missing values, duplicates and outliers.
2. **Exploratory Data Analysis (EDA)**: studied price distribution and correlations between features and price.
3. **Feature Engineering**: encoded categorical variables and built a suburb lookup for location features.
4. **Model Training**: trained regression models and compared them.
5. **Evaluation**: measured each model on unseen test data.
6. **Deployment**: saved the best model and exposed it through an API and UI.

### Evaluation Metrics Used

| Metric | Meaning | What it tells us |
|--------|---------|------------------|
| **R² Score** | Share of price variance explained by the model | Closer to **1** is better |
| **MAE** (Mean Absolute Error) | Average absolute difference between predicted and actual price | Lower is better |
| **MSE** (Mean Squared Error) | Average of squared errors | Penalises large errors |
| **RMSE** (Root Mean Squared Error) | Square root of MSE, in the same unit as price | Lower is better |

### Model Comparison

> ⚠️ Replace the values below with the actual numbers from your notebook or training script.

| Model | R² Score | MAE | RMSE |
|-------|----------|-----|------|
| Linear Regression | `0.00` | `0.00` | `0.00` |
| Random Forest Regressor | `0.00` | `0.00` | `0.00` |
| Gradient Boosting / XGBoost | `0.00` | `0.00` | `0.00` |
| **Best model (selected)** | **`0.00`** | **`0.00`** | **`0.00`** |

### Key Insights

- 📍 **Location (suburb) has a major influence** on house price.
- 🛏️ **Number of rooms and property size** are strongly linked to price.
- 🌳 Ensemble and tree-based models usually capture non-linear patterns better than simple linear models.
- 🧹 Good data cleaning and feature engineering improve accuracy as much as the choice of algorithm.

---

## 📦 Output / Model

| Artifact | Description |
|----------|-------------|
| `backend/house_price_model.pkl` | The trained regression model used for predictions |
| `backend/suburb_lookup.json` | Suburb to location-feature mapping used at inference time |
| **REST API** | Receives property details and returns the predicted price |
| **Web App** | User-friendly interface to enter details and view the estimate |

**Input (example):** suburb, rooms, bathrooms, land size, property type, etc.
**Output (example):** `Estimated House Price: $ X,XXX,XXX`

---

## 🚀 How to Run This Project

### Prerequisites

- [Git](https://git-scm.com/)
- [Docker](https://www.docker.com/) and Docker Compose *(recommended method)*
- Python 3.10+ *(only for running without Docker)*

### Option 1: Run with Docker (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/kartik-lokare/House_Price_Pridection_AI_.git
cd House_Price_Pridection_AI_

# 2. Build and start both services
docker compose up --build
```

Then open:

| Service | URL |
|---------|-----|
| 🖥️ Frontend (Streamlit app) | http://localhost:8501 |
| ⚙️ Backend (API) | http://localhost:8000 |
| 📚 API docs (Swagger) | http://localhost:8000/docs |

To stop the app:

```bash
docker compose down
```

### Option 2: Run Locally (Without Docker)

```bash
# 1. Clone the repository
git clone https://github.com/kartik-lokare/House_Price_Pridection_AI_.git
cd House_Price_Pridection_AI_

# 2. Start the backend
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# 3. In a NEW terminal, start the frontend
cd frontend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
export BACKEND_URL=http://localhost:8000   # Windows (PowerShell): $env:BACKEND_URL="http://localhost:8000"
streamlit run app.py
```

> 📝 Adjust the file names (`main.py`, `app.py`) if your entry-point files are named differently.

---

## 📊 Results and Conclusion

### Results

- The final model predicts house prices with an **R² of `<!-- UPDATE -->`** and an **MAE of `<!-- UPDATE -->`** on unseen test data.
- The deployed app returns a prediction in **under a second**.
- The whole system starts with a single `docker compose up` command.

### Conclusion

This project shows how a machine learning model can move from a notebook to a **working, deployable product**. It gives users a fast, data-driven price estimate and demonstrates a complete ML workflow: data preparation, modelling, API development, UI design, containerisation and CI automation.

---

## 🔮 Future Work

- [ ] Add more features such as nearby schools, transport, crime rate and market trends
- [ ] Try advanced models (XGBoost, LightGBM, CatBoost, neural networks) with hyperparameter tuning
- [ ] Add model explainability (SHAP / feature-importance charts) to show *why* a price was predicted
- [ ] Show a price range (confidence interval) instead of a single value
- [ ] Add map-based location selection
- [ ] Retrain the model automatically on fresh data (MLOps pipeline)
- [ ] Deploy to the cloud (AWS / Azure / GCP / Render / Hugging Face Spaces)
- [ ] Add unit tests and API tests to the CI pipeline
- [ ] Store prediction history in a database

---

## 📁 Project Structure

```
House_Price_Pridection_AI_/
│
├── .github/workflows/        # CI/CD pipeline (GitHub Actions)
├── backend/                  # API + trained model
│   ├── house_price_model.pkl
│   ├── suburb_lookup.json
│   └── Dockerfile
├── frontend/                 # Streamlit web interface
│   └── Dockerfile
├── docker-compose.yml        # Runs backend + frontend together
└── README.md
```

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome!

1. Fork the repository
2. Create your branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📜 License

This project is open source. Add a `LICENSE` file (e.g. MIT) to specify usage terms.

---

## 👤 Author and Contact

**Kartik Lokare**

| | |
|---|---|
| 🐙 **GitHub** | [@kartik-lokare](https://github.com/kartik-lokare) |
| 💼 **LinkedIn** | `<!-- UPDATE: your LinkedIn URL -->` |
| 📧 **Email** | `<!-- UPDATE: your email -->` |

---

<div align="center">

⭐ **If you found this project helpful, please give it a star!** ⭐

*Made with ❤️ using Python and Machine Learning*

</div>
