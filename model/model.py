
import joblib
import pandas as pd

# --------------------------------
# 1. Load trained model components
# --------------------------------

artifacts = joblib.load(
    "model/hotel_cancellation_artifacts.pkl"
)

preprocessor = artifacts["preprocessor"]
model = artifacts["model"]
threshold = artifacts["threshold"]
feature_columns = artifacts["feature_columns"]


# --------------------------------
# 2. Prediction function
# --------------------------------

def predict_cancellation(booking_data):

    # Convert booking details into DataFrame
    input_df = pd.DataFrame([booking_data])

    # Feature engineering
    input_df["total_nights"] = (
        input_df["stays_in_weekend_nights"] +
        input_df["stays_in_week_nights"]
    )

    input_df["total_guests"] = (
        input_df["adults"] +
        input_df["children"] +
        input_df["babies"]
    )

    input_df["is_family"] = (
        (input_df["children"] + input_df["babies"]) > 0
    ).astype(int)

    # Match the exact training feature order
    input_df = input_df.reindex(
        columns=feature_columns
    )

    # Apply fitted preprocessing
    processed_data = preprocessor.transform(input_df)

    # Calculate cancellation probability
    probability = model.predict_proba(
        processed_data
    )[0][1]

    # Apply selected threshold
    prediction = int(probability >= threshold)

    # Return prediction details
    return {
        "probability": round(probability * 100, 2),
        "prediction": prediction,
        "status": (
            "High Cancellation Risk"
            if prediction == 1
            else "Low Cancellation Risk"
        )
    }

if __name__ == "__main__":
    print("Model loaded successfully!")
    print("Model:", type(model).__name__)
    print("Threshold:", threshold)
    print("Number of features:", len(feature_columns))
    print("Features:", feature_columns)
