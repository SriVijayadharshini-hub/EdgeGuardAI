import streamlit as st
import time
from datetime import datetime, timedelta


def show_event_timeline():

    st.header("📅 Vehicle Event Timeline")

    placeholder = st.empty()

    start = datetime.now()

    events = [

        ("📡 Live Sensor Data Received", "success"),

        ("🌡 Engine Temperature Rising", "warning"),

        ("⚠ Oil Pressure Dropping", "warning"),

        ("🤖 Edge AI Predicted Cooling Pump Failure", "error"),

        ("🩺 Diagnosis Agent Generated Report", "success"),

        ("📱 Customer Notification Sent", "success"),

        ("📅 Service Appointment Scheduled", "success"),

        ("🏭 Manufacturing Agent Updated Fleet Database", "success"),

        ("🛡 Security Verification Completed", "success"),

        ("✅ Workflow Completed", "success")

    ]

    timeline = ""

    for i, (event, level) in enumerate(events):

        event_time = (start + timedelta(seconds=i * 2)).strftime("%H:%M:%S")

        timeline += f"""
🕒 **{event_time}**

{event}

⬇️

"""

        with placeholder.container():

            st.markdown(timeline)

        time.sleep(0.8)

    st.success("Vehicle workflow completed successfully.")