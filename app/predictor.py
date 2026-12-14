import joblib

from app.config import MODEL_PATH

model = joblib.load(MODEL_PATH)


def predict(features):

    prediction = model.predict([features])

    return int(prediction[0])