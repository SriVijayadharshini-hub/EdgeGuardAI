import streamlit as st
import plotly.graph_objects as go


def show_health_gauge(data):

    st.header("🚗 Live Vehicle Health Gauge")

    health = data["health_score"]

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=health,

        number={
            "suffix": "%",
            "font": {"size": 48}
        },

        title={
            "text": "Vehicle Health",
            "font": {"size": 28}
        },

        gauge={

            "axis": {
                "range": [0, 100]
            },

            "bar": {
                "color": "darkblue"
            },

            "steps": [

                {
                    "range": [0, 40],
                    "color": "#ff4d4d"
                },

                {
                    "range": [40, 70],
                    "color": "#ffd633"
                },

                {
                    "range": [70, 100],
                    "color": "#66cc66"
                }

            ],

            "threshold": {

                "line": {
                    "color": "red",
                    "width": 6
                },

                "thickness": 0.8,

                "value": health

            }

        }

    ))

    fig.update_layout(
        height=420,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    if health >= 80:
        st.success("🟢 Vehicle operating normally.")

    elif health >= 60:
        st.warning("🟡 Vehicle health degrading. Preventive maintenance recommended.")

    else:
        st.error("🔴 Critical condition detected. Immediate service required.")