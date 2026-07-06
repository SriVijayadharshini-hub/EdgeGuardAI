class HealthScoreCalculator:

    def calculate(self, sensor_data):

        score = 100

        # Engine Temperature
        if sensor_data["engine_temperature"] > 95:
            score -= 20
        elif sensor_data["engine_temperature"] > 90:
            score -= 10

        # Battery Voltage
        if sensor_data["battery_voltage"] < 12:
            score -= 10

        # Vibration
        if sensor_data["vibration"] > 0.8:
            score -= 15

        # Oil Pressure
        if sensor_data["oil_pressure"] < 35:
            score -= 15

        # Coolant Level
        if sensor_data["coolant_level"] < 50:
            score -= 15

        # Fuel Level
        if sensor_data["fuel_level"] < 20:
            score -= 5

        if score < 0:
            score = 0

        return score