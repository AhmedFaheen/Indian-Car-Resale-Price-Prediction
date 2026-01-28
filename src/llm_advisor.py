import requests
from typing import Dict

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
DEFAULT_MODEL = "llama3:8b"


class LLMAdvisor:
    def __init__(self, model_name: str = DEFAULT_MODEL):
        self.model_name = model_name

    def generate_explanation(self, inputs: Dict, predicted_price: float) -> str:
        messages = [
            {
                "role": "system",
                "content": (
                    "You are an expert Indian car resale advisor. "
                    "Explain machine learning price predictions clearly and simply."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Car details:\n"
                    f"- Vehicle age: {inputs['vehicle_age']} years\n"
                    f"- Kilometers driven: {inputs['km_driven']} km\n"
                    f"- Fuel type: {inputs['fuel_type']}\n"
                    f"- Transmission: {inputs['transmission_type']}\n"
                    f"- Seller type: {inputs['seller_type']}\n"
                    f"- Seats: {inputs['seats']}\n\n"
                    f"Predicted resale price: ₹{int(predicted_price)}\n\n"
                    f"Explain:\n"
                    f"1. Why the price is at this level\n"
                    f"2. What factors increased the price\n"
                    f"3. What factors reduced the price\n"
                    f"4. Whether this price seems reasonable in the Indian market\n\n"
                    f"Keep the explanation short, friendly, and easy to understand."
                )
            }
        ]

        payload = {
            "model": self.model_name,
            "messages": messages,
            "stream": False
        }

        try:
            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=120
            )
            response.raise_for_status()

            data = response.json()
            return data["message"]["content"].strip()

        except Exception as e:
            return (
                "AI Advisor is temporarily unavailable.\n\n"
                f"Reason: {e}\n\n"
                "The price prediction above is still valid."
            )


_advisor_instance = None


def get_ai_explanation(
    vehicle_age: int,
    km_driven: int,
    fuel_type: str,
    transmission_type: str,
    seller_type: str,
    seats: int,
    predicted_price: float,
    model_name: str = DEFAULT_MODEL
) -> str:
    global _advisor_instance

    if _advisor_instance is None:
        _advisor_instance = LLMAdvisor(model_name=model_name)

    inputs = {
        "vehicle_age": vehicle_age,
        "km_driven": km_driven,
        "fuel_type": fuel_type,
        "transmission_type": transmission_type,
        "seller_type": seller_type,
        "seats": seats
    }

    return _advisor_instance.generate_explanation(inputs, predicted_price)
