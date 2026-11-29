from pathlib import Path

import pandas as pd

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score
)

from sklearn.model_selection import train_test_split


FEATURES = [
    "temperature",
    "rainfall",
    "humidity",
    "N",
    "P",
    "K",
    "ph",
    "month"
]


# ==========================================
# LOAD DATASET
# ==========================================

def load_crop_data():

    file_path = Path(__file__).resolve().parent / "Crop.csv"

    if not file_path.exists():

        raise FileNotFoundError(
            f"Crop dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    # Preserve canonical N, P, K column names.

    header_lookup = {
        str(column).strip().lower(): str(column).strip()
        for column in df.columns
    }

    required_headers = {

        "temperature": "temperature",
        "rainfall": "rainfall",
        "humidity": "humidity",

        "n": "N",
        "p": "P",
        "k": "K",

        "ph": "ph",
        "month": "month",
        "crop": "crop"

    }

    missing = [

        canonical

        for normalized, canonical in required_headers.items()

        if normalized not in header_lookup

    ]

    if missing:

        raise ValueError(
            f"Crop.csv is missing required columns: {missing}"
        )

    df = df.rename(
        columns={

            header_lookup[normalized]: canonical

            for normalized, canonical in required_headers.items()

        }
    )


    # Remove missing values.

    df = df.dropna(
        subset=FEATURES + ["crop"]
    ).copy()


    # Normalize crop names.

    df["crop"] = (
        df["crop"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    df = df[df["crop"].ne("")]


    # Convert numerical columns.

    for column in FEATURES:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )


    df = df.dropna(
        subset=FEATURES
    ).copy()


    df["month"] = df["month"].astype(int)


    if df.empty:

        raise ValueError(
            "Crop.csv has no usable rows."
        )


    if not df["month"].between(1, 12).all():

        raise ValueError(
            "Month must contain values from 1 to 12."
        )


    if df["crop"].nunique() < 2:

        raise ValueError(
            "At least two crop classes are required."
        )


    return df


# ==========================================
# RANDOM FOREST MODEL
# ==========================================

def _make_model():

    return RandomForestClassifier(

        n_estimators=500,

        max_depth=14,

        min_samples_leaf=2,

        class_weight="balanced_subsample",

        random_state=42,

        n_jobs=-1

    )


# ==========================================
# TRAIN AND VALIDATE
# ==========================================

def train_model():

    df = load_crop_data()

    X = df[FEATURES]

    y = df["crop"]


    class_counts = y.value_counts()

    if class_counts.min() < 2:

        raise ValueError(
            "Every crop needs at least 2 records "
            "for stratified validation."
        )


    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )


    # Validation model.

    validation_model = _make_model()

    validation_model.fit(
        X_train,
        y_train
    )


    predictions = validation_model.predict(
        X_test
    )


    accuracy = accuracy_score(
        y_test,
        predictions
    )


    balanced_accuracy = balanced_accuracy_score(
        y_test,
        predictions
    )


    # Production model trained on all records.

    production_model = _make_model()

    production_model.fit(
        X,
        y
    )


    return (
        production_model,
        accuracy,
        balanced_accuracy,
        df
    )


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    model, accuracy, balanced_accuracy, data = train_model()

    print("Dataset rows:", len(data))

    print("Crop classes:", data["crop"].nunique())

    print("Accuracy:", accuracy)

    print("Balanced Accuracy:", balanced_accuracy)