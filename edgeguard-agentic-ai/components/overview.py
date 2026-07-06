import streamlit as st


def show_overview():

    st.markdown("""
# 🚗 EdgeGuard AI

### Autonomous Multi-Agent Predictive Maintenance Platform

---
""")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("🤖 Agentic AI")

    with col2:
        st.info("⚡ FastAPI + Streamlit")

    with col3:
        st.warning("🚗 Edge Computing")

    st.info("""
### 🚀 Project Overview

EdgeGuard AI is an autonomous multi-agent predictive maintenance platform.

The system continuously analyzes vehicle health, predicts component failures,
generates AI-powered diagnosis, notifies customers, schedules service appointments,
detects manufacturing defects, and verifies the complete workflow using enterprise security.
""")

    st.markdown("## 🛠 Technology Stack")

    tech1, tech2, tech3, tech4 = st.columns(4)

    with tech1:
        st.success("🐍 Python")

    with tech2:
        st.success("⚡ FastAPI")

    with tech3:
        st.success("📊 Streamlit")

    with tech4:
        st.success("🤖 Gemini AI")

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🚗 Vehicles Monitored",
            "1,542",
            "+26 Today"
        )

    with col2:
        st.metric(
            "🚨 Critical Alerts",
            "18",
            "-2"
        )

    with col3:
        st.metric(
            "📅 Service Bookings",
            "9",
            "+3"
        )

    with col4:
        st.metric(
            "🤖 AI Accuracy",
            "94%",
            "+1.8%"
        )

    st.divider()

    st.caption(
        "Intelligent Predictive Maintenance & Autonomous Service Orchestration"
    )

    st.divider()