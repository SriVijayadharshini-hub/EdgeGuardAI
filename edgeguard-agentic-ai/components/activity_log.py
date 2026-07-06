import streamlit as st
import time
from datetime import datetime, timedelta


def show_activity_log():

    st.header("🖥 Live AI Agent Activity Log")

    placeholder = st.empty()

    start = datetime.now()

    logs = [

        ("INFO", "Master Agent received vehicle telemetry"),

        ("INFO", "Sensor validation completed"),

        ("SUCCESS", "Diagnosis Agent identified abnormal vibration"),

        ("SUCCESS", "Cooling Pump Failure predicted"),

        ("INFO", "Customer Agent preparing notification"),

        ("SUCCESS", "Push notification sent"),

        ("SUCCESS", "Scheduling Agent booked service"),

        ("SUCCESS", "Manufacturing Agent updated fleet intelligence"),

        ("SUCCESS", "UEBA Security Agent verified workflow"),

        ("SUCCESS", "Workflow completed successfully")

    ]

    history = ""

    for i, (level, message) in enumerate(logs):

        timestamp = (
            start +
            timedelta(seconds=i)
        ).strftime("%H:%M:%S")

        if level == "SUCCESS":
            icon = "🟢"

        elif level == "INFO":
            icon = "🔵"

        else:
            icon = "🔴"

        history += f"[{timestamp}] {icon} {level:<8} {message}\n"

        placeholder.code(history)

        time.sleep(0.6)

    st.success("✔ All AI Agents executed successfully.")