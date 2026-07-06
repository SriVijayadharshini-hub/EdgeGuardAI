import streamlit as st


def load_css():

    st.markdown("""
    <style>

    .main {
        background-color:#0E1117;
    }

    div[data-testid="metric-container"]{
        background:#1C2333;
        border-radius:15px;
        padding:15px;
        border:1px solid #2E3A4D;
        box-shadow:0px 2px 8px rgba(0,0,0,0.4);
    }

    div[data-testid="metric-container"]:hover{
        border:1px solid #00D4FF;
    }

    .stButton>button{

        background:#00D4FF;

        color:white;

        border-radius:10px;

        border:none;

        height:45px;

        font-weight:bold;

    }

    .stButton>button:hover{

        background:#009FCC;

        color:white;

    }

    h1,h2,h3{

        color:white;

    }

    </style>

    """, unsafe_allow_html=True)