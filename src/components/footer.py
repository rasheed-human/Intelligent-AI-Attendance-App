import streamlit as st


def footer_home():
    logo_url = "https://i.ibb.co/4r5X1FY/apnacollege.png"
    
    st.markdown(
        """
        <div style="text-align:center; color:white; font-weight:600; margin-top:40px;">
            Created with ❤️ by <span style="color:#FFE600;">Md Rasheed</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer_dashboard():
    st.markdown(
        """
        <style>
        .stApp .dash-footer, .stApp .dash-footer span {
            color: #2B2B3A !important;
            -webkit-text-fill-color: #2B2B3A !important;
        }
        .stApp .dash-footer span.author {
            color: #5865F2 !important;
            -webkit-text-fill-color: #5865F2 !important;
        }
        </style>
        <div class="dash-footer" style="text-align:center; font-weight:700; margin-top:1rem;">
            <span>Created with ❤️ by</span>
            <span class="author">Md Rasheed</span>
        </div>
        """,
        unsafe_allow_html=True,
    )