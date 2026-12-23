import joblib
import pandas as pd

from django.conf import settings


MODEL_PATH = (
    settings.BASE_DIR
    / "models"
    / "ridge_gpa_pipeline.joblib"
)

FEATURE_NAMES = [
    "Study_Hours_Per_Day",
    "Sleep_Hours_Per_Day",
    "Physical_Activity_Hours_Per_Day",
    "Social_Hours_Per_Day",
    "Extracurricular_Hours_Per_Day",
]


def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"ML model file not found: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)


def predict_gpa(input_values):

    model = load_model()

    input_data = pd.DataFrame(
        [input_values],
        columns=FEATURE_NAMES
    )

    prediction = model.predict(input_data)

    return float(prediction[0])