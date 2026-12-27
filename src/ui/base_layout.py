import streamlit as st


def style_background_home():
    st.markdown(
        """
        <style>
        .stApp {
            background: #5865F2 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    st.markdown(
        """
        <style>
        .stApp { background: #E0E3FF !important; }
        .block-container {
            max-width: 700px !important;
            padding-top: 1rem !important;
        }

        /* smaller headings, no broken words */
        .stApp h1, .stApp h2 {
            font-size: 1.6rem !important;
            padding: 0 !important;
            word-break: keep-all !important;
            overflow-wrap: normal !important;
        }
        .stApp [data-testid="stHeading"] h2 {
            font-size: 1.9rem !important;
            color: #2B2B3A !important;
        }

        /* light input boxes, dark text */
        .stApp [data-testid="stWidgetLabel"] p { color: #2B2B3A !important; }
        .stApp [data-testid="stTextInput"] div[data-baseweb="input"],
        .stApp [data-testid="stTextInput"] div[data-baseweb="base-input"],
        .stApp [data-testid="stTextInput"] input {
            background: #F0F2F8 !important;
            color: #2B2B3A !important;
            -webkit-text-fill-color: #2B2B3A !important;
        }

        /* blue eye and Login Instead buttons */
        .stApp [data-testid="stTextInput"] button,
        .stApp button[kind="primary"] {
            background: #5865F2 !important;
        }
        .stApp [data-testid="stTextInputRootElement"] {
            background: #F0F2F8 !important;
            border: none !important;
            border-radius: 0.75rem !important;
            overflow: hidden;
        }
        .stApp [data-testid="stTextInputRootElement"] div {
            background: transparent !important;
            border: none !important;
        }
        .stApp [data-testid="stTextInputRootElement"] button {
            margin: 4px !important;
            padding: 4px 16px !important;
            border-radius: 1.5rem !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

def style_base_layout():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

        /* Hide top bar, menu, and footer of Streamlit */
        #MainMenu, footer, header {
            visibility: hidden;
        }

        .block-container {
            padding-top: 1.5rem !important;
        }

        h1, h2 {
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 3.5rem !important;
            line-height: 1.1 !important;
            margin-bottom: 0rem !important;
        }

        h3,h4,p{
        font-family:'Outfit',sans-serif;
        }
        button{
            border-radius:1.5rem !important;
            background:#E86F2C !important;
            color :white !important;
            padding:10px 20px !important;
            border:none !important;
            transition:transform 0.25s ease-in-out !important;
        }

        button[kind='secondary']{
            border-radius:1.5rem !important;
            background:#E8459E !important;
            color :white !important;
            padding:10px 20px !important;
            border:none !important;
            transition:transform 0.25s ease-in-out !important;
        }

        button[kind='tertiary']{
            border-radius:1.5rem !important;
            background:black !important;
            color :white !important;
            padding:10px 20px !important;
            border:none !important;
            transition:transform 0.25s ease-in-out !important;
        }

        button:hover{
         transform:scale(1.05)
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
