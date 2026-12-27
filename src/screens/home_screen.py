import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home


def style_home_cards():
    st.markdown(
        """
        <style>
        .block-container {
            max-width: 700px !important;
            padding-top: 0.5rem !important;
            padding-bottom: 0.5rem !important;
        }
        /* logo and title */
        .stMarkdown img:not(.mascot) {
            height: 55px !important;
        }
        .stMarkdown h1 {
            font-size: 2rem !important;
            padding: 0 !important;
        }
        /* cards */
        .st-key-student_card, .st-key-teacher_card {
            background: #E0E3FF;
            border-radius: 2rem;
            padding: 1rem 1.5rem;
            gap: 0.5rem;
        }
        .st-key-student_card h2, .st-key-teacher_card h2 {
            font-size: 1.5rem !important;
            color: #222222 !important;
            padding: 0 !important;
            word-break: keep-all !important;
            overflow-wrap: normal !important;
        }
        .st-key-student_card button, .st-key-teacher_card button {
            background: #5865F2 !important;
        }
                [data-testid="stHeaderActionElements"] {
            display: none !important;
        }
        .stMarkdown h1 {
            text-align: center !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

def portal_card(role, image_url):
    key = role.lower()
    with st.container(key=f"{key}_card"):
        st.markdown(
            f"""
            <div style="padding-bottom:1.25rem;">
                <h2>I'm<br>{role}</h2>
                <img class="mascot" src="{image_url}" alt="{role}"
                     style="height:90px; display:block; margin-top:1rem;">
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(f"{role} Portal", type="primary", icon=":material/arrow_outward:",
                     icon_position="right"):
            st.session_state["login_type"] = key
            st.rerun()


def home_screen():
    header_home()
    style_background_home()
    style_base_layout()
    style_home_cards()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        portal_card("Student", "https://i.ibb.co/844D9Lrt/mascot-student.png")

    with col2:
        portal_card("Teacher", "https://i.ibb.co/CsmQQV6X/mascot-prof.png")

    footer_home()