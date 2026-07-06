from fastapi import FastAPI

from simulator.simulator import VehicleSimulator
from edge_ai.predict import EdgePredictor

app = FastAPI(
    title="EdgeGuard AI Backend",
    version="1.0"
)

simulator = VehicleSimulator()
predictor = EdgePredictor()


@app.get("/")
def home():

    return {
        "message": "EdgeGuard AI Backend Running"
    }


@app.post("/predict")
def predict_vehicle():

    sensor_data = simulator.generate_sensor_data()

    prediction = predictor.predict(sensor_data)

    return prediction