"""
FallGuard — My Monitoring (Elderly User Interface)

HCI design principles applied:
- Very large text (32–40 px headings) for low-vision accessibility
- Large touch targets (≥48 px buttons)
- Status communicated by colour + icon + text (not colour alone — WCAG 1.4.1)
- Minimal navigation: everything on one screen
- Simple language, no technical jargon
- Immediate feedback on every action
- Auto-refreshes every second so the countdown stays accurate
"""

import streamlit as st
from app_pages._api import api_get, api_post, backend_alive

# ── Page-scoped CSS targeting specific keys ───────────────────────── #
# Only added when user explicitly needs it for accessibility (large text,
# coloured status banners). Targets .st-key-<key> so it doesn't bleed.
st.html("""
<style>
/* Status banner — large accessible card */
.fallguard-status {
    padding: 2rem 2.5rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    color: #ffffff;
}
.fallguard-status h1 { font-size: 2.4rem; margin: 0 0 0.4rem 0; }
.fallguard-status p  { font-size: 1.3rem; margin: 0; opacity: 0.92; }

.fg-normal   { background: #1a7a3f; }
.fg-countdown { background: #b35a00; }
.fg-alerted  { background: #b30000; }

/* Large accessible buttons */
.st-key-btn_ok    button,
.st-key-btn_help  button {
    font-size: 1.3rem !important;
    font-weight: 600 !important;
    min-height: 56px !important;
    border-radius: 10px !important;
}
.st-key-btn_ok   button { background: #1a7a3f !important; color: #fff !important; }
.st-key-btn_help button { background: #b30000 !important; color: #fff !important; }
</style>
""")


# ── Main status fragment (reruns every second) ────────────────────── #
@st.fragment(run_every=1)
def monitoring_status_panel() -> None:
    status_data = api_get("/status")

    if "error" in status_data:
        st.error(
            "Cannot reach the monitoring service.",
            title=":material/signal_disconnected: Connection error",
        )
        st.caption(status_data["error"])
        return

    mon_status  = status_data.get("monitoring_status", "NORMAL")
    incident    = status_data.get("active_incident")
    countdown   = status_data.get("countdown_seconds_remaining")
    battery     = status_data.get("battery", 85)
    pred_class  = status_data.get("last_predicted_class") or "—"
    fall_prob   = status_data.get("last_fall_probability")

    # ── Status banner ─────────────────────────────────────────────── #
    if mon_status == "NORMAL":
        st.html("""
        <div class="fallguard-status fg-normal" role="status" aria-live="polite">
            <h1>✓ All is well</h1>
            <p>Monitoring is active — no fall has been detected.</p>
        </div>
        """)

    elif mon_status == "COUNTDOWN":
        remaining = countdown if countdown is not None else 0
        bar_pct   = remaining / 10
        st.html(f"""
        <div class="fallguard-status fg-countdown" role="alert" aria-live="assertive">
            <h1>⚠ Unusual movement detected</h1>
            <p>Your carer will be notified in <strong>{remaining} seconds</strong>
               unless you cancel.</p>
        </div>
        """)
        st.progress(min(bar_pct, 1.0), text=f"Time remaining: {remaining}s")

    elif mon_status == "ALERTED":
        st.html("""
        <div class="fallguard-status fg-alerted" role="alert" aria-live="assertive">
            <h1>🚨 Alert sent to your carer</h1>
            <p>Help is on the way. Your carer has been notified (simulated).</p>
        </div>
        """)

    # ── Action buttons (only visible when needed) ─────────────────── #
    if mon_status in ("COUNTDOWN",):
        inc_id = incident.get("id") if incident else None
        col1, col2 = st.columns(2)
        with col1:
            if st.button(
                "✓  I'm OK — Cancel Alert",
                key="btn_ok",
                width="stretch",
                help="Press this if you are fine and the alert is a false alarm.",
            ):
                if inc_id:
                    result = api_post(f"/incidents/{inc_id}/cancel")
                    if "error" in result:
                        st.error(result["error"])
                    else:
                        st.success("Alert cancelled — monitoring continues normally.")
                else:
                    st.warning("No active incident found to cancel.")
        with col2:
            # Two-step confirmation for irreversible "confirm" action (H11 severity 3)
            if not st.session_state.get("help_confirm_pending"):
                if st.button(
                    "🚨  Get Help Now",
                    key="btn_help",
                    width="stretch",
                    help="Press this if you have fallen and need your carer to come.",
                ):
                    st.session_state["help_confirm_pending"] = True
            else:
                st.warning(
                    "**Are you sure?** This will immediately notify your carer.",
                    icon=":material/emergency:",
                )
                c_yes, c_no = st.columns(2)
                with c_yes:
                    if st.button("Yes — notify my carer", key="btn_help_yes",
                                 width="stretch", type="primary"):
                        st.session_state["help_confirm_pending"] = False
                        if inc_id:
                            result = api_post(f"/incidents/{inc_id}/confirm")
                            if "error" in result:
                                st.error(result["error"])
                            else:
                                st.success("Emergency alert sent to your carer (simulated).")
                        else:
                            st.warning("No active incident found to confirm.")
                with c_no:
                    if st.button("No — go back", key="btn_help_no", width="stretch"):
                        st.session_state["help_confirm_pending"] = False

    elif mon_status == "ALERTED":
        inc_id = incident.get("id") if incident else None
        st.info(
            "Your carer has been notified. If this was a false alarm, "
            "ask your carer to cancel it on the Caregiver Dashboard.",
            title=":material/info: Waiting for caregiver",
        )

    # ── Device / reading info strip ───────────────────────────────── #
    st.divider()
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(
            "Monitoring",
            "Active",
            border=True,
            help="Whether the sensor simulation is running.",
        )
    with c2:
        battery_delta = None
        battery_color = "normal"
        st.metric(
            "Battery (simulated)",
            f"{battery}%",
            border=True,
            help="Simulated wearable device battery level.",
        )
    with c3:
        st.metric(
            "Last reading",
            pred_class.replace("_", " ").title() if pred_class != "—" else "—",
            border=True,
            help="Most recent model prediction from the sensor simulation.",
        )

    if fall_prob is not None:
        st.caption(f"Fall probability: {fall_prob:.3f}  •  Threshold: 0.5")


# ── Page layout ───────────────────────────────────────────────────── #
st.markdown("## 🛡️ Your Safety Monitor")
st.caption(
    "FallGuard is watching over you. If unusual movement is detected, "
    "you will see an alert here. This is a simulation-based research prototype."
)

alive = backend_alive()
if not alive:
    st.error(
        "Cannot reach the monitoring service. "
        "Please start the FallGuard backend (`uvicorn backend.main:app --port 8000`).",
        title=":material/signal_disconnected: Service offline",
    )
else:
    monitoring_status_panel()

    # ── Go to Device Simulator hint ──────────────────────────────── #
    st.divider()
    st.info(
        "To generate a monitoring event, open **Device Simulator** in the sidebar "
        "and step through sensor windows from the SisFall dataset.",
        title=":material/sensors: How to trigger an alert",
    )
