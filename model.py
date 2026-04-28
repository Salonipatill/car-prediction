import pandas as pd
import pickle
import os
from sklearn.ensemble import RandomForestRegressor

model = None
columns = None

MODEL_PATH = "app/model.pkl"
COLUMNS_PATH = "app/columns.pkl"
DATA_PATH = "app/cardekho_data.csv"


# ---------------- TRAIN MODEL ----------------
def train_model():
    df = pd.read_csv(DATA_PATH)

    X = df.drop("Selling_Price", axis=1)
    y = df["Selling_Price"]

    # One-hot encoding
    X = pd.get_dummies(X)

    global columns
    columns = X.columns

    model_local = RandomForestRegressor(n_estimators=100, random_state=42)
    model_local.fit(X, y)

    # Save model
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model_local, f)

    with open(COLUMNS_PATH, "wb") as f:
        pickle.dump(columns, f)

    return model_local


# ---------------- LOAD ----------------
def load_artifacts():
    global model, columns

    if os.path.exists(MODEL_PATH) and os.path.exists(COLUMNS_PATH):
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)

        with open(COLUMNS_PATH, "rb") as f:
            columns = pickle.load(f)
    else:
        model = train_model()


# ---------------- PREPROCESS ----------------
def preprocess_input(data: dict):
    df = pd.DataFrame([data])

    df = pd.get_dummies(df)

    for col in columns:
        if col not in df:
            df[col] = 0

    df = df[columns]

    return df


# ---------------- PREDICT ----------------
def predict_price(data: dict):
    global model

    processed = preprocess_input(data)
    prediction = model.predict(processed)[0]

    return round(float(prediction), 2)