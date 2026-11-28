# FallGuard — Dataset Inspection

The local SisFall Enhanced archive supplies the browser demonstration. It contains pre-split input files and three-column one-hot labels. A file-level check found exactly one set bit in each label row and 1,536 float32 input values per row.

| Split | Label rows | Column 0 | Column 1 | Column 2 |
|---|---:|---:|---:|---:|
| Train | 77,871 | 74,937 | 696 | 2,238 |
| Validation | 20,233 | 19,463 | 221 | 549 |
| Test | 18,884 | 18,180 | 157 | 547 |

Class names, channel ordering and the original split protocol require further source verification. The [training notes](../fall_detection/README.md) explain how the legacy 512-value reshape yields a runnable demo with invalid classification targets. The [inspection script](../scripts/inspect_dataset.py) and [machine-readable results](dataset_inspection_report.json) record the source checks independently of that reshape.

- [SisFall Enhanced archive](https://www.kaggle.com/datasets/nvnikhil0001/sisfall-enhanced)
- [Original SisFall dataset paper](https://doi.org/10.3390/s17010198)
