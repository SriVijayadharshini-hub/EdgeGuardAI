import streamlit as st
import time


def live_sensor_stream():

    st.header("📡 Live Vehicle Sensor Streaming")

    sensor_placeholder = st.empty()

    # Initial healthy values
    temperature = 82
    battery = 12.7
    current = 16
    vibration = 0.25
    oil_pressure = 52
    speed = 40

    for i in range(15):

        # Vehicle gradually develops a cooling problem
        temperature += 1.6
        battery -= 0.03
        current += 0.6
        vibration += 0.05
        oil_pressure -= 1.2
        speed += 2

        with sensor_placeholder.container():

            st.subheader("🚗 Live ECU Sensor Values")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("🌡 Engine Temperature",
                          f"{temperature:.1f} °C")

            with col2:
                st.metric("🔋 Battery Voltage",
                          f"{battery:.2f} V")

            with col3:
                st.metric("⚡ Current",
                          f"{current:.1f} A")

            col4, col5, col6 = st.columns(3)

            with col4:
                st.metric("📳 Engine Vibration",
                          f"{vibration:.2f} g")

            with col5:
                st.metric("🛢 Oil Pressure",
                          f"{oil_pressure:.1f} PSI")

            with col6:
                st.metric("🚗 Vehicle Speed",
                          f"{speed:.0f} km/h")
                
            st.divider()

            if temperature > 95:

                st.warning("🌡 Engine temperature is rising.")

            if oil_pressure < 40:

                st.error("🛢 Oil pressure dropping.")

            if vibration > 0.7:

                st.error("📳 Excessive engine vibration detected.")

            if temperature > 100 and vibration > 0.8:

                st.error("🚨 Cooling Pump Failure Developing")

        time.sleep(0.7)

    st.success("✅ Sensor Streaming Finished")