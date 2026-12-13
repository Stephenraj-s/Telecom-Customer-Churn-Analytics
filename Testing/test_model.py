
import pandas as pd
import joblib

df = pd.read_csv("/content/Telco-Customer-Churn-cleaned.csv")

X = df.drop(columns=["customerID", "Churn"])

model = joblib.load("/content/best_churn_model.pkl")


def test_model_loaded():
    assert model is not None


def test_prediction_output():
    predictions = model.predict(X.head(5))
    assert len(predictions) == 5


def test_prediction_labels():
    predictions = model.predict(X.head(5))
    assert set(predictions).issubset({"Yes", "No"})


def test_prediction_probability():
    probabilities = model.predict_proba(X.head(5))
    assert probabilities.shape == (5, 2)
    assert ((probabilities >= 0) & (probabilities <= 1)).all()
