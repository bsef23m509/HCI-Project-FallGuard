"""Inspect the source archive independently of the legacy replay adapter."""

from pathlib import Path
import json

import numpy as np


def inspect_partitions(data_dir: Path) -> dict:
    partitions = {}
    for file_split, name in (("train", "train"), ("val", "validation"), ("test", "test")):
        labels = np.fromfile(data_dir / f"y_{file_split}_3", dtype=np.uint8)
        if not labels.size or labels.size % 3:
            raise ValueError(f"{name} labels must contain complete three-byte rows.")
        rows = labels.reshape(-1, 3)
        if (rows > 1).any() or (rows.sum(axis=1) != 1).any():
            raise ValueError(f"{name} labels must be one-hot.")
        feature_file = data_dir / f"x_{file_split}_3"
        observed_bytes = feature_file.stat().st_size
        bytes_per_row = 1536 * np.dtype(np.float32).itemsize
        if observed_bytes != len(rows) * bytes_per_row:
            raise ValueError(f"{name} features must have 1,536 float32 values per label row.")
        partitions[name] = {"rows": len(rows), "counts": rows.sum(axis=0).tolist()}

    return {
        "dataset": "SisFall Enhanced",
        "file_format": {
            "features": "float32",
            "labels": "three-column uint8 one-hot",
            "feature_values_per_label_row": 1536,
        },
        "partitions": partitions,
        "class_names": None,
        "input_layout": None,
        "runtime_use": "legacy 512-value demo input segments",
        "validation_status": "unvalidated_demo",
    }


if __name__ == "__main__":
    workspace = Path(__file__).resolve().parents[2]
    report = inspect_partitions(workspace / "SisFall-Enhanced" / "Three Classes")
    print(json.dumps(report, indent=2))
