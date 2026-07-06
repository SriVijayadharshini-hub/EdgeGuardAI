import streamlit as st
import time


def vehicle_startup():

    st.header("🚗 Smart Car Startup")

    st.markdown("""
    ### ⚙ EdgeGuard AI Edge Device Boot Sequence
    """)

    status = st.empty()

    progress = st.progress(0)

    rpm = st.empty()

    stage = st.empty()

    modules = st.empty()

    startup_steps = [

        ("🔋 Powering Electronic Control Unit (ECU)",10),

        ("📡 Connecting CAN Bus Network",20),

        ("🌡 Initializing Engine Temperature Sensor",30),

        ("🔋 Checking Battery Management System",40),

        ("🛞 Activating Brake & ABS Sensors",50),

        ("🚘 Starting Engine",60),

        ("🤖 Loading Edge AI Prediction Engine",70),

        ("📊 Connecting Live Sensor Streams",80),

        ("🛰 Establishing Cloud Synchronization",90),

        ("✅ Smart Car Ready",100)

    ]

    for text,value in startup_steps:

        status.info(text)

        progress.progress(value)

        modules.markdown(f"""
### Active Modules

| Module | Status |
|---------|--------|
| ECU | {'🟢 Online' if value>=10 else '⚪ Waiting'} |
| CAN Bus | {'🟢 Online' if value>=20 else '⚪ Waiting'} |
| Sensors | {'🟢 Online' if value>=30 else '⚪ Waiting'} |
| Battery AI | {'🟢 Online' if value>=40 else '⚪ Waiting'} |
| Brake System | {'🟢 Online' if value>=50 else '⚪ Waiting'} |
| Edge AI | {'🟢 Online' if value>=70 else '⚪ Waiting'} |
| Cloud Sync | {'🟢 Online' if value>=90 else '⚪ Waiting'} |
""")

        time.sleep(0.8)

    status.success("✅ Engine Started Successfully")

    st.success("🟢 All onboard systems are operational.")

    st.divider()

    st.subheader("🚘 Engine Warm-up")

    rpm_bar = st.progress(0)

    rpm_values = [0,250,450,650,850]

    for i,r in enumerate(rpm_values):

        rpm.metric(
            "Current Engine RPM",
            f"{r} RPM"
        )

        rpm_bar.progress((i+1)*20)

        stage.info(f"Engine Stabilizing... {r} RPM")

        time.sleep(0.7)

    stage.success("🟢 Engine Idle Stabilized at 850 RPM")

    st.divider()

    c1,c2,c3,c4 = st.columns(4)

    with c1:
        st.metric("Engine","ON")

    with c2:
        st.metric("ECU","Connected")

    with c3:
        st.metric("Edge AI","Running")

    with c4:
        st.metric("Network","Online")

    st.success("""
🚗 Vehicle Startup Completed Successfully

Edge AI is continuously monitoring all critical systems.

Live diagnostics have started.
""")