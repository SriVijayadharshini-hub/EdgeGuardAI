import streamlit as st
import time


# ==========================================================
# EDGEGUARD AI MOBILE NOTIFICATION
# ==========================================================

def show_mobile_notification(data):

    st.divider()

    st.header("📱 Customer Mobile Notification")

    if "notification_sent" not in st.session_state:
        st.session_state.notification_sent = False

    if "notification_open" not in st.session_state:
        st.session_state.notification_open = False

    # ------------------------------------------------------
    # Send Notification
    # ------------------------------------------------------

    if not st.session_state.notification_sent:

        progress = st.progress(0)
        status = st.empty()

        steps = [

            "📡 Connecting to Mobile Device...",
            "📤 Preparing Personalized Alert...",
            "🔐 Encrypting Notification...",
            "📲 Sending Push Notification...",
            "✅ Notification Delivered"

        ]

        for i, step in enumerate(steps):

            status.info(step)
            progress.progress((i + 1) * 20)

            time.sleep(0.7)

        st.session_state.notification_sent = True
        st.session_state.open_service = True

        st.success("✅ Customer successfully notified.")

    st.divider()

    # ------------------------------------------------------
    # Android Notification UI
    # ------------------------------------------------------

    prediction = data["prediction"]
    confidence = data["confidence"]
    health = data.get("health", 58)
    remaining = data["remaining_life"]

    st.markdown(f"""
<div style="width:370px;
margin:auto;
background:#111827;
border-radius:28px;
padding:18px;
box-shadow:0px 0px 25px rgba(0,212,255,0.5);
color:white;
font-family:Arial;">

<div style="font-size:13px;color:#9CA3AF;">
9:41 AM
</div>

<hr>

<div style="font-size:18px;font-weight:bold;">
🔴 EdgeGuard AI
</div>

<div style="margin-top:12px;font-size:15px;">
<b>Critical Car Health Alert</b>
</div>

<div style="margin-top:10px;">

🚗 Vehicle : CAR001

</div>

<div>

⚠ Issue : {prediction}

</div>

<div>

❤️ Health : {health}%

</div>

<div>

🎯 Confidence : {confidence}%

</div>

<div>

⏳ Remaining Life : {remaining}

</div>

<div style="
margin-top:18px;
padding:10px;
background:#DC2626;
border-radius:12px;
text-align:center;
font-weight:bold;
">

Immediate Service Recommended

</div>

</div>
""", unsafe_allow_html=True)

    st.caption("Android Push Notification Preview")

    st.divider()

    # ------------------------------------------------------
    # Customer Opens Notification
    # ------------------------------------------------------

    st.subheader("📲 Customer Response")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "📱 Open Notification",
            use_container_width=True
        ):

            st.session_state.notification_open = True
            st.session_state.open_service = True

    with col2:

        if st.button(
            "❌ Ignore Alert",
            use_container_width=True
        ):

            st.warning("Customer ignored the notification.")

    # ------------------------------------------------------
    # Notification Opened
    # ------------------------------------------------------

    if st.session_state.notification_open:

        st.success("📲 Notification Opened Successfully")

        st.markdown("""
### Customer View

Hello **Sri**,

EdgeGuard AI has detected abnormal behaviour in your vehicle.

Our Edge AI predicts that the **Cooling Pump** may fail soon.

To avoid an unexpected roadside breakdown, we recommend scheduling a preventive service immediately.

Nearest Authorized Service Center

📍 ABC Motors

Distance : **3.4 km**

Available Slot : **Tomorrow 10:30 AM**

Estimated Cost : **₹3,500**
""")

        st.info("🤖 Voice AI Agent has also initiated an automated call to explain the issue.")

        st.success("➡ Scheduling Agent is now searching for available service slots.")

    st.divider()

    # ------------------------------------------------------
    # Notification Analytics
    # ------------------------------------------------------

    st.subheader("📊 Notification Analytics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Delivery",
        "100%"
    )

    c2.metric(
        "Opened",
        "Yes" if st.session_state.notification_open else "Pending"
    )

    c3.metric(
        "Customer Risk",
        "HIGH"
    )

    c4.metric(
        "Action",
        "Scheduling"
        if st.session_state.notification_open
        else "Waiting"
    )