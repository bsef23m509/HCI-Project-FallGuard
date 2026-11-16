"""
FallGuard — Entry point for the multi-page Streamlit application.
Run from FallGuard/ directory:
    ..\\.venv\\Scripts\\streamlit run frontend\\app.py
"""

import streamlit as st

st.set_page_config(
    page_title="FallGuard",
    page_icon=":material/shield:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Shared session-state initialisation (runs before any page) ───── #
if "demo_role" not in st.session_state:
    st.session_state.demo_role = "elderly"   # "elderly" | "caregiver"

# ── Multi-page navigation ─────────────────────────────────────────── #
page = st.navigation(
    {
        "Monitoring": [
            st.Page(
                "app_pages/monitoring.py",
                title="My Monitoring",
                icon=":material/personal_injury:",
                help=(
                    "Elderly user's monitoring screen. Shows current activity status, "
                    "fall alerts, and the cancellation countdown. Large accessible interface."
                ),
            ),
        ],
        "Caregiver": [
            st.Page(
                "app_pages/caregiver.py",
                title="Caregiver Dashboard",
                icon=":material/dashboard:",
                help=(
                    "Live overview for the family caregiver: active alerts, device "
                    "battery, and quick acknowledgement controls."
                ),
            ),
            st.Page(
                "app_pages/history.py",
                title="Incident History",
                icon=":material/history:",
                help=(
                    "Full history of all recorded incidents with status, timestamps, "
                    "model confidence, and caregiver notes."
                ),
            ),
        ],
        "Tools": [
            st.Page(
                "app_pages/simulator.py",
                title="Device Simulator",
                icon=":material/sensors:",
                help=(
                    "Replay actual SisFall test-set recordings through the trained "
                    "Logistic Regression model to generate real monitoring events."
                ),
            ),
            st.Page(
                "app_pages/about.py",
                title="About & Model",
                icon=":material/info:",
                help=(
                    "Project information, model performance metrics, dataset details, "
                    "and academic disclaimers."
                ),
            ),
        ],
    },
    position="sidebar",
)

page.run()
