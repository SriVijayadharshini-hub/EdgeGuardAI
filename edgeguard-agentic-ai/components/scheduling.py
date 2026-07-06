import streamlit as st
import time


# ==========================================================
# SMART SERVICE ORCHESTRATION
# ==========================================================

def show_service_appointment(data):

    if not data:
        return

    st.divider()

    st.header("📅 Autonomous Service Orchestration")

    appointment = data["appointment"]

    # -----------------------------------------------------
    # AI Searching Animation
    # -----------------------------------------------------

    progress = st.progress(0)

    status = st.empty()

    search_steps = [

        "📡 Searching nearby authorized service centers...",
        "📍 Calculating shortest route...",
        "👨‍🔧 Checking technician availability...",
        "📅 Finding available service slots...",
        "🤖 Optimizing appointment schedule...",
        "✅ Appointment Reserved"

    ]

    for i, step in enumerate(search_steps):

        status.info(step)

        progress.progress((i + 1) * 16)

        time.sleep(0.5)

    st.success("🎉 Smart Service Appointment Confirmed")

    st.divider()

    # =====================================================
    # SERVICE CENTER DETAILS
    # =====================================================

    left, right = st.columns([2, 1])

    with left:

        st.markdown(f"""
### 🏢 {appointment['service_center']}

📍 **Location:** {appointment['city']}

🗓 **Appointment:** {appointment['slot']}

👨‍🔧 **Technician:** Rajesh Kumar

⏱ **Estimated Waiting:** 20 Minutes

🔧 **Service Type:** Predictive Maintenance

🚗 **Vehicle:** CAR001

📌 **Status:** {appointment['status']}
""")

    with right:

        st.metric(
            "Distance",
            "3.4 km"
        )

        st.metric(
            "Estimated Cost",
            "₹3,500"
        )

        st.metric(
            "Repair Duration",
            "3 Hours"
        )

        st.metric(
            "AI Priority",
            "HIGH"
        )

    st.divider()

    # =====================================================
    # BOOKING STATUS
    # =====================================================

    st.subheader("📊 Booking Status")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Service Center",
        "Confirmed"
    )

    c2.metric(
        "Technician",
        "Assigned"
    )

    c3.metric(
        "Parts",
        "Reserved"
    )

    c4.metric(
        "Customer",
        "Confirmed"
    )

    st.divider()

    # =====================================================
    # SERVICE TIMELINE
    # =====================================================

    st.subheader("🕒 Autonomous Workflow Timeline")

    timeline = [

        "✅ Edge AI detected abnormal behaviour",

        "✅ Failure prediction completed",

        "✅ Android notification delivered",

        "✅ Customer opened notification",

        "✅ AI searched nearby service centers",

        "✅ Best technician selected",

        "✅ Appointment automatically booked",

        "⏳ Vehicle waiting for service",

        "🔧 Predictive maintenance scheduled"

    ]

    for item in timeline:

        st.success(item)

    st.divider()

    # =====================================================
    # ROUTE PREVIEW
    # =====================================================

    st.subheader("🗺 Route Preview")

    st.info("""
Current Location
        │
        │ 3.4 km
        ▼
Authorized Service Center
""")

    st.divider()

    # =====================================================
    # AI DECISION
    # =====================================================

    st.subheader("🤖 Edge AI Decision")

    st.success("""
### Why this Service Center?

✔ Nearest authorized workshop

✔ Required spare parts available

✔ Cooling system specialist available

✔ Lowest waiting time

✔ Highest customer satisfaction rating

✔ AI optimized travel distance

✔ Fastest repair completion

✔ Vehicle health classified as HIGH priority
""")

    st.divider()

    # =====================================================
    # CUSTOMER SUMMARY
    # =====================================================

    st.subheader("📋 Booking Summary")

    st.markdown(f"""
| Item | Details |
|------|---------|
| Vehicle | CAR001 |
| Predicted Failure | {data['prediction']} |
| AI Confidence | {data['confidence']}% |
| Service Center | {appointment['service_center']} |
| Appointment | {appointment['slot']} |
| Estimated Cost | ₹3,500 |
| Expected Repair Time | 3 Hours |
| Status | Confirmed |
""")

    st.success("🚗 Customer can now navigate directly to the selected service center.")

    st.info("➡ Manufacturing Agent has been notified to prepare spare part inventory.")