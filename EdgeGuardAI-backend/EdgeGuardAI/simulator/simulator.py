import random


class VehicleSimulator:

    def generate_sensor_data(self):

        data = {

            "vehicle_id": "CAR001",

            "engine_temperature": round(random.uniform(75, 105), 1),

            "battery_voltage": round(random.uniform(11.5, 12.8), 2),

            "motor_current": round(random.uniform(10, 30), 1),

            "vibration": round(random.uniform(0.2, 1.2), 2),

            "oil_pressure": round(random.uniform(30, 55), 1),

            "vehicle_speed": round(random.uniform(0, 120), 1),

            "coolant_level": round(random.uniform(45, 100), 1),

            "fuel_level": round(random.uniform(10, 100), 1),

            "ambient_temperature": round(random.uniform(22, 40), 1)

        }

        return data