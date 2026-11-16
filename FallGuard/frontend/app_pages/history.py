"""
FallGuard — Incident History

Full filterable table of all recorded incidents.
Useful for reviewing model accuracy over a demo session.
"""

import streamlit as st
import pandas as pd
from app_pages._api import api_get, backend_alive, INCIDENT_STATUS_ICON

ALL_STATUSES = [
    "DETECTED", "ALERTED", "CANCELLED", "CONFIRMED", "ACKNOWLEDGED", "NO_RESPONSE"
]

DISPLAY_COLS = {
    "ID":            "ID",
    "Time":          "Detected at",
    "Ground truth":  "Ground truth",
    "Predicted":     "Predicted",
    "Fall prob.":    "Fall probability",
    "Conf.":         "Confidence",
    "Status":        "Status",
    "False alarm":   "False alarm",
    "Carer note":    "Carer note",
}


def _build_rows(incidents: list) -> pd.DataFrame:
    rows = []
    for inc in incidents:
        rows.append({
            "ID":           inc.get("id"),
            "Time":         (inc.get("created_at") or "")[:19].replace("T", " "),
            "Ground truth": (inc.get("ground_truth_class") or "—").replace("_", " ").title(),
            "Predicted":    (inc.get("predicted_class") or "—").replace("_", " ").title(),
            "Fall prob.":   round(inc.get("fall_probability") or 0.0, 3),
            "Conf.":        round(inc.get("confidence") or 0.0, 3),
            "Status":       f"{INCIDENT_STATUS_ICON.get(inc.get('status',''), '')} {inc.get('status','')}",
            "False alarm":  "Yes" if inc.get("is_false_alarm") else "No",
            "Carer note":   inc.get("caregiver_note") or "—",
        })
    return pd.DataFrame(rows) if rows else pd.DataFrame(columns=list(DISPLAY_COLS))


# ── Page layout ───────────────────────────────────────────────────── #
st.markdown("## :material/history: Incident History")
st.caption("All incidents generated during this session. Incidents persist in the local SQLite database.")

alive = backend_alive()
if not alive:
    st.error("Cannot reach the monitoring service. Start the FallGuard backend.")
else:
    incidents = api_get("/incidents?limit=200")

    if "error" in incidents:
        st.error(incidents["error"])
    elif not isinstance(incidents, list) or len(incidents) == 0:
        st.info(
            "No incidents recorded yet. Use the **Device Simulator** to generate events.",
            icon=":material/sensors:",
        )
    else:
        # ── Filters ──────────────────────────────────────────────── #
        with st.expander(":material/filter_list: Filters", expanded=False):
            col_s, col_fa = st.columns(2)
            with col_s:
                selected_statuses = st.multiselect(
                    "Status",
                    options=ALL_STATUSES,
                    default=ALL_STATUSES,
                    placeholder="All statuses",
                )
            with col_fa:
                fa_choice = st.radio(
                    "False alarms",
                    options=["All", "False alarms only", "True events only"],
                    horizontal=True,
                )

        # Apply filters
        filtered = incidents
        if selected_statuses:
            filtered = [i for i in filtered if i.get("status") in selected_statuses]
        if fa_choice == "False alarms only":
            filtered = [i for i in filtered if i.get("is_false_alarm")]
        elif fa_choice == "True events only":
            filtered = [i for i in filtered if not i.get("is_false_alarm")]

        # ── Summary metrics ───────────────────────────────────────── #
        n_total  = len(incidents)
        n_shown  = len(filtered)
        n_alerted = sum(1 for i in incidents if i.get("status") in ("ALERTED", "ACKNOWLEDGED", "CONFIRMED", "NO_RESPONSE"))
        n_cancel  = sum(1 for i in incidents if i.get("status") == "CANCELLED")

        with st.container(horizontal=True):
            st.metric("Total incidents",  n_total,   border=True)
            st.metric("Alerted / escalated", n_alerted, border=True)
            st.metric("Cancelled (false alarms)", n_cancel, border=True)
            st.metric("Showing", n_shown, border=True)

        # ── Table ─────────────────────────────────────────────────── #
        st.divider()
        df = _build_rows(filtered)
        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True,
            column_config={
                "ID":          st.column_config.NumberColumn("ID", width="small"),
                "Fall prob.":  st.column_config.ProgressColumn(
                    "Fall probability", min_value=0, max_value=1, format="%.3f"
                ),
                "Conf.":       st.column_config.ProgressColumn(
                    "Confidence", min_value=0, max_value=1, format="%.3f"
                ),
            },
            alt="Incident history table",
        )

        # ── Model accuracy note ───────────────────────────────────── #
        st.divider()
        with st.expander(":material/analytics: Model performance note", expanded=False):
            st.warning(
                "The trained Logistic Regression model achieves **55.1% test accuracy** "
                "and **0.531 ROC-AUC** on the SisFall Enhanced dataset — essentially "
                "near chance level. The 16 statistical features extracted from the "
                "pre-normalised 1-D signal do not discriminate well between fall and "
                "non-fall windows. This is documented honestly for academic transparency. "
                "Fall recall is 41.9% (missed falls ≈ 58%). These limitations are "
                "discussed in the project report under Model Evaluation.",
                title=":material/warning: Academic disclaimer",
                icon=":material/analytics:",
            )
            st.caption(
                "Ground truth labels come from the SisFall Enhanced dataset test split "
                "(y_test_3). Compare 'Ground truth' vs 'Predicted' columns above to see "
                "where the model agrees or disagrees."
            )
