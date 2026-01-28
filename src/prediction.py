import pandas as pd
import joblib
from typing import Dict


MODEL_PATH = "models/linear_regression_model.pkl"
FEATURES_PATH = "models/model_features.pkl"


class CarPricePredictor:
    def __init__(self):
        self.model = joblib.load(MODEL_PATH)
        self.feature_columns = joblib.load(FEATURES_PATH)

    def _prepare_input(self, input_data: Dict) -> pd.DataFrame:
        """
        Converts raw user input into model-ready DataFrame
        """

        df = pd.DataFrame([input_data])

        df_encoded = pd.get_dummies(df)
        df_encoded = df_encoded.reindex(
            columns=self.feature_columns,
            fill_value=0
        )

        return df_encoded

    def predict(self, input_data: Dict) -> float:
        """
        Returns predicted resale price
        """

        X = self._prepare_input(input_data)
        prediction = self.model.predict(X)[0]

        return float(prediction)


# Convenience function for Streamlit
_predictor_instance = None

def predict_car_price(
    vehicle_age: int,
    km_driven: int,
    fuel_type: str,
    transmission_type: str,
    seller_type: str,
    seats: int
) -> float:
    global _predictor_instance

    if _predictor_instance is None:
        _predictor_instance = CarPricePredictor()

    input_data = {
        "vehicle_age": vehicle_age,
        "km_driven": km_driven,
        "fuel_type": fuel_type,
        "transmission_type": transmission_type,
        "seller_type": seller_type,
        "seats": seats
    }

    return _predictor_instance.predict(input_data)
