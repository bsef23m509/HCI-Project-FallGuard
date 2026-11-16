"""
FallGuard — Caregiver Dashboard

Shows live monitoring status, active alerts requiring action, and recent incidents.
Active alerts and KPIs auto-refresh every 5 seconds via @st.fragment(run_every=5).
"""

import streamlit as st
from app_pages._api import api_get, api_post, backend_alive, INCIDENT_STATUS_ICON

MONITORED_PERSON = "Margaret Chen"


# ── KPI and active-alerts section (auto-refreshes) ───────────────── #
@st.fragment(run_every=5)
def live_dashboard() -> None:
    status_data = api_get("/status")
    device_data = api_get("/device")
    incidents   = api_get("/incidents")
    active      = api_get("/incidents/active")

    if "error" in status_data:
        st.error(status_data["error"], title=":material/signal_disconnected: Backend unreachable")
        return

    mon_status  = status_data.get("monitoring_status", "NORMAL")
    battery     = device_data.get("simulated_battery", 85) if isinstance(device_data, dict) else 85
    n_active    = len(active) if isinstance(active, list) else 0
    n_total     = len(incidents) if isinstance(incidents, list) else 0
    n_ack       = sum(1 for i in incidents if isinstance(incidents, list) and i.get("status") == "ACKNOWLEDGED") if isinstance(incidents, list) else 0
    n_cancel    = sum(1 for i in incidents if isinstance(incidents, list) and i.get("status") == "CANCELLED") if isinstance(incidents, list) else 0

    # ── Status banner ───────────────────────────────────────────── #
    if mon_status == "NORMAL":
        st.success(
            f"**{MONITORED_PERSON}** — monitoring is active and all readings are normal.",
            icon=":material/check_circle:",
        )
    elif mon_status == "COUNTDOWN":
        countdown = status_data.get("countdown_seconds_remaining", 0)
        st.warning(
            f"**{MONITORED_PERSON}** — unusual movement detected. "
            f"Alert in **{countdown}s** unless cancelled.",
            icon=":material/warning:",
        )
    elif mon_status == "ALERTED":
        st.error(
            f"**{MONITORED_PERSON}** — an emergency alert has been sent. "
            "Acknowledge below once you have responded.",
            icon=":material/emergency:",
        )

    # ── KPI row ─────────────────────────────────────────────────── #
    with st.container(horizontal=True):
        st.metric("Active alerts",    n_active,  border=True,
                  help="Alerts waiting for your acknowledgement.")
        st.metric("Total incidents",  n_total,   border=True,
                  help="All incidents ever recorded.")
        st.metric("Acknowledged",     n_ack,     border=True,
                  help="Incidents you have already responded to.")
        st.metric("False alarms",     n_cancel,  border=True,
                  help="Incidents cancelled by the monitored person.")
        st.metric("Device battery",   f"{battery}%", border=True,
                  help="Simulated wearable device battery level.")

    # ── Active alerts ────────────────────────────────────────────── #
    st.subheader(":material/notifications_active: Active alerts")
    if n_active == 0:
        st.success("No active alerts — monitoring is normal.", icon=":material/check:")
    else:
        for inc in (active if isinstance(active, list) else []):
            _render_active_alert(inc)


def _render_active_alert(inc: dict) -> None:
    iid       = inc.get("id")
    status    = inc.get("status", "?")
    pred      = inc.get("predicted_class", "?").replace("_", " ").title()
    conf      = inc.get("confidence", 0.0)
    fall_prob = inc.get("fall_probability", 0.0)
    battery   = inc.get("simulated_battery", "?")
    icon      = INCIDENT_STATUS_ICON.get(status, "❓")
    ts        = (inc.get("created_at") or "")[:19].replace("T", " ")

    with st.container(border=True):
        col_info, col_action = st.columns([3, 1])
        with col_info:
            st.markdown(
                f"**Incident #{iid}** &nbsp; {icon} **{status}** &nbsp;|&nbsp; "
                f":material/personal_injury: **{pred}** &nbsp; "
                f"(confidence {conf:.2f})"
            )
            st.caption(
                f"Detected: {ts}  •  "
                f"Fall probability: {fall_prob:.3f}  •  "
                f"Battery: {battery}%"
            )
        with col_action:
            note_key = f"note_{iid}"
            note = st.text_input(
                "Carer note",
                key=note_key,
                placeholder="Add a note…",
                label_visibility="collapsed",
            )
            if st.button(
                ":material/check: Acknowledge",
                key=f"ack_{iid}",
                width="stretch",
                help="Confirm you have received and responded to this alert.",
            ):
                result = api_post(
                    f"/incidents/{iid}/acknowledge",
                    {"caregiver_note": note},
                )
                if "error" in result:
                    st.error(result["error"])
                else:
                    saved_note = result.get("caregiver_note") or ""
                    msg = f"Incident #{iid} acknowledged."
                    if saved_note:
                        msg += f'  \nNote saved: *"{saved_note}"*'
                    st.success(msg)


# ── Recent incidents preview ─────────────────────────────────────── #
def recent_incidents_preview() -> None:
    incidents = api_get("/incidents?limit=10")
    if "error" in incidents or not isinstance(incidents, list):
        return

    st.subheader(":material/history: Recent incidents")
    if not incidents:
        st.info("No incidents recorded yet.")
        return

    rows = []
    for inc in incidents[:10]:
        rows.append({
            "ID":         inc.get("id"),
            "Time":       (inc.get("created_at") or "")[:19].replace("T", " "),
            "Predicted":  inc.get("predicted_class", "?").replace("_", " ").title(),
            "Conf.":      f"{inc.get('confidence', 0):.2f}",
            "Status":     f"{INCIDENT_STATUS_ICON.get(inc.get('status',''), '')} {inc.get('status','')}",
            "Carer note": inc.get("caregiver_note") or "—",
        })

    import pandas as pd
    st.dataframe(
        pd.DataFrame(rows),
        hide_index=True,
        use_container_width=False,
        width=900,
        alt="Recent incidents",
    )
    st.caption("Showing last 10 incidents. See **Incident History** for the full list.")


# ── Page layout ───────────────────────────────────────────────────── #
st.markdown(f"## :material/dashboard: Caregiver Dashboard")
st.caption(f"Monitoring: **{MONITORED_PERSON}** · Device: WristGuard Simulator")

alive = backend_alive()
if not alive:
    st.error(
        "Cannot reach the monitoring service. Start the FallGuard backend.",
        title=":material/signal_disconnected: Service offline",
    )
else:
    live_dashboard()
    st.divider()
    recent_incidents_preview()

    # ── Refresh hint ─────────────────────────────────────────────── #
    st.divider()
    st.caption(
        ":material/autorenew: Dashboard refreshes automatically every 5 seconds. "
        "Active alerts update every second on the **My Monitoring** page."
    )
