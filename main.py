from fastapi import FastAPI
import joblib

from entities import house_price_predictor as hpp

app = FastAPI()

prediction_model = joblib.load("regression.joblib")


@app.get("/")
def get_root():
    return "Hello World!"

@app.post("/predict")
def post_predict(house_specs: hpp.Inputs) -> hpp.Prediction:
    prediction = prediction_model.predict([[
        house_specs.size,
        house_specs.nb_rooms,
        house_specs.garden
    ]])
    
    return hpp.Prediction(y_pred=prediction)