import streamlit as st
import time

from components.vehicle_simulator import update_vehicle_data


def show_vehicle_dashboard():

    st.header("🚗 Vehicle Dashboard")

    # =====================================================
    # SESSION STATE
    # =====================================================

    if "engine_started" not in st.session_state:
        st.session_state.engine_started = False

    if "vehicle_started" not in st.session_state:
        st.session_state.vehicle_started = False

    # =====================================================
    # DEFAULT VEHICLE DATA
    # =====================================================

    default_vehicle = {

        "speed": 0,
        "rpm": 0,
        "temperature": 28.0,
        "battery": 12.60,
        "oil_pressure": 48,
        "gear": "P",

        "engine_running": False,
        "analysis_mode": False,

        "engine_time": 0,

        "health": 100,

        "status": "OFFLINE"

    }

    # =====================================================
    # INITIALIZE VEHICLE
    # =====================================================

    if "vehicle_data" not in st.session_state:

        st.session_state.vehicle_data = default_vehicle.copy()

    else:

        for key, value in default_vehicle.items():

            if key not in st.session_state.vehicle_data:

                st.session_state.vehicle_data[key] = value

    vehicle = st.session_state.vehicle_data

    # =====================================================
    # ENGINE OFF
    # =====================================================

    if not st.session_state.engine_started:

        st.error("🔴 Engine Status : OFF")

        c1, c2, c3 = st.columns(3)

        c1.metric("🚗 Speed", "0 km/h")
        c2.metric("⚙ RPM", "0")
        c3.metric("⚙ Gear", "P")

        c1, c2, c3 = st.columns(3)

        c1.metric("🌡 Temperature", "28°C")
        c2.metric("🔋 Battery", "12.6V")
        c3.metric("🛢 Oil Pressure", "48 PSI")

        st.info("Vehicle is ready to start.")

        if st.button(
            "🔑 Start Engine",
            key="start_engine_btn",
            type="primary",
            use_container_width=True
        ):

            progress = st.progress(0)

            status = st.empty()

            steps = [

                "🔑 Ignition ON",

                "⚙ ECU Booting",

                "📡 Initializing Sensors",

                "🛢 Checking Oil Pressure",

                "🌡 Reading Engine Temperature",

                "🔋 Checking Battery",

                "🚗 Vehicle Ready"

            ]

            for i, step in enumerate(steps):

                status.info(step)

                progress.progress((i + 1) / len(steps))

                time.sleep(0.6)

            status.success("✅ Engine Started Successfully")

            st.session_state.engine_started = True
            st.session_state.vehicle_started = True

            st.session_state.vehicle_status = "RUNNING"

            st.session_state.workflow_stage = "RUNNING"

            st.session_state.vehicle_data["engine_running"] = True

            time.sleep(1)

            st.rerun()

    # =====================================================
    # ENGINE RUNNING
    # =====================================================

    else:

        vehicle = update_vehicle_data()

        st.session_state.vehicle_data = vehicle

        st.success("🟢 Engine Running")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🚗 Speed",
            f"{vehicle['speed']} km/h"
        )

        col2.metric(
            "⚙ RPM",
            f"{vehicle['rpm']}"
        )

        col3.metric(
            "⚙ Gear",
            vehicle["gear"]
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "🌡 Temperature",
            f"{vehicle['temperature']} °C"
        )

        col2.metric(
            "🔋 Battery",
            f"{vehicle['battery']} V"
        )

        col3.metric(
            "🛢 Oil Pressure",
            f"{vehicle['oil_pressure']} PSI"
        )

        st.divider()

        st.subheader("🚦 Live Vehicle Status")

        if vehicle["temperature"] >= 108:

            st.error("🔥 Critical Engine Temperature")

        elif vehicle["temperature"] >= 98:

            st.warning("⚠ Engine Temperature Increasing")

        else:

            st.success("✅ Temperature Normal")

        if vehicle["oil_pressure"] <= 30:

            st.error("🛢 Critical Oil Pressure")

        elif vehicle["oil_pressure"] <= 40:

            st.warning("⚠ Oil Pressure Dropping")

        else:

            st.success("✅ Oil Pressure Normal")

        if vehicle["battery"] <= 12.0:

            st.warning("🔋 Battery Voltage Low")

        else:

            st.success("✅ Battery Healthy")

        st.metric(
            "💚 Vehicle Health",
            f"{vehicle['health']} %"
        )

        st.info("📡 ECU is streaming live sensor data to EdgeGuard AI.")