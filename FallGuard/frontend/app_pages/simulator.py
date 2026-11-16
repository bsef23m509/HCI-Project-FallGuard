"""
FallGuard — Device Simulator

Replays actual SisFall test-set windows through the trained model.
Each window simulates a 512-timestep wearable sensor recording.

Design notes:
- Uses @st.fragment(run_every=1) for auto-advance mode so the main page
  does not fully rerun on every step — only the timeline section does.
- State managed via st.session_state: sim_running, sim_index, sim_history.
- Buttons outside the fragment control state; fragment reads it.
- NO while loops or time.sleep + st.rerun patterns.
"""

import streamlit as st
import pandas as pd
from app_pages._api import api_get, api_post, backend_alive

API_BASE = "http://localhost:8000"


# ── Session state initialisation ─────────────────────────────────── #
def _init_state() -> None:
    defaults = {
        "sim_running":      False,
        "sim_index":        0,
        "sim_history":      [],   # list of result dicts
        "sim_max_index":    None, # loaded from /model/info on first use
        "sim_last_result":  None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def _n_test_windows() -> int:
    """Return the number of test-set windows (cached after first call)."""
    if st.session_state.sim_max_index is None:
        info = api_get("/model/info")
        if isinstance(info, dict) and "n_test_windows" in info:
            st.session_state.sim_max_index = info["n_test_windows"] - 1
        else:
            st.session_state.sim_max_index = 56651   # SisFall default
    return st.session_state.sim_max_index


def _run_window(index: int) -> dict | None:
    result = api_post("/simulate", {"window_index": index})
    if "error" in result:
        return None, result["error"]
    return result, None


# ── Auto-advance fragment ─────────────────────────────────────────── #
@st.fragment(run_every=1)
def auto_advance_runner() -> None:
    """
    When sim_running is True, advances to the next window every second.
    Runs as an isolated fragment — only this section reruns on the timer.
    """
    if not st.session_state.sim_running:
        return

    max_idx = _n_test_windows()
    idx = st.session_state.sim_index

    if idx > max_idx:
        st.session_state.sim_running = False
        st.info("Simulation reached the end of the test set.")
        return

    result, err = _run_window(idx)
    if err:
        # Stop on 409 (active countdown) or other errors
        st.session_state.sim_running = False
        if "active countdown" in str(err).lower():
            st.warning(
                "Simulation paused — a fall alert is active. "
                "Resolve the alert on the monitoring page, then resume.",
                icon=":material/pause:",
            )
        else:
            st.error(f"Simulation stopped: {err}")
        return

    # Record in history
    entry = {
        "index":          idx,
        "ground_truth":   result.get("ground_truth", "?"),
        "predicted":      result.get("prediction", {}).get("predicted_label", "?"),
        "fall_prob":      result.get("prediction", {}).get("class_probabilities", {}).get("fall", 0.0),
        "incident":       result.get("incident_created") is not None,
    }
    st.session_state.sim_history.append(entry)
    st.session_state.sim_last_result = result
    st.session_state.sim_index = idx + 1


# ── History chart ─────────────────────────────────────────────────── #
def _render_history() -> None:
    history = st.session_state.sim_history
    if not history:
        return

    df = pd.DataFrame(history)
    df["label"] = df["predicted"].str.replace("_", " ").str.title()
    df["color"] = df["predicted"].map({"fall": "#b30000", "non_fall": "#1a7a3f"})

    st.subheader(":material/timeline: Prediction timeline")
    st.caption(f"{len(df)} windows processed. Red = fall predicted, Green = non-fall.")

    # Simple fall probability bar chart using st.bar_chart
    chart_df = df[["index", "fall_prob"]].set_index("index")
    st.bar_chart(
        chart_df,
        y="fall_prob",
        color="#1565C0",
        height=200,
    )

    # Summary row
    n_fall_pred   = int((df["predicted"] == "fall").sum())
    n_total       = len(df)
    n_incidents   = int(df["incident"].sum())
    n_gt_fall     = int((df["ground_truth"] == "fall").sum())

    with st.container(horizontal=True):
        st.metric("Windows processed", n_total,       border=True)
        st.metric("Falls predicted",   n_fall_pred,   border=True)
        st.metric("Incidents created", n_incidents,   border=True)
        st.metric("Ground truth falls", n_gt_fall,    border=True)

    # Last 10 rows
    with st.expander("Last 10 windows", expanded=False):
        last10 = df.tail(10)[["index","ground_truth","predicted","fall_prob","incident"]].copy()
        last10.columns = ["Window", "Ground truth", "Predicted", "Fall prob.", "Incident?"]
        last10["Ground truth"] = last10["Ground truth"].str.replace("_"," ").str.title()
        last10["Predicted"]    = last10["Predicted"].str.replace("_"," ").str.title()
        last10["Fall prob."]   = last10["Fall prob."].round(3)
        last10["Incident?"]    = last10["Incident?"].map({True: "Yes", False: "No"})
        st.dataframe(last10, hide_index=True, use_container_width=True)


# ── Page layout ───────────────────────────────────────────────────── #
_init_state()

st.markdown("## :material/sensors: Device Simulator")
st.caption(
    "Replays SisFall Enhanced test-set windows through the trained Logistic Regression model. "
    "Each step simulates one 512-timestep sensor recording. Fall predictions create "
    "live incidents visible on the monitoring pages."
)

alive = backend_alive()
if not alive:
    st.error("Cannot reach the monitoring service. Start the FallGuard backend.")
    st.stop()

# ── Current status strip ──────────────────────────────────────────── #
status_data = api_get("/status")
if isinstance(status_data, dict) and "monitoring_status" in status_data:
    mon_status = status_data["monitoring_status"]
    if mon_status == "COUNTDOWN":
        st.warning(
            "An active fall alert countdown is running. Resolve it on **My Monitoring** "
            "before sending another window.",
            icon=":material/warning:",
        )
    elif mon_status == "ALERTED":
        st.error(
            "An unacknowledged alert is active. Have the caregiver acknowledge it first.",
            icon=":material/emergency:",
        )

# ── Controls ──────────────────────────────────────────────────────── #
max_idx = _n_test_windows()

with st.container(border=True):
    st.markdown("**Simulation controls**")
    col_idx, col_step, col_auto = st.columns([2, 1, 1])

    with col_idx:
        new_idx = st.number_input(
            "Start at window index",
            min_value=0,
            max_value=max_idx,
            value=st.session_state.sim_index,
            step=1,
            key="sim_index_input",
            help=f"Index into the SisFall test set (0–{max_idx}). "
                 "Falls and non-falls are interleaved; the ground truth label is shown after each step.",
        )
        if new_idx != st.session_state.sim_index:
            st.session_state.sim_index = new_idx

    with col_step:
        step_disabled = st.session_state.sim_running or status_data.get("monitoring_status") in ("COUNTDOWN", "ALERTED")
        if st.button(
            ":material/step_over: Step",
            width="stretch",
            disabled=step_disabled,
            help="Send a single window to the model.",
            key="btn_step",
        ):
            result, err = _run_window(st.session_state.sim_index)
            if err:
                st.error(err)
            else:
                entry = {
                    "index":        st.session_state.sim_index,
                    "ground_truth": result.get("ground_truth", "?"),
                    "predicted":    result.get("prediction", {}).get("predicted_label", "?"),
                    "fall_prob":    result.get("prediction", {}).get("class_probabilities", {}).get("fall", 0.0),
                    "incident":     result.get("incident_created") is not None,
                }
                st.session_state.sim_history.append(entry)
                st.session_state.sim_last_result = result
                st.session_state.sim_index += 1

                pred   = result.get("prediction", {})
                pred_label = pred.get("predicted_label", "?").replace("_", " ").title()
                gt         = result.get("ground_truth", "?").replace("_", " ").title()
                fall_p     = pred.get("class_probabilities", {}).get("fall", 0.0)
                incident   = result.get("incident_created")

                if incident:
                    st.warning(
                        f"**Fall predicted** at window {entry['index']} — incident #{incident.get('id')} created. "
                        f"Ground truth: {gt}. Fall probability: {fall_p:.3f}.",
                        icon=":material/warning:",
                    )
                else:
                    st.success(
                        f"Window {entry['index']}: predicted **{pred_label}** "
                        f"(fall prob {fall_p:.3f}). Ground truth: {gt}.",
                        icon=":material/check:",
                    )

    with col_auto:
        if not st.session_state.sim_running:
            if st.button(
                ":material/play_arrow: Auto-run",
                width="stretch",
                help="Advance one window per second automatically. Pauses on fall alert.",
                key="btn_auto_start",
            ):
                st.session_state.sim_running = True
        else:
            if st.button(
                ":material/stop: Stop",
                width="stretch",
                type="primary",
                help="Stop auto-advance.",
                key="btn_auto_stop",
            ):
                st.session_state.sim_running = False

    if st.button(
        ":material/delete: Clear history",
        help="Clear the prediction timeline. Does not delete incidents from the database.",
        key="btn_clear",
    ):
        st.session_state.sim_history = []
        st.session_state.sim_last_result = None

# ── Auto-advance fragment (runs every second when active) ─────────── #
if st.session_state.sim_running:
    st.info(
        f"Auto-running… Current window: **{st.session_state.sim_index}** / {max_idx}",
        icon=":material/autorenew:",
    )
auto_advance_runner()

# ── History / chart ───────────────────────────────────────────────── #
st.divider()
_render_history()

# ── Dataset info ──────────────────────────────────────────────────── #
st.divider()
with st.expander(":material/dataset: Dataset information", expanded=False):
    st.markdown(
        """
        **SisFall Enhanced** · Binary classification subset
        - Windows: 512 timesteps × 1-D signal (pre-segmented)
        - Labels: `0 = non_fall`, `1 = fall`
        - Test split: `x_test_3` / `y_test_3` (≈56,652 windows)
        - Approximate class ratio: 2 : 1 (non-fall : fall)

        Windows are **pre-normalised and pre-segmented** by the dataset authors.
        Each window corresponds to a real recorded motion sequence from wristband sensors.
        Ground truth labels are displayed after each prediction for model evaluation.
        """
    )
