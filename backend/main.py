from pathlib import Path
import json
from typing import Literal

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="House Price Prediction API")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "house_price_model.pkl"
LOOKUP_PATH = BASE_DIR / "suburb_lookup.json"

FEATURE_COLUMNS = [
    "Suburb",
    "Type",
    "Rooms",
    "Bathroom",
    "Car",
    "Landsize",
    "Distance",
    "BuildingArea",
    "YearBuilt",
    "Lattitude",
    "Longtitude"
]

model = None
suburb_lookup = {}


@app.on_event("startup")
def load_model():

    global model, suburb_lookup

    if not MODEL_PATH.exists():
        raise RuntimeError("Trained model file not found!")

    if not LOOKUP_PATH.exists():
        raise RuntimeError("Suburb lookup file not found!")

    model = joblib.load(MODEL_PATH)

    with open(LOOKUP_PATH) as file:
        suburb_lookup = json.load(file)


class HouseFeatures(BaseModel):

    suburb: str
    type: Literal["House", "Unit", "Townhouse"]
    rooms: float
    bathroom: float
    car: float
    landsize: float
    building_area: float | None = None
    year_built: float | None = None


@app.get("/")
def home():

    return {
        "message": "House Price Prediction API is running"
    }


@app.get("/health")
def health():

    return {
        "status": "OK",
        "model_loaded": model is not None
    }


@app.get("/suburbs")
def suburbs():

    return {
        "suburbs": sorted(suburb_lookup.keys())
    }


@app.post("/predict")
def predict(data: HouseFeatures):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    if data.suburb not in suburb_lookup:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown suburb: {data.suburb}"
        )

    place = suburb_lookup[data.suburb]

    building_area = data.building_area if data.building_area is not None else np.nan
    year_built = data.year_built if data.year_built is not None else np.nan

    input_data = pd.DataFrame(
        [[
            data.suburb,
            data.type,
            data.rooms,
            data.bathroom,
            data.car,
            data.landsize,
            place["Distance"],
            building_area,
            year_built,
            place["Lattitude"],
            place["Longtitude"]
        ]],
        columns=FEATURE_COLUMNS
    )

    try:

        prediction = model.predict(input_data)

        return {
            "predicted_price": float(np.expm1(prediction[0])),
            "currency": "AUD"
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
