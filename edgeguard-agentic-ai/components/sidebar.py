import streamlit as st


def show_sidebar():

    st.sidebar.title("🚗 EdgeGuard AI")

    st.sidebar.markdown("---")

    st.sidebar.success("Version 1.0")

    st.sidebar.info(
        """
Enterprise Multi-Agent Platform
"""
    )

    st.sidebar.markdown("---")

    st.sidebar.subheader("Modules")

    st.sidebar.write("✅ Vehicle Health")

    st.sidebar.write("✅ AI Diagnosis")

    st.sidebar.write("✅ Customer Engagement")

    st.sidebar.write("✅ Smart Scheduling")

    st.sidebar.write("✅ Manufacturing AI")

    st.sidebar.write("✅ UEBA Security")

    st.sidebar.write("✅ Executive Dashboard")