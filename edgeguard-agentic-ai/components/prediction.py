import streamlit as st
import plotly.graph_objects as go


# ==========================================================
# EDGE AI FAILURE PREDICTION
# ==========================================================

def show_failure_prediction(data):

    if not data:
        return

    st.divider()

    st.header("🧠 Edge AI Failure Prediction")

    prediction = data["prediction"]
    confidence = data["confidence"]
    remaining = data["remaining_life"]

    # -----------------------------------------------------
    # Severity
    # -----------------------------------------------------

    if confidence >= 90:

        severity = "🔴 CRITICAL"
        probability = 94
        color = "red"

    elif confidence >= 75:

        severity = "🟠 HIGH"
        probability = 82
        color = "orange"

    elif confidence >= 50:

        severity = "🟡 MEDIUM"
        probability = 58
        color = "gold"

    else:

        severity = "🟢 LOW"
        probability = 20
        color = "green"

    st.error("🚨 Predictive Maintenance Alert Generated")

    # ======================================================
    # KPI CARDS
    # ======================================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "🎯 AI Confidence",
        f"{confidence}%"
    )

    c2.metric(
        "⚠ Failure Probability",
        f"{probability}%"
    )

    c3.metric(
        "⏳ Remaining Useful Life",
        remaining
    )

    c4.metric(
        "🚨 Severity",
        severity
    )

    st.divider()

    # ======================================================
    # GAUGES
    # ======================================================

    left, right = st.columns(2)

    with left:

        fig = go.Figure(go.Indicator(

            mode="gauge+number",

            value=confidence,

            title={"text":"Prediction Confidence"},

            gauge={

                "axis":{"range":[0,100]},

                "bar":{"color":"royalblue"},

                "steps":[

                    {"range":[0,50],"color":"lightgray"},

                    {"range":[50,80],"color":"gold"},

                    {"range":[80,100],"color":"green"}

                ]

            }

        ))

        fig.update_layout(
            template="plotly_dark",
            height=320
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        fig2 = go.Figure(go.Indicator(

            mode="gauge+number",

            value=probability,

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

        ))

        fig2.update_layout(
            template="plotly_dark",
            height=320
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    # ======================================================
    # FAILURE REPORT
    # ======================================================

    st.subheader("🚗 Predicted Component")

    st.markdown(f"""
### **{prediction}**

Edge AI has continuously analysed engine temperature,
battery behaviour, vibration patterns and oil pressure.

The model detected abnormal behaviour matching historical
failure signatures with **{confidence}% confidence**.

Immediate preventive maintenance is recommended before
complete component failure occurs.
""")

    # ======================================================
    # ROOT CAUSE
    # ======================================================

    st.subheader("🔍 Root Cause Analysis")

    causes = [

        "🌡 Continuous increase in engine temperature",

        "🛢 Oil pressure below optimum threshold",

        "📈 Abnormal vibration pattern detected",

        "⚙ Cooling efficiency gradually decreasing"

    ]

    for cause in causes:

        st.warning(cause)

    st.divider()

    # ======================================================
    # IMPACT ANALYSIS
    # ======================================================

    st.subheader("📊 Business Impact")

    col1, col2 = st.columns(2)

    with col1:

        st.success("""

### If Serviced Now

✔ Prevent unexpected breakdown

✔ Reduce repair cost

✔ Maintain vehicle uptime

✔ Improve customer safety

""")

    with col2:

        st.error("""

### If Ignored

❌ Cooling pump failure

❌ Engine overheating

❌ Roadside breakdown

❌ Higher repair expenses

""")

    st.divider()

    # ======================================================
    # EDGE AI RECOMMENDATION
    # ======================================================

    st.subheader("🤖 Edge AI Recommendation")

    st.info(f"""

### Recommended Action

• Schedule service within **{remaining}**

• Replace suspected faulty component

• Perform coolant system inspection

• Inspect oil circulation system

• Run complete ECU diagnostics

• Verify battery charging system

""")

    # ======================================================
    # NEXT AUTOMATION
    # ======================================================

    st.success("""

### ✅ Autonomous Workflow Triggered

✔ Android notification generated

✔ Voice Agent informed customer

✔ Scheduling Agent searching service center

✔ Manufacturing Feedback Agent preparing RCA/CAPA report

✔ UEBA monitoring AI workflow

""")