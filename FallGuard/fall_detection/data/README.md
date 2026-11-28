# FallGuard Demo Data

Place the SisFall Enhanced archive at the repository root in `SisFall-Enhanced/Three Classes/` and keep the original filenames. Replay reads `x_test_3` and `y_test_3`. Rebuilding the demo artifact also requires the train and validation files plus `weights_3.txt`.

The source files pair one three-byte one-hot label row with 1,536 float32 input values. The demo adapter reads one label byte per 512-value segment. See the [dataset inspection](../../docs/dataset_inspection.md) for verified counts and the [training notes](../README.md) for the effect on classifier targets.
