import streamlit as st
import plotly.express as px
import pandas as pd


def show_executive_analytics():

    st.header("📊 Enterprise Fleet Analytics")

    # ===============================
    # KPI Cards
    # ===============================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🚗 Fleet Size", "1,542")

    with col2:
        st.metric("🟢 Healthy", "1,234")

    with col3:
        st.metric("🟡 Warning", "218")

    with col4:
        st.metric("🔴 Critical", "90")

    st.divider()

    # ===============================
    # Monthly Failures
    # ===============================

    failures = pd.DataFrame({

        "Month":[
            "Jan","Feb","Mar","Apr",
            "May","Jun","Jul","Aug",
            "Sep","Oct","Nov","Dec"
        ],

        "Failures":[
            12,18,20,27,31,36,
            33,28,25,20,18,14
        ]

    })

    fig = px.line(
        failures,
        x="Month",
        y="Failures",
        markers=True,
        title="Monthly Failure Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ===============================
    # Pie Chart
    # ===============================

    fleet = pd.DataFrame({

        "Status":[
            "Healthy",
            "Warning",
            "Critical"
        ],

        "Vehicles":[
            1234,
            218,
            90
        ]

    })

    fig = px.pie(
        fleet,
        names="Status",
        values="Vehicles",
        title="Fleet Health Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ===============================
    # Failure Categories
    # ===============================

    category = pd.DataFrame({

        "Component":[
            "Cooling Pump",
            "Brake",
            "Battery",
            "Oil System",
            "Sensors"
        ],

        "Failures":[
            183,
            94,
            67,
            42,
            28
        ]

    })

    fig = px.bar(
        category,
        x="Component",
        y="Failures",
        title="Failure Category Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ===============================
    # Service Bookings
    # ===============================

    bookings = pd.DataFrame({

        "Week":[
            "W1","W2","W3","W4",
            "W5","W6","W7","W8"
        ],

        "Bookings":[
            21,25,29,34,
            39,37,42,45
        ]

    })

    fig = px.area(
        bookings,
        x="Week",
        y="Bookings",
        title="Weekly Service Bookings"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ===============================
    # AI Performance
    # ===============================

    st.subheader("🤖 AI Performance")

    c1,c2,c3,c4 = st.columns(4)

    with c1:
        st.metric("Prediction Accuracy","96.2%")

    with c2:
        st.metric("Precision","94.1%")

    with c3:
        st.metric("Early Detection","91.8%")

    with c4:
        st.metric("Prevented Breakdowns","83%")