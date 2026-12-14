from pyexpat import features

from fastapi import FastAPI

from app.predictor import predict
from app.schema import PredictionRequest
from app.config import MODEL_VERSION

from app.logger import logger

app = FastAPI(
    title="ML Deployment Demo",
    version=MODEL_VERSION
)


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get("/model-info")
def model_info():

    return {
        "model_version": MODEL_VERSION
    }


@app.post("/predict")
def predict_endpoint(data: PredictionRequest):

    features = [
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]

    #prediction = predict(features)
    logger.info("Prediction request received")

    prediction = predict(features)

    logger.info(f"Prediction generated: {prediction}")

    return {
        "prediction": prediction
    }