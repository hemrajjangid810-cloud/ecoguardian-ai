# import joblib
# from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parents[2]
# model = joblib.load(BASE_DIR / "climate_model.pkl")


# def predict_risk(data):

#     prediction = model.predict([[
#         data['temperature'],
#         data['humidity'],
#         data['rainfall'],
#         data['wind_speed'],
#         data['water_level']
#     ]])

#     return prediction[0]




from pathlib import Path
from functools import lru_cache

import joblib
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "climate_model.pkl"

PREDICTION_FIELDS = [
    "temperature",
    "humidity",
    "rainfall",
    "wind_speed",
    "water_level",
]


@lru_cache(maxsize=1)
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    return joblib.load(MODEL_PATH)


def predict_risk(data):
    model = load_model()

    # Use the same feature names and order used during model training.
    if hasattr(model, "feature_names_in_"):
        feature_names = list(model.feature_names_in_)
    else:
        feature_names = PREDICTION_FIELDS

    missing = [name for name in feature_names if name not in data]
    if missing:
        raise ValueError(f"Missing model features: {missing}")

    input_data = pd.DataFrame(
        [[float(data[name]) for name in feature_names]],
        columns=feature_names
    )

    prediction = model.predict(input_data)

    return str(prediction[0])
