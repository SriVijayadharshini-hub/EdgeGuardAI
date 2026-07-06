import streamlit as st
from datetime import datetime


def show_mobile_notification(data):

    current_time = datetime.now().strftime("%I:%M %p")

    st.header("📱 Customer Mobile Notification")

    st.markdown(
        f"""
<div style="
max-width:380px;
margin:auto;
border-radius:28px;
background:#ffffff;
box-shadow:0px 8px 25px rgba(0,0,0,0.25);
padding:20px;
font-family:Arial;
">

<div style="display:flex;justify-content:space-between;font-size:13px;color:gray;">
<span>📶 5G</span>
<span>{current_time}</span>
<span>🔋 92%</span>
</div>

<hr>

<div style="display:flex;align-items:center;">

<div style="
width:55px;
height:55px;
border-radius:50%;
background:#0d6efd;
display:flex;
align-items:center;
justify-content:center;
font-size:28px;
color:white;
">
🚗
</div>

<div style="margin-left:15px;">

<b style="font-size:18px;">
EdgeGuard AI
</b>

<br>

<span style="color:gray;">
Vehicle Health Monitoring
</span>

</div>

</div>

<br>

<div style="
background:#fff4f4;
padding:15px;
border-radius:12px;
border-left:6px solid red;
">

<h4 style="color:red;margin:0;">
🚨 Cooling Pump Failure Detected
</h4>

<p>
Vehicle ID :
<b>{data["vehicle_id"]}</b>
</p>

<p>
Health Score :
<b>{data["health_score"]}%</b>
</p>

<p>
AI Confidence :
<b>{data["confidence"]}%</b>
</p>

<p>
Remaining Life :
<b>{data["remaining_life"]}</b>
</p>

</div>

<br>

<div style="
background:#f8f9fa;
padding:10px;
border-radius:10px;
">

⚠ Avoid long-distance driving.

<br>

🔧 Schedule service immediately.

</div>

<br>

<div style="
display:flex;
justify-content:space-between;
">

<button style="
background:#0d6efd;
color:white;
border:none;
padding:10px 18px;
border-radius:8px;
">
📅 Book Service
</button>

<button style="
background:#198754;
color:white;
border:none;
padding:10px 18px;
border-radius:8px;
">
📍 Navigate
</button>

</div>

</div>
""",
        unsafe_allow_html=True,
    )