import streamlit as st
import time


def show_live_sensors():

    st.header("📡 Live Car Telemetry")

    temp_box = st.empty()
    battery_box = st.empty()
    vibration_box = st.empty()
    pressure_box = st.empty()
    rpm_box = st.empty()
    speed_box = st.empty()

    progress = st.progress(0)

    temperature = 28
    battery = 12.8
    vibration = 0.18
    pressure = 44
    rpm = 0
    speed = 0

    for i in range(16):

        temperature += 5

        battery -= 0.06

        vibration += 0.05

        pressure -= 0.45

        rpm = min(850, rpm + 90)

        speed = min(72, speed + 5)

        c1, c2, c3 = st.columns(3)

        with c1:
            temp_box.metric(
                "🌡 Engine Temperature",
                f"{temperature:.1f} °C"
            )

            battery_box.metric(
                "🔋 Battery Voltage",
                f"{battery:.2f} V"
            )

        with c2:

            rpm_box.metric(
                "⚙ Engine RPM",
                rpm
            )

            speed_box.metric(
                "🚘 Speed",
                f"{speed} km/h"
            )

        with c3:

            vibration_box.metric(
                "📈 Engine Vibration",
                f"{vibration:.2f} g"
            )

            pressure_box.metric(
                "🛢 Oil Pressure",
                f"{pressure:.1f} PSI"
            )

        progress.progress((i + 1) / 16)

        if temperature < 75:

            st.success("🟢 Cooling system operating normally.")

        elif temperature < 90:

            st.warning("🟡 Engine temperature rising.")

        elif temperature < 100:

            st.warning("🟠 Cooling efficiency decreasing.")

        else:

            st.error("🔴 Critical Engine Temperature!")

        time.sleep(0.35)

    st.success("✅ Sensor stream synchronized with Edge AI.")