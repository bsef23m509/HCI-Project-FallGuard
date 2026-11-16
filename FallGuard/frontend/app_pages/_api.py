"""
Shared API helpers for all FallGuard pages.
Loaded as a module; never run as a Streamlit page.
"""

import requests
import streamlit as st

API_BASE = "http://localhost:8000"
TIMEOUT  = 5


@st.cache_resource
def _session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"Accept": "application/json"})
    return s


def api_get(path: str, timeout: int = TIMEOUT) -> dict | list:
    try:
        r = _session().get(f"{API_BASE}{path}", timeout=timeout)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to backend. Start uvicorn on port 8000."}
    except Exception as exc:
        return {"error": str(exc)}


def api_post(path: str, payload: dict | None = None, timeout: int = TIMEOUT) -> dict:
    try:
        r = _session().post(f"{API_BASE}{path}", json=payload or {}, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to backend. Start uvicorn on port 8000."}
    except requests.exceptions.HTTPError as exc:
        try:
            detail = exc.response.json().get("detail", str(exc))
        except Exception:
            detail = str(exc)
        return {"error": detail}
    except Exception as exc:
        return {"error": str(exc)}


def backend_alive() -> bool:
    h = api_get("/health", timeout=2)
    return isinstance(h, dict) and h.get("status") == "ok"


STATUS_COLOR = {
    "NORMAL":    "#1a7a3f",   # green
    "COUNTDOWN": "#b35a00",   # amber
    "ALERTED":   "#b30000",   # red
}

STATUS_ICON = {
    "NORMAL":    "✓",
    "COUNTDOWN": "⚠",
    "ALERTED":   "🚨",
}

INCIDENT_STATUS_ICON = {
    "DETECTED":     "🔵",
    "COUNTDOWN":    "🟡",
    "CANCELLED":    "⚪",
    "CONFIRMED":    "🟠",
    "ALERTED":      "🔴",
    "ACKNOWLEDGED": "🟢",
    "NO_RESPONSE":  "⛔",
}
