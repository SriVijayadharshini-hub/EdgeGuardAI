from components.styles import load_css
import streamlit as st
import pandas as pd
import time

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="EdgeGuard AI",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()



# ==========================================================
# SESSION STATE (Workflow Engine)
# ==========================================================



if "vehicle_started" not in st.session_state:
    st.session_state.vehicle_started = False

if "analysis_started" not in st.session_state:
    st.session_state.analysis_started = False

if "analysis_completed" not in st.session_state:
    st.session_state.analysis_completed = False

if "workflow_completed" not in st.session_state:
    st.session_state.workflow_completed = False

if "vehicle_status" not in st.session_state:
    st.session_state.vehicle_status = "OFFLINE"

if "workflow_stage" not in st.session_state:
    st.session_state.workflow_stage = "OFFLINE"

# ==========================================================
# COMPONENT IMPORTS
# ==========================================================


from components.sidebar import show_sidebar
from components.overview import show_overview

from components.vehicle_dashboard import show_vehicle_dashboard
from components.vehicle_startup import vehicle_startup
from components.live_sensors import show_live_sensors

from components.startup import start_vehicle_analysis

from components.health import show_vehicle_health
from components.health_gauge import show_health_gauge
from components.vehicle_status import show_vehicle_status

from components.prediction import show_failure_prediction
from components.diagnosis import show_diagnosis

from components.mobile_notification_v2 import show_mobile_notification

from components.scheduling import show_service_appointment
from components.manufacturing import show_manufacturing
from components.security import show_security_dashboard

from components.activity_log import show_activity_log
from components.event_timeline import show_event_timeline

from components.executive import show_executive_dashboard
from components.executive_analytics import show_executive_analytics

from components.ai_workflow import show_ai_workflow


from components.workflow_tracker import show_workflow_tracker
from components.sensor_charts import show_sensor_charts
# ==========================================================
# SIDEBAR
# ==========================================================

show_sidebar()

# ==========================================================
# PROJECT OVERVIEW
# ==========================================================

show_overview()

show_workflow_tracker()

st.divider()

st.markdown("""
<div style='
padding:25px;
border-radius:18px;
background:linear-gradient(90deg,#0F172A,#1D4ED8,#06B6D4);
text-align:center;
box-shadow:0 0 20px rgba(0,212,255,.3);
'>

<h1 style='color:white;'>🚗 EdgeGuard AI</h1>

<h3 style='color:white;'>
Autonomous Multi-Agent Predictive Maintenance Platform
</h3>

<p style='color:white;'>

Real-Time Monitoring • AI Diagnosis • Fleet Intelligence • Smart Scheduling

</p>

</div>
""", unsafe_allow_html=True)
st.caption("Intelligent Predictive Maintenance & Autonomous Service Orchestration")

# ==========================================================
# LIVE VEHICLE DASHBOARD
# ==========================================================

st.divider()

show_vehicle_dashboard()

st.divider()


# ==========================================================
# VEHICLE STATUS
# ==========================================================


if st.session_state.vehicle_started:

    vehicle_startup()

    st.session_state.vehicle_status = "RUNNING"
    
    st.session_state.workflow_stage = "RUNNING"

    st.divider()

    show_live_sensors()
    

    st.divider()

    


    st.divider()



    





# ==========================================================
# ANALYZE VEHICLE
# ==========================================================
if not st.session_state.analysis_started:

    st.info("Vehicle is running and ready for AI diagnosis.")

    if st.button(
        "🔍 Analyze Vehicle",
        type="primary",
        use_container_width=True
    ):

        st.session_state.analysis_started = True
        st.session_state.vehicle_status = "ANALYZING"

        st.session_state.workflow_stage = "ANALYZING"

        st.rerun()

data = None

if st.session_state.analysis_started:

    data = start_vehicle_analysis()
    show_sensor_charts()

    st.session_state.analysis_completed = True

    st.session_state.vehicle_status = "COMPLETED"

# ==========================================================
# AI WORKFLOW OUTPUT
# ==========================================================

if st.session_state.analysis_completed and data:

    show_ai_workflow()

    show_vehicle_health(data)

    show_health_gauge(data)

    show_vehicle_status()

    show_failure_prediction(data)

    st.session_state.workflow_stage = "DIAGNOSIS"

    show_diagnosis(data)

    show_mobile_notification(data)

    if st.session_state.get("open_service", False):
        st.success("📅 Opened from Mobile Notification")

    st.session_state.workflow_stage = "SCHEDULING"
    show_service_appointment(data)

    st.session_state.workflow_stage = "MANUFACTURING"
    show_manufacturing(data)

    st.session_state.workflow_stage = "SECURITY"
    show_security_dashboard(data)

    show_activity_log()

    show_event_timeline()

# ==========================================================
# FLEET ANALYTICS
# ==========================================================

st.divider()

st.header("🚗 Fleet Health Monitoring")

fleet_data = [
    {"Vehicle":"CAR001","Prediction":"Cooling Pump Failure","Health":71,"Confidence":94},
    {"Vehicle":"CAR002","Prediction":"Brake Pad Wear","Health":91,"Confidence":88},
    {"Vehicle":"CAR003","Prediction":"Battery Degradation","Health":44,"Confidence":96},
    {"Vehicle":"CAR004","Prediction":"Engine Oil Low","Health":67,"Confidence":83},
    {"Vehicle":"CAR005","Prediction":"Healthy","Health":98,"Confidence":99},
    {"Vehicle":"CAR006","Prediction":"Cooling Pump Failure","Health":73,"Confidence":92},
    {"Vehicle":"CAR007","Prediction":"Brake Wear","Health":59,"Confidence":90},
    {"Vehicle":"CAR008","Prediction":"Healthy","Health":95,"Confidence":98}
]

fleet_df = pd.DataFrame(fleet_data)

fleet_df["Status"] = fleet_df["Health"].apply(
    lambda x:
    "🟢 Healthy" if x >= 80 else
    "🟠 Warning" if x >= 60 else
    "🔴 Critical"
)

total = len(fleet_df)
healthy = len(fleet_df[fleet_df["Health"] >= 80])
warning = len(fleet_df[(fleet_df["Health"] >= 60) & (fleet_df["Health"] < 80)])
critical = len(fleet_df[fleet_df["Health"] < 60])
average = round(fleet_df["Health"].mean(), 1)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("🚗 Total Vehicles", total)

with c2:
    st.metric("🟢 Healthy", healthy)

with c3:
    st.metric("🟠 Warning", warning)

with c4:
    st.metric("🔴 Critical", critical)

st.metric(
    "📈 Average Fleet Health",
    f"{average}%"
)

st.subheader("Fleet Status")

st.dataframe(
    fleet_df,
    use_container_width=True
)

# ==========================================================
# FLEET FAILURE DISTRIBUTION
# ==========================================================

st.divider()

st.subheader("📊 Fleet Failure Distribution")

failure_data = {
    "Cooling Pump":183,
    "Brake System":94,
    "Battery":67,
    "Engine Oil":42,
    "Sensors":28
}

st.bar_chart(failure_data)

# ==========================================================
# RECOMMENDED MAINTENANCE
# ==========================================================

if data:

    st.divider()

    st.header("🔧 Recommended Maintenance")

    left, right = st.columns([2,1])

    with left:

        st.markdown("""
### Required Maintenance

✅ Replace Cooling Pump

✅ Flush & Refill Coolant

✅ Inspect Cooling Hoses

✅ Inspect Drive Belt

✅ Check Thermostat

✅ Perform Engine Temperature Test
""")

    with right:

        st.metric(
            "Estimated Cost",
            "₹3,500"
        )

        st.metric(
            "Repair Time",
            "3 Hours"
        )

        st.error("Priority : HIGH")

# ==========================================================
# EXECUTIVE DASHBOARD
# ==========================================================

if data:

    st.divider()

    st.session_state.workflow_stage = "COMPLETED"

    show_executive_dashboard(data)

    show_executive_analytics()

# ==========================================================
# FUTURE EXTENSIONS (Upcoming Modules)
# ==========================================================

# MQTT Live Vehicle Streaming
# Kafka Event Pipeline
# Firebase Push Notification
# Digital Twin Dashboard
# WebSocket Live Updates
# Fleet Database Integration
# Predictive Analytics using Historical Data
# LLM-based Maintenance Assistant

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown("""
<div style="text-align:center;color:gray">

### 🚗 EdgeGuard AI

Autonomous Multi-Agent Predictive Maintenance Platform

Version 2.0

Built with

🐍 Python | ⚡ FastAPI | 📊 Streamlit | 🤖 Gemini AI

© 2026 EdgeGuard AI

</div>
""", unsafe_allow_html=True)


st.divider()

st.header("🔄 System Controls")

if st.button(
    "🔄 Reset Vehicle Workflow",
    use_container_width=True
):

    st.session_state.vehicle_started = False
    st.session_state.analysis_started = False
    st.session_state.analysis_completed = False
    st.session_state.workflow_completed = False
    st.session_state.pop("sensor_history", None)
    st.session_state.notification_sent = False
    st.session_state.notification_open = False
    st.session_state.open_service = False
    st.session_state.vehicle_status = "OFFLINE"
    st.session_state.workflow_stage = "OFFLINE"

    st.success("Vehicle workflow has been reset.")

    time.sleep(1)

    st.rerun()
