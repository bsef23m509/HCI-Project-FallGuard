"""
FallGuard - FastAPI Application Entry Point
Run: uvicorn backend.main:app --reload --port 8000
"""

import sys
from pathlib import Path

# Make fall_detection/src importable
sys.path.insert(0, str(Path(__file__).parent.parent / "fall_detection" / "src"))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database.db import init_db
from backend.api.routes import router

app = FastAPI(
    title="FallGuard API",
    description=(
        "Wearable-based fall detection backend. "
        "Simulation prototype — not a certified medical device."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.on_event("startup")
def startup():
    init_db()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
