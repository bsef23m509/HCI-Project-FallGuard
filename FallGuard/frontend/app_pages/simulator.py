"""
FallGuard — Device Simulator

30-window curated demo sequence. Auto-navigates to My Monitoring when a fall
incident is created so the user sees the alert countdown immediately.
"""

import streamlit as st
import pandas as pd
from app_pages._api import api_get, api_post, backend_alive

# ── Session-state init ────────────────────────────────────────────── #
def _init() -> None:
    defaults = {
        "sim_step":     0,
        "sim_running":  False,
        "sim_history":  [],
        "sim_windows":  None,
        "sim_last":     None,
        "_go_monitor":  False,  # set True to trigger switch to monitoring page
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _load_windows() -> list:
    if st.session_state.sim_windows is None:
        resp = api_get("/simulate/demo-windows")
        if isinstance(resp, dict) and "windows" in resp:
            st.session_state.sim_windows = resp["windows"]
        else:
            st.session_state.sim_windows = []
    return st.session_state.sim_windows


def _send(window_index: int) -> tuple[dict | None, str | None]:
    r = api_post("/simulate", {"window_index": window_index})
    if "error" in r:
        return None, r["error"]
    return r, None


def _record(step: int, win_idx: int, result: dict) -> dict:
    pred = result.get("prediction", {})
    entry = {
        "step":         step,
        "window_index": win_idx,
        "ground_truth": result.get("ground_truth", "?"),
        "predicted":    pred.get("predicted_class", "?"),
        "fall_prob":    pred.get("class_probabilities", {}).get("fall", 0.0),
        "incident":     result.get("incident_created") is not None,
    }
    st.session_state.sim_history.append(entry)
    st.session_state.sim_last = result
    return entry


# ── Auto-advance (fast: every 0.5 s) ─────────────────────────────── #
@st.fragment(run_every=0.5)
def _auto_runner() -> None:
    if not st.session_state.sim_running:
        return

    windows = st.session_state.sim_windows or []
    step    = st.session_state.sim_step

    if step >= len(windows):
        st.session_state.sim_running = False
        return

    # Pre-check for active alert
    status = api_get("/status")
    if isinstance(status, dict) and status.get("monitoring_status") in ("COUNTDOWN", "ALERTED"):
        st.session_state.sim_running = False
        st.session_state._go_monitor = True
        st.rerun(scope="app")
        return

    win    = windows[step]
    result, err = _send(win["window_index"])

    if err:
        st.session_state.sim_running = False
        if "409" in str(err) or "countdown" in str(err).lower():
            st.session_state._go_monitor = True
            st.rerun(scope="app")
        return

    _record(step, win["window_index"], result)
    st.session_state.sim_step = step + 1

    if result.get("incident_created"):
        st.session_state.sim_running = False
        st.session_state._go_monitor = True
        st.rerun(scope="app")


# ═══════════════════════════════ PAGE ═══════════════════════════════ #
_init()

# Auto-switch must happen at page-top, before any other rendering
if st.session_state._go_monitor:
    st.session_state._go_monitor = False
    st.switch_page("app_pages/monitoring.py")

st.markdown("## :material/sensors: Device Simulator")
st.caption(
    "Replays real SisFall test-set recordings. "
    "When a fall is predicted the app switches to **My Monitoring** automatically."
)

if not backend_alive():
    st.error("Cannot reach backend. Start uvicorn on port 8000.")
    st.stop()

windows = _load_windows()
total   = len(windows)
step    = st.session_state.sim_step

if not windows:
    st.error("Could not load demo windows.")
    st.stop()

# ── Active alert banner ───────────────────────────────────────────── #
status_data  = api_get("/status")
mon_status   = status_data.get("monitoring_status", "NORMAL") if isinstance(status_data, dict) else "NORMAL"
alert_active = mon_status in ("COUNTDOWN", "ALERTED")

if alert_active:
    if st.button(
        f":material/warning: {mon_status} — go to My Monitoring →",
        type="primary",
        width="stretch",
    ):
        st.switch_page("app_pages/monitoring.py")

# ── Progress bar ──────────────────────────────────────────────────── #
pct = step / total if total else 0
st.progress(pct, text=f"Step {step} / {total}")

# ── Last result card ──────────────────────────────────────────────── #
if st.session_state.sim_last:
    result    = st.session_state.sim_last
    pred      = result.get("prediction", {})
    pred_cls  = (pred.get("predicted_class") or "?").replace("_", " ").title()
    gt        = (result.get("ground_truth") or "?").replace("_", " ").title()
    fall_prob = pred.get("class_probabilities", {}).get("fall", 0.0)
    incident  = result.get("incident_created")

    if incident:
        st.error(
            f"**Fall predicted** — incident #{incident.get('id')} created · "
            f"Ground truth: {gt} · Fall probability: {fall_prob:.3f}",
            icon=":material/warning:",
        )
    else:
        st.success(
            f"**{pred_cls}** · fall prob {fall_prob:.3f} · GT: {gt}",
            icon=":material/check:",
        )

# ── Controls ──────────────────────────────────────────────────────── #
c_info, c_step, c_auto, c_reset = st.columns([2, 2, 2, 1])

with c_info:
    if step < total:
        nxt = windows[step]
        st.caption(f"**Next:** window {nxt['window_index']}  \n"
                   f"GT: {nxt['ground_truth'].replace('_',' ').title()}")
    else:
        st.caption("All steps complete")

with c_step:
    if st.button(
        ":material/step_over: Step",
        width="stretch",
        disabled=(step >= total or alert_active or st.session_state.sim_running),
        key="btn_step",
    ):
        win    = windows[step]
        result, err = _send(win["window_index"])
        if err:
            st.error(err)
        else:
            _record(step, win["window_index"], result)
            st.session_state.sim_step = step + 1
            if result.get("incident_created"):
                st.switch_page("app_pages/monitoring.py")

with c_auto:
    if not st.session_state.sim_running:
        if st.button(
            ":material/play_arrow: Auto-run",
            width="stretch",
            disabled=(step >= total or alert_active),
            key="btn_auto",
        ):
            st.session_state.sim_running = True
    else:
        if st.button(":material/stop: Stop", width="stretch",
                     type="primary", key="btn_stop"):
            st.session_state.sim_running = False

with c_reset:
    if st.button(":material/restart_alt:", key="btn_reset",
                 help="Reset to step 0"):
        st.session_state.sim_step    = 0
        st.session_state.sim_running = False
        st.session_state.sim_history = []
        st.session_state.sim_last    = None

# Fragment always registered so the timer fires when auto-running
_auto_runner()

# ── Upcoming steps ────────────────────────────────────────────────── #
if step < total:
    with st.expander(f"Remaining steps ({total - step} left)", expanded=False):
        rows = [{"Step": w["step"], "Window": w["window_index"],
                 "Ground truth": w["ground_truth"].replace("_"," ").title()}
                for w in windows[step:step+10]]
        st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
        if total - step > 10:
            st.caption(f"…and {total - step - 10} more")

# ── History ───────────────────────────────────────────────────────── #
history = st.session_state.sim_history
if history:
    st.divider()
    df = pd.DataFrame(history)

    with st.container(horizontal=True):
        st.metric("Steps sent",      len(df),                                     border=True)
        st.metric("Falls predicted", int((df["predicted"] == "fall").sum()),      border=True)
        st.metric("Alerts created",  int(df["incident"].sum()),                   border=True)
        st.metric("GT falls",        int((df["ground_truth"] == "fall").sum()),   border=True)

    chart_df = pd.DataFrame({"step": df["step"], "Fall prob": df["fall_prob"].round(3)}).set_index("step")
    st.bar_chart(chart_df, y="Fall prob", color="#1565C0", height=160)

    with st.expander("Step log", expanded=False):
        display = df[["step","window_index","ground_truth","predicted","fall_prob","incident"]].copy()
        display.columns = ["Step","Window","Ground truth","Predicted","Fall prob.","Alert?"]
        display["Ground truth"] = display["Ground truth"].str.replace("_"," ").str.title()
        display["Predicted"]    = display["Predicted"].str.replace("_"," ").str.title()
        display["Fall prob."]   = display["Fall prob."].round(3)
        display["Alert?"]       = display["Alert?"].map({True:"Yes", False:"No"})
        st.dataframe(display, hide_index=True, use_container_width=True)

# ── Advanced ──────────────────────────────────────────────────────── #
with st.expander(":material/settings: Advanced — custom window index", expanded=False):
    custom_idx = st.number_input("Window index (0–56651)", min_value=0,
                                 max_value=56651, value=0, step=1, key="custom_idx")
    if st.button("Send", key="btn_custom", disabled=alert_active):
        result, err = _send(custom_idx)
        if err:
            st.error(err)
        else:
            pred_c = (result.get("prediction",{}).get("predicted_class") or "?").replace("_"," ").title()
            fp     = result.get("prediction",{}).get("class_probabilities",{}).get("fall",0.0)
            gt     = (result.get("ground_truth") or "?").replace("_"," ").title()
            inc    = result.get("incident_created")
            if inc:
                st.error(f"Fall predicted — incident #{inc.get('id')} · GT: {gt} · prob: {fp:.3f}")
                st.switch_page("app_pages/monitoring.py")
            else:
                st.success(f"Predicted: {pred_c} · fall prob: {fp:.3f} · GT: {gt}")
