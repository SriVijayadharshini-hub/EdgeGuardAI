import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import time


# ==========================================================
# LIVE SENSOR ANALYTICS
# =============================
def show_sensor_charts():

    if "vehicle_data" not in st.session_state:
        return

    data = st.session_state.vehicle_data

    # ------------------------------------------------------
    # Check Engine Status
    # ------------------------------------------------------

    if not st.session_state.get("vehicle_started", False):
        return

    if data is None:
        return

    st.header("📈 Live Edge AI Sensor Analytics")

    # ------------------------------------------------------
    # Initialize Sensor History
    # ------------------------------------------------------

    if "sensor_history" not in st.session_state:

        st.session_state.sensor_history = pd.DataFrame(
            columns=[
                "Temperature",
                "RPM",
                "Battery",
                "Oil",
                "Speed",
                "Health",
                "Vibration",
                "Confidence"
            ]
        )

    history = st.session_state.sensor_history

    # ------------------------------------------------------
    # Simulated Progressive Health Calculation
    # ------------------------------------------------------

    temp = data["temperature"]
    rpm = data["rpm"]
    battery = data["battery"]
    oil = data["oil_pressure"]
    speed = data["speed"]

    vibration = round(rpm / 2200, 2)

    health = 100

    if temp > 70:
        health -= (temp - 70) * 0.9

    if battery < 12.2:
        health -= (12.2 - battery) * 20

    if oil < 38:
        health -= (38 - oil) * 2

    if vibration > 0.55:
        health -= vibration * 12

    health = max(28, min(100, int(health)))

    # ------------------------------------------------------
    # AI Prediction Confidence
    # ------------------------------------------------------

    confidence = 65

    if temp > 85:
        confidence += 10

    if temp > 95:
        confidence += 8

    if oil < 36:
        confidence += 8

    if battery < 12.1:
        confidence += 5

    confidence = min(confidence, 98)

    # ------------------------------------------------------
    # Store Current Sample
    # ------------------------------------------------------

    new_row = pd.DataFrame([{

        "Temperature": temp,

        "RPM": rpm,

        "Battery": battery,

        "Oil": oil,

        "Speed": speed,

        "Health": health,

        "Vibration": vibration,

        "Confidence": confidence

    }])

    history = pd.concat(
        [history, new_row],
        ignore_index=True
    )

    if len(history) > 50:
        history = history.tail(50).reset_index(drop=True)

    st.session_state.sensor_history = history

    x = list(range(1, len(history) + 1))

    # ======================================================
    # Live KPIs
    # ======================================================

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "🌡 Engine Temp",
            f"{temp:.1f} °C",
            delta=f"{temp-history.iloc[-2]['Temperature']:.1f} °C"
            if len(history) > 1 else None
        )

    with c2:

        st.metric(
            "⚙ Engine RPM",
            f"{rpm}",
            delta=f"{rpm-history.iloc[-2]['RPM']}"
            if len(history) > 1 else None
        )

    with c3:

        st.metric(
            "🛢 Oil Pressure",
            f"{oil:.1f} PSI",
            delta=f"{oil-history.iloc[-2]['Oil']:.1f}"
            if len(history) > 1 else None
        )

    with c4:

        st.metric(
            "❤️ Vehicle Health",
            f"{health}%",
            delta=f"{health-history.iloc[-2]['Health']}"
            if len(history) > 1 else None
        )

    st.divider()

    # ======================================================
    # Overall Vehicle Status Banner
    # ======================================================

    if health >= 85:

        st.success(
            "🟢 Vehicle Status : HEALTHY | Edge AI reports all systems operating normally."
        )

    elif health >= 70:

        st.warning(
            "🟡 Vehicle Status : WARNING | Minor anomalies detected. Continue monitoring."
        )

    elif health >= 50:

        st.warning(
            "🟠 Vehicle Status : HIGH RISK | Cooling system efficiency decreasing."
        )

    else:

        st.error(
            "🔴 Vehicle Status : CRITICAL | Immediate maintenance recommended."
        )

    # ======================================================
    # AI Summary
    # ======================================================

    with st.expander("🤖 Edge AI Live Analysis", expanded=True):

        st.markdown(f"""
### Current Analysis

| Parameter | Status |
|-----------|--------|
| Engine Temperature | **{temp:.1f} °C** |
| Battery Voltage | **{battery:.2f} V** |
| Engine RPM | **{rpm}** |
| Oil Pressure | **{oil:.1f} PSI** |
| Engine Vibration | **{vibration:.2f} g** |
| Prediction Confidence | **{confidence}%** |
| Overall Health | **{health}%** |

Edge AI is continuously analysing all onboard systems and updating predictions every second.
""")

    st.divider()

    # ======================================================
    # PART 2 STARTS FROM HERE
    # (Live Plotly Dashboard)
    # ======================================================

    # ======================================================
    # MAIN LIVE DASHBOARD
    # ======================================================

    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=(

            "🌡 Engine Temperature",

            "🛢 Oil Pressure",

            "🔋 Battery Voltage",

            "❤️ Vehicle Health"

        )
    )

    # ---------------- Temperature ----------------

    fig.add_trace(

        go.Scatter(

            x=x,

            y=history["Temperature"],

            mode="lines+markers",

            name="Temperature",

            line=dict(color="#ff4b4b", width=3),

            marker=dict(size=6)

        ),

        row=1,

        col=1

    )

    # Warning Line

    fig.add_hline(

        y=95,

        line_dash="dash",

        line_color="orange",

        row=1,

        col=1

    )

    # Critical Line

    fig.add_hline(

        y=105,

        line_dash="dot",

        line_color="red",

        row=1,

        col=1

    )

    # ---------------- Oil Pressure ----------------

    fig.add_trace(

        go.Scatter(

            x=x,

            y=history["Oil"],

            mode="lines+markers",

            name="Oil Pressure",

            line=dict(color="#00d4ff", width=3)

        ),

        row=1,

        col=2

    )

    fig.add_hline(

        y=38,

        line_dash="dash",

        line_color="orange",

        row=1,

        col=2

    )

    fig.add_hline(

        y=30,

        line_dash="dot",

        line_color="red",

        row=1,

        col=2

    )

    # ---------------- Battery ----------------

    fig.add_trace(

        go.Scatter(

            x=x,

            y=history["Battery"],

            mode="lines+markers",

            name="Battery",

            line=dict(color="#00ff99", width=3)

        ),

        row=2,

        col=1

    )

    fig.add_hline(

        y=12.2,

        line_dash="dash",

        line_color="orange",

        row=2,

        col=1

    )

    # ---------------- Health ----------------

    fig.add_trace(

        go.Scatter(

            x=x,

            y=history["Health"],

            mode="lines+markers",

            fill="tozeroy",

            name="Health",

            line=dict(color="#00ff00", width=4)

        ),

        row=2,

        col=2

    )

    fig.add_hline(

        y=80,

        line_dash="dash",

        line_color="orange",

        row=2,

        col=2

    )

    fig.add_hline(

        y=60,

        line_dash="dot",

        line_color="red",

        row=2,

        col=2

    )

    fig.update_layout(

        template="plotly_dark",

        height=720,

        title="🚗 EdgeGuard AI Live Sensor Dashboard",

        hovermode="x unified",

        showlegend=True,

        legend_orientation="h",

        margin=dict(l=20, r=20, t=60, b=20)

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    # ======================================================
    # SECOND ROW
    # ======================================================

    col1, col2 = st.columns(2)

    # ======================================================
    # RPM
    # ======================================================

    with col1:

        rpm_fig = go.Figure()

        rpm_fig.add_trace(

            go.Scatter(

                x=x,

                y=history["RPM"],

                mode="lines",

                fill="tozeroy",

                line=dict(

                    color="#4facfe",

                    width=4

                )

            )

        )

        rpm_fig.update_layout(

            template="plotly_dark",

            title="⚙ Engine RPM Trend",

            height=350,

            margin=dict(l=20, r=20, t=40, b=20)

        )

        st.plotly_chart(

            rpm_fig,

            use_container_width=True

        )

    # ======================================================
    # VIBRATION
    # ======================================================

    with col2:

        vibration_fig = go.Figure()

        vibration_fig.add_trace(

            go.Scatter(

                x=x,

                y=history["Vibration"],

                mode="lines+markers",

                line=dict(

                    color="#ff9900",

                    width=3

                )

            )

        )

        vibration_fig.update_layout(

            template="plotly_dark",

            title="📈 Engine Vibration",

            height=350,

            margin=dict(l=20, r=20, t=40, b=20)

        )

        st.plotly_chart(

            vibration_fig,

            use_container_width=True

        )

    st.divider()

    # ======================================================
    # AI CONFIDENCE + FAILURE PROBABILITY
    # ======================================================

    c1, c2 = st.columns(2)

    with c1:

        confidence_fig = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=confidence,

                title={"text":"Prediction Confidence"},

                gauge={

                    "axis":{"range":[0,100]},

                    "bar":{"color":"royalblue"},

                    "steps":[

                        {"range":[0,60],"color":"lightgray"},

                        {"range":[60,80],"color":"gold"},

                        {"range":[80,100],"color":"green"}

                    ]

                }

            )

        )

        confidence_fig.update_layout(

            template="plotly_dark",

            height=320

        )

        st.plotly_chart(

            confidence_fig,

            use_container_width=True

        )

    with c2:

        failure_probability = min(

            98,

            int(

                confidence * 0.96

            )

        )

        failure_fig = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=failure_probability,

                title={"text":"Failure Probability"},

                gauge={

                    "axis":{"range":[0,100]},

                    "bar":{"color":"crimson"},

                    "steps":[

                        {"range":[0,40],"color":"green"},

                        {"range":[40,70],"color":"yellow"},

                        {"range":[70,100],"color":"red"}

                    ]

                }

            )

        )

        failure_fig.update_layout(

            template="plotly_dark",

            height=320

        )

        st.plotly_chart(

            failure_fig,

            use_container_width=True

        )

    st.divider()

    # ======================================================
    # PART 3 STARTS HERE
    # ======================================================
    # ======================================================
    # REMAINING USEFUL LIFE (RUL)
    # ======================================================

    st.header("🧠 Edge AI Decision Support")

    if health >= 90:
        rul = 180
        severity = "🟢 LOW"
        color = "green"

    elif health >= 75:
        rul = 90
        severity = "🟡 MEDIUM"
        color = "orange"

    elif health >= 60:
        rul = 30
        severity = "🟠 HIGH"
        color = "darkorange"

    else:
        rul = 6
        severity = "🔴 CRITICAL"
        color = "red"

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "❤️ Health Score",
        f"{health}%"
    )

    c2.metric(
        "🎯 Prediction Confidence",
        f"{confidence}%"
    )

    c3.metric(
        "📅 Remaining Useful Life",
        f"{rul} Days"
    )

    c4.metric(
        "⚠ Severity",
        severity
    )

    st.divider()

    # ======================================================
    # AI ANALYSIS
    # ======================================================

    st.subheader("🤖 Edge AI Live Diagnosis")

    diagnosis = []

    if temp > 95:
        diagnosis.append("🔴 Engine temperature exceeds safe operating range.")

    elif temp > 85:
        diagnosis.append("🟠 Engine temperature is increasing abnormally.")

    else:
        diagnosis.append("🟢 Engine temperature is within normal range.")

    if oil < 35:
        diagnosis.append("🔴 Oil pressure critically low.")

    elif oil < 40:
        diagnosis.append("🟠 Oil pressure slightly below optimum.")

    else:
        diagnosis.append("🟢 Oil pressure is stable.")

    if battery < 12.2:
        diagnosis.append("🟠 Battery voltage decreasing.")

    else:
        diagnosis.append("🟢 Battery health normal.")

    if vibration > 0.55:
        diagnosis.append("🔴 Excessive engine vibration detected.")

    else:
        diagnosis.append("🟢 Engine vibration normal.")

    for msg in diagnosis:
        st.write(msg)

    st.divider()

    # ======================================================
    # FAILURE PREDICTION
    # ======================================================

    st.subheader("🚨 Predicted Component Failure")

    if health < 60:

        component = "Cooling Pump"

        probability = "94%"

        recommendation = "Immediate Service Required"

    elif health < 75:

        component = "Cooling System"

        probability = "82%"

        recommendation = "Service Within 1 Week"

    else:

        component = "No Critical Failure"

        probability = "8%"

        recommendation = "Continue Monitoring"

    st.markdown(f"""
### Prediction Summary

| Parameter | Result |
|------------|---------|
| Predicted Failure | **{component}** |
| Failure Probability | **{probability}** |
| Remaining Useful Life | **{rul} Days** |
| Recommended Action | **{recommendation}** |
""")

    st.divider()

    # ======================================================
    # AI RECOMMENDATIONS
    # ======================================================

    st.subheader("💡 Edge AI Recommendations")

    recommendations = []

    if temp > 90:
        recommendations.append("✔ Inspect radiator and coolant level.")

    if oil < 38:
        recommendations.append("✔ Check oil pump and lubrication system.")

    if battery < 12.2:
        recommendations.append("✔ Perform battery health diagnostics.")

    if vibration > 0.55:
        recommendations.append("✔ Inspect cooling pump bearings and drive belt.")

    if len(recommendations) == 0:
        recommendations.append("✔ No immediate maintenance required.")

    for rec in recommendations:
        st.success(rec)

    st.divider()

    # ======================================================
    # LIVE ALERT
    # ======================================================

    st.subheader("📢 Live Alert Status")

    if health < 60:

        st.error("""
🚨 CRITICAL ALERT

Edge AI has detected a high probability of Cooling Pump Failure.

Immediate maintenance is recommended.

Android notification has been triggered.

Voice AI has initiated customer communication.
""")

    elif health < 80:

        st.warning("""
⚠ WARNING

Vehicle health is degrading.

Edge AI recommends scheduling preventive maintenance.
""")

    else:

        st.success("""
🟢 Vehicle operating normally.

Continuous monitoring enabled.
""")

    st.divider()

    # ======================================================
    # EXECUTIVE SUMMARY
    # ======================================================

    st.subheader("📊 Executive Summary")

    summary = pd.DataFrame({

        "Metric":[

            "Vehicle Health",

            "Prediction Confidence",

            "Failure Probability",

            "Remaining Useful Life",

            "Recommended Action"

        ],

        "Value":[

            f"{health}%",

            f"{confidence}%",

            probability,

            f"{rul} Days",

            recommendation

        ]

    })

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        "✅ Live analytics synchronized with EdgeGuard AI orchestration engine."
    )