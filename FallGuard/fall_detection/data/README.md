# SisFall Enhanced — Data Directory

This directory is a pointer. The actual dataset lives at:

```
E:\University\HCI\project\SisFall-Enhanced\Three Classes\
```

Do not copy the binary files here — they total ~720 MB.

## Files

| File | Size | Description |
|---|---|---|
| `x_train_3` | ~478 MB | Training windows (float32, 233,613 × 512) |
| `x_val_3` | ~124 MB | Validation windows (float32, 60,699 × 512) |
| `x_test_3` | ~116 MB | Test windows (float32, 56,652 × 512) |
| `y_train_3` | ~228 KB | Training labels (uint8) |
| `y_val_3` | ~59 KB | Validation labels (uint8) |
| `y_test_3` | ~55 KB | Test labels (uint8) |
| `weights_3.txt` | 75 B | Class weights (3 values; only 2 classes exist) |

## Labels

| Value | Class |
|---|---|
| 0 | non_fall |
| 1 | fall |

## Notes

- Pre-segmented by provider; each window = 512 timesteps, single 1-D signal.
- No participant IDs or recording metadata in the binary files.
- Original SisFall has 9 sensor channels; only 1 is preserved here.
- See `docs/dataset_inspection.md` for full inspection report.
