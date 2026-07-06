from edge_ai.health_score import HealthScoreCalculator
from edge_ai.rul import RULEstimator

class EdgePredictor:

    def predict(self, sensor_data):

        temperature = sensor_data["engine_temperature"]
        battery = sensor_data["battery_voltage"]
        vibration = sensor_data["vibration"]
        oil_pressure = sensor_data["oil_pressure"]

        calculator = HealthScoreCalculator()
        health_score = calculator.calculate(sensor_data)

        rul = RULEstimator()
        remaining_life = rul.estimate(health_score)

        prediction = "Healthy"
        confidence = 98
        remaining_life = "30 Days"

        if temperature > 95 and vibration > 0.8:

            prediction = "Cooling Pump Failure"
            confidence = 95
            

        elif battery < 11.9:

            prediction = "Battery Failure"
            confidence = 91
            

        elif oil_pressure < 35:

            prediction = "Low Oil Pressure"
            confidence = 89
           

        elif temperature > 90:

            prediction = "Engine Overheating"
            confidence = 87
           

        return {

            "vehicle_id": sensor_data["vehicle_id"],

            "prediction": prediction,

            "confidence": confidence,

            "health_score": health_score,

            "remaining_life": remaining_life,

            "sensor_data": sensor_data

        }