import streamlit as st
import plotly.graph_objects as go


def show_vehicle_gauge(health):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=health,

            title={
                "text": "Vehicle Health Score"
            },

            gauge={
                "axis": {
                    "range": [0, 100]
                },

                "bar": {
                    "color": "green"
                },

                "steps": [

                    {
                        "range": [0, 40],
                        "color": "#ff4b4b"
                    },

                    {
                        "range": [40, 70],
                        "color": "#f4c542"
                    },

                    {
                        "range": [70, 100],
                        "color": "#4CAF50"
                    }

                ],

                "threshold": {
                    "line": {
                        "color": "red",
                        "width": 4
                    },

                    "thickness": 0.8,

                    "value": health
                }
            }
        )
    )

    fig.update_layout(
        height=350,
        margin=dict(l=30, r=30, t=50, b=20)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )