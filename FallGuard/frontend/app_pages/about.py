"""
FallGuard — About & Model

Project metadata, honest model performance figures, and academic disclaimers.
"""

import streamlit as st
from app_pages._api import api_get, backend_alive

st.markdown("## :material/info: About FallGuard")
st.caption("Undergraduate HCI Research Prototype · University · 2024–2025")

# ── Project overview ─────────────────────────────────────────────── #
with st.container(border=True):
    st.markdown(
        """
        **FallGuard** is a simulation-based prototype for a wearable fall-detection
        system designed to assist elderly adults living independently. It was developed
        as an undergraduate HCI project exploring the full design lifecycle:

        - User research & personas (Margaret, 74 · David, 48)
        - Hierarchical Task Analysis (As-Is and To-Be)
        - State-Transition Networks (alert flow)
        - Requirements elicitation (MoSCoW · 19 functional, 10 non-functional)
        - Wireframes & interaction design
        - Working prototype: ML backend + REST API + multi-page Streamlit dashboard
        - Evaluation plan (test cases, heuristic evaluation)
        """
    )

col1, col2 = st.columns(2)
with col1:
    st.markdown("#### Technology stack")
    st.markdown(
        """
        | Layer | Technology |
        |---|---|
        | ML model | Logistic Regression (scikit-learn) |
        | Feature extraction | 16 statistical features |
        | Dataset | SisFall Enhanced (binary) |
        | Backend | FastAPI + SQLAlchemy + SQLite |
        | Frontend | Streamlit 1.67 (multi-page) |
        | Environment | Python 3.11 · `.venv` |
        """
    )
with col2:
    st.markdown("#### HCI principles applied")
    st.markdown(
        """
        - Nielsen's 10 Usability Heuristics
        - WCAG 2.2 AA contrast (≥ 4.5:1)
        - Colour + icon + text (not colour alone — WCAG 1.4.1)
        - Large touch targets ≥ 48 px (mobile accessibility)
        - Font ≥ 16 px; alert headings ≥ 32 px
        - Live status feedback (auto-refresh, server-computed)
        - Bilingual alert language: simple English, no jargon
        """
    )

# ── Model performance ─────────────────────────────────────────────── #
st.divider()
st.subheader(":material/analytics: Model performance (honest reporting)")

alive = backend_alive()
if alive:
    info = api_get("/model/info")
    if isinstance(info, dict) and "error" not in info:
        metrics = info.get("metrics", {})
        with st.container(horizontal=True):
            st.metric("Test accuracy",  f"{metrics.get('accuracy', 0):.1%}",   border=True)
            st.metric("ROC-AUC",        f"{metrics.get('roc_auc', 0):.3f}",    border=True)
            st.metric("Fall recall",    f"{metrics.get('fall_recall', 0):.1%}", border=True,
                      help="Of all true falls in the test set, what fraction were detected.")
            st.metric("Fall precision", f"{metrics.get('fall_precision', 0):.1%}", border=True,
                      help="Of all predicted falls, what fraction were true falls.")
            st.metric("Model size",     info.get("model_size_bytes", "?"),     border=True)

st.warning(
    """
    **Academic transparency notice:**
    The trained Logistic Regression model achieves approximately **55% test accuracy**
    and **0.53 ROC-AUC** — near-chance performance on this dataset.

    **Root cause:** The 16 statistical features (mean, std, RMS, skewness, kurtosis, etc.)
    extracted from pre-normalised 512-timestep windows do not provide sufficient
    discriminative signal to separate fall from non-fall motion on this dataset.
    A convolutional or recurrent neural network operating on raw time-series would
    likely perform significantly better, but was excluded by the project specification
    (Logistic Regression required for transparency and interpretability).

    **Implication for this prototype:** approximately 58% of real falls in the test
    set are **not detected** (false negatives), and many non-falls are predicted as
    falls. The prototype demonstrates the system architecture and HCI design,
    not production-ready fall detection.
    """,
    icon=":material/warning:",
)

# ── Feature details ────────────────────────────────────────────────── #
with st.expander(":material/functions: Feature extraction (16 features)", expanded=False):
    st.markdown(
        """
        Each 512-timestep window is converted to a 16-dimensional feature vector before
        classification. Features are computed on the entire window (no sub-windowing):

        | # | Feature | Description |
        |---|---|---|
        | 1 | Mean | Average signal amplitude |
        | 2 | Std | Standard deviation |
        | 3 | Min | Minimum value |
        | 4 | Max | Maximum value |
        | 5 | Median | Median value |
        | 6 | Variance | Variance |
        | 7 | Range | Max − min |
        | 8 | RMS | Root-mean-square energy |
        | 9 | Energy | Sum of squared values |
        | 10 | SMA | Signal Magnitude Area |
        | 11 | Skewness | Distribution skew |
        | 12 | Kurtosis | Distribution tail weight |
        | 13 | ZCR | Zero-crossing rate |
        | 14 | MAD | Mean absolute deviation |
        | 15 | IQR | Interquartile range |
        | 16 | Peak count | Normalised local-maxima count |

        A `StandardScaler` is fitted on the train+val split and applied before
        logistic regression (`solver='lbfgs'`, `C=1.0`, `class_weight='balanced'`).
        """
    )

# ── Dataset ───────────────────────────────────────────────────────── #
with st.expander(":material/dataset: Dataset: SisFall Enhanced", expanded=False):
    st.markdown(
        """
        **SisFall Enhanced** is a publicly available dataset of human fall and
        activity of daily living (ADL) recordings collected from wristband
        inertial measurement units.

        This project uses the **binary subset** (fall / non-fall) with the
        pre-segmented 512-timestep window format provided in the "Three Classes"
        directory (the "pre_fall" class is absent from this subset — only
        `0 = non_fall` and `1 = fall` labels are present in the binary files).

        | Split | File | Purpose |
        |---|---|---|
        | Train + Val | x/y_train_3, x/y_val_3 | Model training |
        | Test | x/y_test_3 | Held-out evaluation & simulation |

        Class ratio in test set: approximately **2 : 1** (non-fall : fall).
        `class_weight='balanced'` was used to compensate for this imbalance.
        """
    )

# ── Academic disclaimers ───────────────────────────────────────────── #
st.divider()
st.caption(
    "FallGuard is a simulation-based research prototype for academic purposes only. "
    "It is not a certified medical device and must not be used for real fall detection. "
    "No real hardware is involved. All sensor data is replayed from a research dataset. "
    "Emergency alerts are simulated and do not contact any real service or person."
)
