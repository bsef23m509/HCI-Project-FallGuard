# FallGuard — Dataset Inspection

The local SisFall Enhanced archive supplies the browser demonstration. It contains pre-split input files and three-column one-hot labels. A file-level check found exactly one set bit in each label row and 1,536 float32 input values per row.

| Split | Label rows | Column 0 | Column 1 | Column 2 |
|---|---:|---:|---:|---:|
| Train | 77,871 | 74,937 | 696 | 2,238 |
| Validation | 20,233 | 19,463 | 221 | 549 |
| Test | 18,884 | 18,180 | 157 | 547 |

Class names, channel ordering and the original split protocol require further source verification. The legacy demo path reads individual label bytes and consumes 512-value input segments. Those values are suitable as repeatable inputs for the interaction demo. Model performance estimates derived from that interpretation are invalid.

- [SisFall Enhanced archive](https://www.kaggle.com/datasets/nvnikhil0001/sisfall-enhanced)
- [Original SisFall dataset paper](https://doi.org/10.3390/s17010198)
