import streamlit as st


def show_workflow_tracker():

    current = st.session_state.get("workflow_stage", "OFFLINE")

    # ==========================================================
    # Workflow Stages
    # ==========================================================

    stages = [

        ("OFFLINE", "⚫ OFF"),

        ("STARTING", "🚀 START"),

        ("RUNNING", "📡 RUN"),

        ("WARNING", "⚠ WARNING"),

        ("CRITICAL", "🚨 CRITICAL"),

        ("ANALYZING", "🤖 AI"),

        ("DIAGNOSIS", "🩺 DIAG"),

        ("SCHEDULING", "📅 SERVICE"),

        ("MANUFACTURING", "🏭 FACTORY"),

        ("SECURITY", "🛡 SECURITY"),

        ("COMPLETED", "✅ DONE")

    ]

    order = [stage for stage, _ in stages]

    # Prevent crash if stage is invalid
    if current not in order:
        current = "OFFLINE"

    current_index = order.index(current)

    st.subheader("🚀 EdgeGuard AI Workflow")

    cols = st.columns(len(stages))

    # ==========================================================
    # Draw workflow boxes
    # ==========================================================

    for i, (stage, label) in enumerate(stages):

        with cols[i]:

            if i < current_index:
                color = "#16a34a"      # Green

            elif i == current_index:

                if stage == "WARNING":
                    color = "#f59e0b"

                elif stage == "CRITICAL":
                    color = "#dc2626"

                else:
                    color = "#2563eb"

            else:
                color = "#374151"

            st.markdown(
                f"""
                <div style="
                background:{color};
                padding:12px;
                border-radius:10px;
                text-align:center;
                color:white;
                font-weight:bold;
                font-size:13px;
                ">
                {label}
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ==========================================================
    # Progress Bar
    # ==========================================================

    progress_map = {
        "OFFLINE": 0,
        "STARTING": 10,
        "RUNNING": 25,
        "WARNING": 40,
        "CRITICAL": 55,
        "ANALYZING": 70,
        "DIAGNOSIS": 80,
        "SCHEDULING": 88,
        "MANUFACTURING": 94,
        "SECURITY": 98,
        "COMPLETED": 100,
    }

    progress = progress_map.get(current, 0)

    st.progress(progress / 100)

    st.caption(f"Workflow Completion : {progress}%")

    # ==========================================================
    # Status Message
    # ==========================================================

    if current == "OFFLINE":

        st.info("Vehicle is switched OFF.")

    elif current == "STARTING":

        st.info("Vehicle ECU is booting.")

    elif current == "RUNNING":

        st.success("Vehicle telemetry is streaming.")

    elif current == "WARNING":

        st.warning("Vehicle health is degrading.")

    elif current == "CRITICAL":

        st.error("Critical fault detected. AI diagnosis required.")

    elif current == "ANALYZING":

        st.info("AI Agents are analyzing the vehicle.")

    elif current == "DIAGNOSIS":

        st.success("Diagnosis completed.")

    elif current == "SCHEDULING":

        st.success("Scheduling nearest service center.")

    elif current == "MANUFACTURING":

        st.success("OEM spare parts availability checked.")

    elif current == "SECURITY":

        st.success("Security validation completed.")

    elif current == "COMPLETED":

        st.success("Workflow completed successfully.")