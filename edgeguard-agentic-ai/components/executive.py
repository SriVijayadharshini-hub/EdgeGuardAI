import streamlit as st
import plotly.graph_objects as go
import pandas as pd


# ==========================================================
# EXECUTIVE DASHBOARD
# ==========================================================

def show_executive_dashboard(data):

    if not data:
        return

    st.divider()

    st.header("📊 Executive Command Center")

    st.success("🎯 EdgeGuard AI Autonomous Workflow Completed Successfully")

    # ======================================================
    # EXECUTIVE KPIs
    # ======================================================

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "🚗 Connected Cars",
        "842",
        "+18"
    )

    c2.metric(
        "❤️ Fleet Health",
        "86%",
        "+3%"
    )

    c3.metric(
        "⚠ Active Predictions",
        "27",
        "-5"
    )

    c4.metric(
        "🤖 AI Accuracy",
        "96.8%",
        "+1.2%"
    )

    st.divider()

    # ======================================================
    # BUSINESS IMPACT
    # ======================================================

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "💰 Estimated Savings",
        "₹2.8 Cr"
    )

    c2.metric(
        "🔧 Breakdowns Prevented",
        "183"
    )

    c3.metric(
        "📉 Downtime Reduced",
        "41%"
    )

    c4.metric(
        "😊 Customer Satisfaction",
        "97%"
    )

    st.divider()

    # ======================================================
    # FLEET HEALTH GAUGE
    # ======================================================

    left,right=st.columns(2)

    with left:

        fig=go.Figure(go.Indicator(

            mode="gauge+number",

            value=86,

            title={"text":"Fleet Health"},

            gauge={

                "axis":{"range":[0,100]},

                "bar":{"color":"green"},

                "steps":[

                    {"range":[0,50],"color":"red"},

                    {"range":[50,75],"color":"gold"},

                    {"range":[75,100],"color":"green"}

                ]

            }

        ))

        fig.update_layout(
            template="plotly_dark",
            height=340
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        fig2=go.Figure(go.Indicator(

            mode="gauge+number",

            value=96,

            title={"text":"AI Prediction Accuracy"},

            gauge={

                "axis":{"range":[0,100]},

                "bar":{"color":"royalblue"},

                "steps":[

                    {"range":[0,60],"color":"red"},

                    {"range":[60,80],"color":"yellow"},

                    {"range":[80,100],"color":"green"}

                ]

            }

        ))

        fig2.update_layout(
            template="plotly_dark",
            height=340
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    # ======================================================
    # EXECUTIVE SUMMARY
    # ======================================================

    st.subheader("🤖 AI Executive Summary")

    st.info("""

EdgeGuard AI continuously monitored live sensor data from connected cars.

The Edge AI model detected abnormal engine behaviour before component failure.

The customer was automatically notified through the mobile application.

The Scheduling Agent booked the nearest service center.

Manufacturing Intelligence identified a recurring fleet issue.

Security Agent verified the entire workflow.

Overall fleet health improved while reducing breakdowns and maintenance costs.

""")

    st.divider()

    # ======================================================
    # WORKFLOW STATUS
    # ======================================================

    st.subheader("🔄 Workflow Completion")

    workflow=pd.DataFrame({

        "Module":[

            "Vehicle Startup",

            "Sensor Monitoring",

            "Edge AI Diagnosis",

            "Failure Prediction",

            "Customer Notification",

            "Service Scheduling",

            "Manufacturing Intelligence",

            "Security Verification",

            "Executive Reporting"

        ],

        "Status":[

            "Completed",

            "Completed",

            "Completed",

            "Completed",

            "Completed",

            "Completed",

            "Completed",

            "Completed",

            "Completed"

        ]

    })

    st.dataframe(
        workflow,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    # ======================================================
    # ROI
    # ======================================================

    st.subheader("📈 Return on Investment")

    roi=pd.DataFrame({

        "Metric":[

            "Maintenance Cost Reduction",

            "Breakdown Reduction",

            "Vehicle Availability",

            "Warranty Claim Reduction",

            "Customer Satisfaction",

            "Fleet Reliability"

        ],

        "Improvement":[

            "38%",

            "52%",

            "31%",

            "27%",

            "97%",

            "44%"

        ]

    })

    st.dataframe(
        roi,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    # ======================================================
    # EDGEGUARD AI AGENTS
    # ======================================================

    st.subheader("🤖 Multi-Agent Architecture")

    agents=[

        "Master Agent",

        "Sensor Agent",

        "Diagnosis Agent",

        "Prediction Agent",

        "Notification Agent",

        "Scheduling Agent",

        "Manufacturing Agent",

        "Security Agent",

        "Executive Agent"

    ]

    cols=st.columns(3)

    for i,agent in enumerate(agents):

        cols[i%3].success(agent)

    st.divider()

    # ======================================================
    # FINAL RESULT
    # ======================================================

    st.balloons()

    st.success("""

# 🎉 EdgeGuard AI Demonstration Completed Successfully

### End-to-End Autonomous Predictive Maintenance Workflow Executed

✅ Live Vehicle Monitoring

✅ Edge AI Prediction

✅ Android Notification

✅ Smart Scheduling

✅ Manufacturing Intelligence

✅ Secure Multi-Agent Communication

✅ Executive Reporting

""")