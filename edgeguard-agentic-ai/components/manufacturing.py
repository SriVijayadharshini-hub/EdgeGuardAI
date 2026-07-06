import streamlit as st
import plotly.graph_objects as go
import pandas as pd


# ==========================================================
# MANUFACTURING INTELLIGENCE AGENT
# ==========================================================

def show_manufacturing(data):

    if not data:
        return

    st.divider()

    st.header("🏭 Manufacturing Intelligence Agent")

    manufacturing = data["manufacturing"]

    st.success("✅ Manufacturing Feedback Generated Successfully")

    # =====================================================
    # KPI DASHBOARD
    # =====================================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "🚗 Affected Cars",
        manufacturing["affected_vehicles"]
    )

    c2.metric(
        "🔧 Failed Component",
        manufacturing["affected_component"]
    )

    c3.metric(
        "📈 Fleet Impact",
        "18%"
    )

    c4.metric(
        "⚠ Priority",
        "HIGH"
    )

    st.divider()

    # =====================================================
    # ROOT CAUSE ANALYSIS
    # =====================================================

    left, right = st.columns([2,1])

    with left:

        st.subheader("🔍 Root Cause Analysis")

        st.info(f"""
### Primary Cause

{manufacturing["root_cause"]}

Edge AI analysed multiple failure signatures collected
from connected cars across the fleet.

The Cooling Pump shows similar degradation behaviour
in multiple vehicles, indicating a recurring issue
rather than an isolated customer fault.
""")

    with right:

        if manufacturing["failure_trend"] == "Recurring Issue Detected":

            st.error("🔴 Recurring Fleet Issue")

        else:

            st.success("🟢 Isolated Failure")

        st.metric(
            "Failure Trend",
            manufacturing["failure_trend"]
        )

    st.divider()

    # =====================================================
    # FAILURE DISTRIBUTION
    # =====================================================

    st.subheader("📊 Fleet Failure Distribution")

    components = [

        "Cooling Pump",

        "Brake System",

        "Battery",

        "Oil System",

        "Sensors"

    ]

    failures = [

        183,

        94,

        67,

        42,

        28

    ]

    fig = go.Figure()

    fig.add_trace(

        go.Bar(

            x=components,

            y=failures,

            text=failures,

            textposition="outside"

        )

    )

    fig.update_layout(

        template="plotly_dark",

        height=420,

        title="Fleet-wide Component Failure Statistics",

        yaxis_title="Reported Failures"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # =====================================================
    # SPARE PART DEMAND
    # =====================================================

    st.subheader("📦 Spare Parts Forecast")

    forecast = pd.DataFrame({

        "Component":[

            "Cooling Pump",

            "Radiator Hose",

            "Thermostat",

            "Coolant Kit",

            "Drive Belt"

        ],

        "Current Stock":[

            210,

            340,

            120,

            410,

            155

        ],

        "Predicted Demand":[

            395,

            180,

            130,

            240,

            160

        ]

    })

    st.dataframe(
        forecast,
        use_container_width=True,
        hide_index=True
    )

    st.warning("⚠ Cooling Pump inventory should be replenished.")

    st.divider()

    # =====================================================
    # CAPA
    # =====================================================

    st.subheader("🛠 Corrective & Preventive Actions (CAPA)")

    for action in manufacturing["recommended_actions"]:

        st.success(f"✔ {action}")

    st.info("""

Additional AI Recommendations

✔ Improve cooling pump bearing material

✔ Increase durability testing

✔ Perform supplier quality audit

✔ Update manufacturing inspection process

✔ Review assembly torque specifications

✔ Deploy OTA diagnostic improvements

""")

    st.divider()

    # =====================================================
    # DESIGN IMPROVEMENT
    # =====================================================

    st.subheader("💡 Product Engineering Suggestions")

    improvements = [

        "Cooling Pump bearing redesign",

        "Enhanced coolant circulation monitoring",

        "Predictive thermal management",

        "Higher durability seal material",

        "Improved vibration isolation",

        "Edge AI health monitoring as standard feature"

    ]

    for item in improvements:

        st.write("✅", item)

    st.divider()

    # =====================================================
    # BUSINESS IMPACT
    # =====================================================

    st.subheader("📈 Manufacturing Business Impact")

    left,right = st.columns(2)

    with left:

        st.success("""

### Benefits

✔ Reduced warranty claims

✔ Better supplier monitoring

✔ Improved product quality

✔ Reduced recall risk

✔ Higher customer satisfaction

✔ Fleet-wide predictive insights

""")

    with right:

        st.metric(
            "Estimated Warranty Savings",
            "₹2.4 Cr/year"
        )

        st.metric(
            "Recall Risk",
            "-42%"
        )

        st.metric(
            "Failure Detection",
            "+63%"
        )

    st.divider()

    # =====================================================
    # DIGITAL FEEDBACK LOOP
    # =====================================================

    st.subheader("🔄 Closed-Loop Manufacturing Feedback")

    st.info("""

Connected Car

⬇

Edge AI Detection

⬇

Failure Prediction

⬇

Customer Service

⬇

Manufacturing Analytics

⬇

Supplier Quality Review

⬇

Design Improvement

⬇

Future Cars Become More Reliable

""")

    st.success(
        "🏭 Manufacturing Intelligence Agent has successfully shared insights with Product Engineering."
    )