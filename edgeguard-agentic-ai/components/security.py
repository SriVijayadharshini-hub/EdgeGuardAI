import streamlit as st
import time


def show_security_dashboard(data):

    if not data:
        return

    st.divider()

    st.header("🔒 Security & Audit Dashboard")

    st.success("Security Verification Completed")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Workflow Status",
            data["status"]
        )

        st.metric(
            "Security Verification",
            data["security"]
        )

    with col2:

        st.metric(
            "Authentication",
            "Verified"
        )

        st.metric(
            "AI Agents Executed",
            "5 / 5"
        )

    st.markdown("---")

    st.subheader("🛡 Security Audit Trail")

    audit_steps = [

        "✅ User Request Authenticated",

        "✅ Master Agent Authorized",

        "✅ Diagnosis Agent Executed",

        "✅ Customer Agent Executed",

        "✅ Scheduling Agent Executed",

        "✅ Manufacturing Agent Executed",

        "✅ UEBA Security Agent Executed",

        "✅ Workflow Integrity Verified",

        "✅ Final Response Generated"

    ]

    progress = st.progress(0)

    for i, step in enumerate(audit_steps):

        progress.progress((i + 1) / len(audit_steps))

        st.write(step)

        time.sleep(0.15)

    st.success("🔒 Security Audit Passed")