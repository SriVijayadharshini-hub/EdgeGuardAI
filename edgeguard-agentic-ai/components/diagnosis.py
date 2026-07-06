import streamlit as st


def show_diagnosis(data):

    if not data:
        return

    st.divider()

    st.header("🩺 Diagnosis Report")

    st.success("✅ AI Diagnosis Generated Successfully")

    with st.expander(
        "📄 View Complete AI Diagnosis Report",
        expanded=True
    ):

        st.markdown(data["diagnosis_report"])