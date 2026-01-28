import pandas as pd
import os


RAW_DATA_PATH = "data/raw/cardekho_dataset.csv"
PROCESSED_DATA_PATH = "data/processed/cleaned_car_data.csv"


def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop(columns=["Unnamed: 0", "car_name"], errors="ignore")
    df = df.dropna()
    df = df.drop_duplicates()

    if df["mileage"].dtype == "object":
        df["mileage"] = df["mileage"].str.replace(" kmpl", "", regex=False)
        df["mileage"] = pd.to_numeric(df["mileage"], errors="coerce")

    if df["engine"].dtype == "object":
        df["engine"] = df["engine"].str.replace(" CC", "", regex=False)
        df["engine"] = pd.to_numeric(df["engine"], errors="coerce")

    if df["max_power"].dtype == "object":
        df["max_power"] = df["max_power"].str.replace(" bhp", "", regex=False)
        df["max_power"] = pd.to_numeric(df["max_power"], errors="coerce")

    df = df.dropna()

    df = df[
        (df["selling_price"] >= 50000) &
        (df["selling_price"] <= 2500000)
    ]

    df = df[
        (df["vehicle_age"] >= 0) &
        (df["vehicle_age"] <= 25)
    ]

    return df


def save_data(df: pd.DataFrame, path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)


def preprocess_pipeline():
    df = load_data(RAW_DATA_PATH)
    df = clean_data(df)
    save_data(df, PROCESSED_DATA_PATH)


if __name__ == "__main__":
    preprocess_pipeline()
