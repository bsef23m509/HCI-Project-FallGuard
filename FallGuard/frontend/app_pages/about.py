"""Project scope and design rationale for the FallGuard demonstration."""

import streamlit as st

st.markdown("## :material/info: About FallGuard")
st.caption("Undergraduate HCI prototype")

with st.container(border=True):
    st.markdown(
        "FallGuard demonstrates how an older adult and a family caregiver might "
        "handle a possible fall. The browser demo covers the countdown, false-alarm "
        "cancellation, caregiver acknowledgement, and incident history."
    )
    st.markdown(
        "The watch and mobile caregiver interfaces are design prototypes. "
        "The watch concept uses a vibration, a visual countdown, and a single "
        "physical button to cancel an alert."
    )

st.subheader("How the simulation works")
st.markdown(
    "The Device Simulator replays SisFall-derived inputs. A Logistic Regression "
    "component triggers demo events that FastAPI records in SQLite and Streamlit displays."
)
st.warning(
    "The classifier has not been validated for fall detection. Alerts, device status, "
    "and battery readings are simulated. This prototype is for demonstrating the interaction flow.",
    title="Simulation scope",
    icon=":material/warning:",
)

st.subheader("Interaction design")
st.markdown(
    "- Plain-language status, with text and icons alongside colour\n"
    "- Large monitoring actions and clear feedback after each action\n"
    "- A caregiver view for reviewing and acknowledging simulated alerts"
)
