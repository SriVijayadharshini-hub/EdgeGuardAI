import streamlit as st


def show_vehicle_health(data):

    if not data:
        return

    st.divider()

    st.header("📊 Vehicle Health")

    health = data["health_score"]

    st.progress(health / 100)

    if health >= 80:

        st.success("🟢 Vehicle Condition : Excellent")

    elif health >= 60:

        st.warning("🟡 Vehicle Condition : Needs Attention")

    else:

        st.error("🔴 Vehicle Condition : Critical")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Health Score",
            f"{health}%"
        )

    with col2:

        st.metric(
            "Remaining Useful Life",
            data["remaining_life"]
        )