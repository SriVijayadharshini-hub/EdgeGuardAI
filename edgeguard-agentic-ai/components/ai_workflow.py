import streamlit as st
import time


def show_ai_workflow():

    st.header("🤖 Multi-Agent AI Workflow")

    # Vehicle status changes while AI is executing
    st.session_state.vehicle_status = "ANALYZING"

    st.session_state.workflow_stage = "ANALYZING"

    status = st.empty()
    progress = st.progress(0)

    agents = [

        ("🧠 Master Agent", "Receiving vehicle diagnostics..."),

        ("📡 Edge AI", "Analyzing ECU sensor streams..."),

        ("🩺 Diagnosis Agent", "Generating diagnostic report..."),

        ("📱 Customer Agent", "Preparing customer notification..."),

        ("📅 Scheduling Agent", "Booking service appointment..."),

        ("🏭 Manufacturing Agent", "Checking fleet failure trends..."),

        ("🛡 Security Agent", "Verifying workflow integrity..."),

        ("📊 Dashboard Agent", "Generating executive dashboard...")

    ]

    total = len(agents)

    # Execute workflow only once
    if not st.session_state.workflow_completed:

        for i, (agent, message) in enumerate(agents):

            status.info(f"""
### {agent}

**Status:** 🟡 Running

{message}
""")

            progress.progress((i + 1) / total)

            time.sleep(1)

        # Mark workflow completed
        st.session_state.workflow_completed = True
        st.session_state.vehicle_status = "COMPLETED"

        status.success("""
### ✅ Workflow Completed

All AI agents executed successfully.

Executive dashboard generated successfully.
""")

    else:

        progress.progress(100)

        status.success("""
### ✅ AI Workflow Already Completed

All AI agents have already executed successfully.
""")