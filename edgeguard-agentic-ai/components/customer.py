import streamlit as st


def show_customer_notification(data):

    if not data:
        return

    st.divider()

    st.header("📱 Customer Notification")

    st.info("📱 Customer Mobile Notification")

    with st.container(border=True):

        st.markdown("### 🔔 EdgeGuard AI")

        st.markdown(
            f"### 🚨 {data['prediction']} Detected"
        )

        st.write(
            f"**Vehicle Health Score:** {data['health_score']}%"
        )

        st.write(
            f"**Prediction Confidence:** {data['confidence']}%"
        )

        st.write(
            f"**Recommended Service Within:** {data['remaining_life']}"
        )

        st.warning("⚠ Action Required")

        st.button(
            "📅 Schedule Service",
            disabled=True
        )