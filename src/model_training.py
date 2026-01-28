import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


DATA_PATH = "data/processed/cleaned_car_data.csv"
MODEL_PATH = "models/linear_regression_model.pkl"
FEATURES_PATH = "models/model_features.pkl"


def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def train_model(df: pd.DataFrame):
    X = df.drop("selling_price", axis=1)
    y = df["selling_price"]

    categorical_cols = X.select_dtypes(include="object").columns.tolist()

    X_encoded = pd.get_dummies(X, columns=categorical_cols, drop_first=True)

    X_train, X_test, y_train, y_test = train_test_split(
        X_encoded, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    r2 = r2_score(y_test, y_pred)

    print("MAE :", mae)
    print("RMSE:", rmse)
    print("R2  :", r2)

    return model, X_encoded.columns.tolist()


def save_artifacts(model, feature_columns):
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    joblib.dump(feature_columns, FEATURES_PATH)


def training_pipeline():
    df = load_data(DATA_PATH)
    model, feature_columns = train_model(df)
    save_artifacts(model, feature_columns)


if __name__ == "__main__":
    training_pipeline()
