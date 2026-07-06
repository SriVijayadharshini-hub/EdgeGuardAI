import streamlit as st
import time


def show_vehicle_status():

    st.header("🚘 Live Vehicle Status")

    placeholder = st.empty()

    stages = [

        {
            "status":"🟢 NORMAL",
            "color":"success",
            "temp":89,
            "oil":38,
            "health":96
        },

        {
            "status":"🟡 WARNING",
            "color":"warning",
            "temp":96,
            "oil":33,
            "health":82
        },

        {
            "status":"🟠 HIGH RISK",
            "color":"warning",
            "temp":103,
            "oil":28,
            "health":71
        },

        {
            "status":"🔴 CRITICAL",
            "color":"error",
            "temp":108,
            "oil":23,
            "health":62
        }

    ]

    for stage in stages:

        with placeholder.container():

            st.subheader(stage["status"])

            col1,col2,col3 = st.columns(3)

            with col1:

                st.metric(
                    "🌡 Engine Temp",
                    f'{stage["temp"]} °C'
                )

            with col2:

                st.metric(
                    "🛢 Oil Pressure",
                    f'{stage["oil"]} PSI'
                )

            with col3:

                st.metric(
                    "💚 Health",
                    f'{stage["health"]}%'
                )

            if stage["color"]=="success":

                st.success("Vehicle operating normally.")

            elif stage["color"]=="warning":

                st.warning("Vehicle health degrading.")

            else:

                st.error("Immediate maintenance required.")

        time.sleep(1.5)

    st.error("🚨 Cooling Pump Failure Predicted")