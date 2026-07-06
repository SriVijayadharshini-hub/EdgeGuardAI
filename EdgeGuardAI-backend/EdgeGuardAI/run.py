from simulator.simulator import VehicleSimulator
from edge_ai.predict import EdgePredictor

simulator = VehicleSimulator()

predictor = EdgePredictor()

sensor_data = simulator.generate_sensor_data()

prediction = predictor.predict(sensor_data)

print("\n==============================")
print("Edge AI Prediction Result")
print("==============================\n")

for key, value in prediction.items():

    if key != "sensor_data":

        print(f"{key:20} : {value}")