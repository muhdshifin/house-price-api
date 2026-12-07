import joblib
from schemas import PredictionInput , PredictionOutput
from fastapi import FastAPI

app = FastAPI(title= "house price prediction")
model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message" : "Welcome to the houise price prediction model"}

@app.post("/predict", response_model=PredictionOutput)
def predict(data:PredictionInput):
    house_size = data.house_size
    no_of_rooms = data.no_of_rooms
    prediction = model.predict([[house_size, no_of_rooms]])
    return {"house_price" : float(prediction[0])}