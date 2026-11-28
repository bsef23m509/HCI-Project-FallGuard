# FallGuard training and replay

The Logistic Regression pipeline supplies events for FallGuard’s interaction demo. The checked-in [Kaggle reference notebook](../../sisfall_reference_kaggle.ipynb) and the original FallGuard loader used the same flatten-and-reshape assumption for the SisFall Enhanced “Three Classes” archive. The archive inspection shows why that assumption gives a runnable pipeline with misinterpreted targets.

## What went wrong

Each source label row contains three `uint8` entries with exactly one `1`. The corresponding feature record contains 1,536 `float32` values. The [legacy loader](src/data_loader.py) flattens the labels and reshapes the features into 512-value segments, pairing one segment with each label byte. The lengths match because 1,536 equals three times 512. That shape check therefore succeeds even though it pairs each segment with an indicator for a particular label column and treats the indicator as a binary event label.

For example, a source label of `[0, 1, 0]` becomes three training targets: `0`, `1`, and `0`. Under the legacy mapping, the three segments associated with that one source record acquire the names `non_fall`, `fall`, and `non_fall`. A row with its `1` in either other column also produces a `fall` target. Every source row therefore contributes two zero targets and one positive target regardless of its source class. The legacy train split’s 233,613 targets come from 77,871 source rows.

The loader’s 2:1 target ratio is a consequence of one-hot encoding. Class balancing and the separate archive test split cannot repair the mismatch. Scores computed against the same byte-level targets measure agreement with those targets and provide no evidence of fall-detection performance. The inspection verified the label counts and the values per record. Column meanings, channel order, temporal packing and participant separation still need source verification. The 1,536-value count alone is insufficient to identify the axes or their layout.

## Reproduce the inspection or the demo

From the repository root, with the archive in place and the project environment active, run the inspection script to reproduce the [partition counts](../docs/dataset_inspection.md).

```sh
python FallGuard/scripts/inspect_dataset.py
```

For the browser demo, use the [local setup instructions](../../README.md#run-locally) or the [FallGuard training notebook](notebooks/logistic_regression_training.ipynb). The existing trainer uses the legacy train and validation inputs to fit a StandardScaler and Logistic Regression pipeline. The browser simulator takes its replay inputs from the legacy interpretation of `x_test_3` and `y_test_3`. This path is retained so the HCI walkthrough can be reproduced.

## What valid training would require

1. Confirm the meaning of the three label columns, input channel order, sampling information and split provenance from the archive source or its author.
2. Parse complete label rows and pair each with its full feature record. Keep all three classes or explicitly map verified classes to fall and non-fall before fitting.
3. Verify input and label alignment with known examples. Check participant separation before interpreting held-out results.
4. Fit preprocessing and the classifier on training data, choose settings on validation data, then evaluate once on the untouched test split using the verified labels.
