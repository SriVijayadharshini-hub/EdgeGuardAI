import random
import streamlit as st
import pandas as pd


# ==========================================================
# INITIALIZE VEHICLE
# ==========================================================

def initialize_vehicle():

    if "vehicle_data" not in st.session_state:

        st.session_state.vehicle_data = {

            "speed": 0,
            "rpm": 0,
            "temperature": 28.0,
            "battery": 12.60,
            "oil_pressure": 48,
            "gear": "P",

            "engine_running": False,
            "analysis_mode": False,

            "engine_time": 0,

            "health": 100,

            "status": "OFFLINE"

        }

    else:

        defaults = {

            "speed": 0,
            "rpm": 0,
            "temperature": 28.0,
            "battery": 12.60,
            "oil_pressure": 48,
            "gear": "P",

            "engine_running": False,
            "analysis_mode": False,

            "engine_time": 0,

            "health": 100,

            "status": "OFFLINE"

        }

        for k, v in defaults.items():

            if k not in st.session_state.vehicle_data:
                st.session_state.vehicle_data[k] = v

    if "sensor_history" not in st.session_state:

        st.session_state.sensor_history = pd.DataFrame(
            columns=[
                "Temperature",
                "RPM",
                "Oil Pressure",
                "Battery",
                "Speed",
                "Health",
                "Vibration"
            ]
        )


# ==========================================================
# HEALTH
# ==========================================================

def calculate_health(data):

    health = 100

    if data["temperature"] > 90:
        health -= (data["temperature"] - 90) * 1.5

    if data["oil_pressure"] < 40:
        health -= (40 - data["oil_pressure"]) * 2

    if data["battery"] < 12.2:
        health -= (12.2 - data["battery"]) * 25

    health = max(15, min(100, round(health)))

    data["health"] = health


# ==========================================================
# UPDATE WORKFLOW
# ==========================================================

def update_workflow(data):

    if not data["engine_running"]:

        st.session_state.workflow_stage = "OFFLINE"

    elif data["temperature"] >= 108 or data["oil_pressure"] <= 25:

        st.session_state.workflow_stage = "CRITICAL"

    elif data["temperature"] >= 98 or data["oil_pressure"] <= 35:

        st.session_state.workflow_stage = "WARNING"

    elif data["analysis_mode"]:

        st.session_state.workflow_stage = "ANALYZING"

    else:

        st.session_state.workflow_stage = "RUNNING"


# ==========================================================
# ECU SIMULATOR
# ==========================================================

def update_vehicle_data():

    initialize_vehicle()

    data = st.session_state.vehicle_data

    # ---------------- ENGINE OFF ---------------- #

    if not data["engine_running"]:

        data["speed"] = 0
        data["rpm"] = 0
        data["gear"] = "P"
        data["temperature"] = 28.0
        data["battery"] = 12.60
        data["oil_pressure"] = 48
        data["engine_time"] = 0
        data["health"] = 100
        data["status"] = "OFFLINE"

        update_workflow(data)

        return data

    # ---------------- RUNNING ---------------- #

    data["engine_time"] += 1

    t = data["engine_time"]

    # ---------------- Stage 1 ---------------- #

    if t <= 10:

        data["gear"] = "P"

        data["speed"] = random.randint(0, 3)

        data["rpm"] = random.randint(750, 900)

        data["temperature"] += random.uniform(1.5, 2.5)

        data["oil_pressure"] = random.randint(46, 48)

        data["battery"] -= random.uniform(0.001, 0.003)

    # ---------------- Stage 2 ---------------- #

    elif t <= 25:

        data["gear"] = "1"

        data["speed"] += random.randint(1, 3)

        data["rpm"] += random.randint(60, 120)

        data["temperature"] += random.uniform(0.8, 1.2)

        data["oil_pressure"] -= random.randint(0, 1)

        data["battery"] -= random.uniform(0.002, 0.004)

    # ---------------- Stage 3 ---------------- #

    elif t <= 45:

        data["gear"] = "2"

        data["speed"] += random.randint(2, 4)

        data["rpm"] += random.randint(80, 120)

        data["temperature"] += random.uniform(0.6, 0.9)

        data["oil_pressure"] -= random.randint(0, 1)

        data["battery"] -= random.uniform(0.003, 0.005)

    # ---------------- Stage 4 ---------------- #

    elif t <= 70:

        data["gear"] = "3"

        data["speed"] += random.randint(1, 2)

        data["rpm"] += random.randint(70, 100)

        data["temperature"] += random.uniform(0.7, 1.0)

        data["oil_pressure"] -= random.randint(1, 2)

        data["battery"] -= random.uniform(0.003, 0.006)

    # ---------------- Stage 5 ---------------- #

    else:

        data["gear"] = "D"

        data["speed"] += random.randint(0, 2)

        data["rpm"] += random.randint(60, 100)

        data["temperature"] += random.uniform(0.8, 1.3)

        data["oil_pressure"] -= random.randint(1, 2)

        data["battery"] -= random.uniform(0.004, 0.007)

    # ---------------- LIMITS ---------------- #

    data["speed"] = min(60, data["speed"])

    data["rpm"] = min(3500, data["rpm"])

    data["temperature"] = round(min(112, data["temperature"]), 1)

    data["battery"] = round(max(11.8, data["battery"]), 2)

    data["oil_pressure"] = max(18, data["oil_pressure"])

    # ---------------- AI MODE ---------------- #

    if data["analysis_mode"]:

        data["speed"] = min(70, data["speed"] + 2)

        data["rpm"] = min(3800, data["rpm"] + 100)

        data["temperature"] = round(
            min(115, data["temperature"] + 0.4),
            1
        )

        data["oil_pressure"] = max(
            16,
            data["oil_pressure"] - 1
        )

    # ---------------- HEALTH ---------------- #

    calculate_health(data)

    if data["health"] >= 90:
        data["status"] = "Healthy"

    elif data["health"] >= 70:
        data["status"] = "Warning"

    else:
        data["status"] = "Critical"

    update_workflow(data)

    st.session_state.vehicle_data = data

    return data