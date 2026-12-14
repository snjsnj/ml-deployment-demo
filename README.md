# ML Deployment Demo

## Overview

This project demonstrates an end-to-end Machine Learning deployment workflow using:

- Python
- Scikit-learn
- FastAPI
- Pytest
- Docker
- Git
- GitHub
- GitHub Actions

The objective was to train a Machine Learning model, expose predictions through a REST API, validate requests, automate testing, containerise the application, and manage the solution using modern software engineering practices.

---

## Architecture

```text
Dataset
    ↓
Model Training
    ↓
RandomForestClassifier
    ↓
model_v1.pkl
    ↓
FastAPI
    ↓
REST API
    ↓
Swagger UI
    ↓
Docker Container
    ↓
GitHub Repository
    ↓
GitHub Actions
```

---

## Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Application development |
| Scikit-learn | Machine learning |
| FastAPI | API framework |
| Pydantic | Request validation |
| Pytest | Automated testing |
| Docker | Containerisation |
| Git | Version control |
| GitHub | Source control |
| GitHub Actions | CI/CD |

---

## Project Structure

```text
ml-deployment-demo
│
├── .github
│   └── workflows
│       └── ci.yml
│
├── app
│   ├── config.py
│   ├── logger.py
│   ├── main.py
│   ├── predictor.py
│   └── schema.py
│
├── models
│   └── model_v1.pkl
│
├── tests
│   └── test_api.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pytest.ini
├── requirements.txt
├── README.md
└── train.py
```

---

## Features

### Machine Learning

- Train a Random Forest classifier
- Evaluate model performance
- Save trained model as a deployment artefact
- Version models

### FastAPI Deployment

- Health endpoint
- Model info endpoint
- Prediction endpoint
- Swagger documentation

### Validation

- Pydantic request schemas
- Automatic validation responses
- Input quality checks

### Testing

- Automated API tests using pytest
- Health endpoint verification
- Prediction endpoint verification

### Docker

- Build reproducible container images
- Run application consistently across environments

### DevOps

- Git version control
- GitHub repository
- GitHub Actions CI/CD pipeline

---

## API Endpoints

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "healthy"
}
```

### Model Information

```http
GET /model-info
```

Example response:

```json
{
  "model_version": "1.0"
}
```

### Prediction

```http
POST /predict
```

Request:

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

Response:

```json
{
  "prediction": 0
}
```

---

## Running The Project

### Create Virtual Environment

```powershell
python -m venv venv
```

### Activate Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
pip install -r requirements.txt
```

### Train Model

```powershell
python train.py
```

### Run API

```powershell
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

---

## Running Tests

```powershell
pytest -v
```

Expected:

```text
2 passed
```

---

## Docker

### Build Image

```powershell
docker build -t ml-deployment-demo .
```

### View Images

```powershell
docker images
```

### Run Container

```powershell
docker run -p 8000:8000 ml-deployment-demo
```

Swagger:

```text
http://localhost:8000/docs
```

---

## Continuous Integration

GitHub Actions automatically:

1. Checks out code
2. Installs dependencies
3. Runs pytest
4. Reports success or failure

Workflow file:

```text
.github/workflows/ci.yml
```

---

## Screenshots

Add the following screenshots:

- Project structure
- Training output
- Pytest success
- Swagger UI
- Prediction example
- Docker build
- Docker container running
- GitHub Actions success

---

## Skills Demonstrated

- Machine Learning
- Model Deployment
- FastAPI
- REST APIs
- Request Validation
- Automated Testing
- Docker
- Git
- GitHub
- CI/CD

---

## Summary

Built an end-to-end Machine Learning deployment solution using Scikit-learn, FastAPI, Docker, Pytest, Git and GitHub Actions. The project trains a model, persists it using Joblib, exposes predictions through REST APIs, validates incoming requests, automates testing, and supports containerised deployment.