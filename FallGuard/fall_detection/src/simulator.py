"""
FallGuard - Sensor Simulator
Replays pre-segmented windows from SisFall Enhanced test set to simulate
wearable sensor streaming. Operates on held-out test data only.

Disclosure: this is window-by-window replay of pre-segmented data,
not continuous raw sensor streaming.
"""

import sys
import time
import numpy as np
from pathlib import Path
from typing import Optional, Callable

sys.path.insert(0, str(Path(__file__).parent))

from inference import FallDetector
from data_loader import load_dataset, CLASS_MAP

DATA_DIR  = Path(__file__).parents[3] / "SisFall-Enhanced" / "Three Classes"
MODEL_DIR = Path(__file__).parent.parent / "models"


class SensorSimulator:
    """
    Replays windows from the SisFall test split through the fall detector.
    Supports start, pause, and reset.
    """

    def __init__(self,
                 data_dir: Path = DATA_DIR,
                 model_dir: Path = MODEL_DIR,
                 delay_seconds: float = 0.1):
        self.delay = delay_seconds
        self._paused  = False
        self._stopped = True

        data = load_dataset(data_dir)
        # Use only test set — never test-to-train contamination
        self.X = data["X_test"]
        self.y = data["y_test"]
        self.class_map = data["class_map"]
        self.n_windows = len(self.y)

        self.detector = FallDetector(model_dir)
        self.incidents: list = []
        self.current_index: int = 0

    # ------------------------------------------------------------------

    def reset(self) -> None:
        self._paused  = False
        self._stopped = True
        self.current_index = 0
        self.incidents = []

    def pause(self) -> None:
        self._paused = True

    def resume(self) -> None:
        self._paused = False

    # ------------------------------------------------------------------

    def run(self,
            start: int = 0,
            end: Optional[int] = None,
            on_window: Optional[Callable] = None) -> list:
        """
        Replay windows from [start, end).

        Args:
            start: first window index (default 0)
            end: exclusive end index (default: all test windows)
            on_window: optional callback(result_dict) called per window

        Returns:
            List of result dicts for each window processed.
        """
        self._stopped = False
        self._paused  = False
        end = end if end is not None else self.n_windows
        end = min(end, self.n_windows)

        results = []
        for idx in range(start, end):
            if self._stopped:
                break
            while self._paused:
                time.sleep(0.05)
            if self._stopped:
                break

            self.current_index = idx
            window = self.X[idx]
            gt_label = int(self.y[idx])

            try:
                pred = self.detector.predict_window(window)
            except Exception as exc:
                pred = {
                    "predicted_class": "error",
                    "predicted_label": -1,
                    "confidence": 0.0,
                    "class_probabilities": {},
                    "above_threshold": False,
                    "note": str(exc),
                }

            result = {
                "window_index": idx,
                "ground_truth_label": gt_label,
                "ground_truth_class": self.class_map.get(gt_label, str(gt_label)),
                "predicted_class":    pred["predicted_class"],
                "predicted_label":    pred["predicted_label"],
                "confidence":         pred["confidence"],
                "class_probabilities": pred["class_probabilities"],
                "above_threshold":    pred["above_threshold"],
                "timestamp_relative": round(idx * 0.1, 2),  # simulated seconds
            }

            if result["above_threshold"]:
                self.incidents.append(result)

            results.append(result)

            if on_window:
                on_window(result)

            if self.delay > 0:
                time.sleep(self.delay)

        self._stopped = True
        return results

    def stop(self) -> None:
        self._stopped = True

    # ------------------------------------------------------------------

    def pick_demo_sequence(self, n_non_fall: int = 5,
                           n_fall: int = 3) -> np.ndarray:
        """
        Return a small demo sequence: n_non_fall windows followed by n_fall.
        Indices are drawn from the actual test set.
        """
        nf_idx = np.where(self.y == 0)[0][:n_non_fall]
        f_idx  = np.where(self.y == 1)[0][:n_fall]
        combined = np.concatenate([nf_idx, f_idx])
        return combined

    def print_summary(self, results: list) -> None:
        total   = len(results)
        correct = sum(r["ground_truth_label"] == r["predicted_label"] for r in results)
        falls   = sum(r["above_threshold"] for r in results)
        gt_falls = sum(r["ground_truth_label"] == 1 for r in results)

        print(f"\n--- Simulation Summary ---")
        print(f"  Windows processed : {total}")
        print(f"  Correct predictions: {correct} ({correct/total*100:.1f}%)")
        print(f"  GT fall windows   : {gt_falls}")
        print(f"  Detected falls    : {falls}")
        if gt_falls:
            tp = sum(r["ground_truth_label"] == 1 and r["above_threshold"] for r in results)
            print(f"  Fall recall       : {tp/gt_falls:.2f}")
        print(f"  Incidents stored  : {len(self.incidents)}")


if __name__ == "__main__":
    # Quick CLI demo — print first 20 windows from test set
    sim = SensorSimulator(delay_seconds=0)
    demo_indices = sim.pick_demo_sequence(n_non_fall=10, n_fall=5)

    print("FallGuard Sensor Simulator — Demo Run")
    print(f"{'Win':>5}  {'GT':>8}  {'Pred':>8}  {'Conf':>6}  {'Fall?':>5}")
    print("-" * 45)

    results = []
    for idx in demo_indices:
        window = sim.X[idx]
        gt     = int(sim.y[idx])
        pred   = sim.detector.predict_window(window)
        result = {
            "window_index":        int(idx),
            "ground_truth_label":  gt,
            "ground_truth_class":  sim.class_map[gt],
            "predicted_class":     pred["predicted_class"],
            "predicted_label":     pred["predicted_label"],
            "confidence":          pred["confidence"],
            "class_probabilities": pred["class_probabilities"],
            "above_threshold":     pred["above_threshold"],
        }
        results.append(result)
        marker = "<<< FALL" if pred["above_threshold"] else ""
        print(f"  {idx:5d}  {sim.class_map[gt]:>8}  "
              f"{pred['predicted_class']:>8}  "
              f"{pred['confidence']:.3f}  {marker}")

    sim.incidents = [r for r in results if r["above_threshold"]]
    sim.print_summary(results)
