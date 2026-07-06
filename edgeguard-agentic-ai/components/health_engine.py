import streamlit as st
import plotly.graph_objects as go


def show_health_gauge(score):

    fig = go.Figure(
        go.Indicator(

            mode="gauge+number",

            value=score,

            title={
                "text": "Vehicle Health Score"
            },

            gauge={

                "axis": {
                    "range": [0, 100]
                },

                "bar": {
                    "color": "darkgreen"
                },

                "steps": [

                    {
                        "range": [0, 40],
                        "color": "#ff4d4d"
                    },

                    {
                        "range": [40, 70],
                        "color": "#ffcc00"
                    },

                    {
                        "range": [70, 100],
                        "color": "#66ff66"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "red",
                        "width": 4
                    },

                    "thickness": 0.8,

                    "value": score

                }

            }

        )
    )

    fig.update_layout(
        height=350
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )