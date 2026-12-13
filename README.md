# alasocr

OCR models for [AzurLaneAutoScript](https://github.com/LmeSzinc/AzurLaneAutoScript),
packaged as a standalone Python distribution so that the model weights do not
have to live in the main repository.

## Contents

This release ships the **legacy MXNet** cnocr models (version `0.4.13`), one
folder per game server:

```
alasocr/models/
├── azur_lane/       # EN
├── azur_lane_jp/    # JP
├── cnocr/           # generic Chinese
├── jp/              # JP
└── tw/              # TW
```

Each folder contains:

| File | Description |
|---|---|
| `cnocr-v1.2.0-densenet-lite-gru-*.params` | MXNet weights |
| `cnocr-v1.2.0-densenet-lite-gru-symbol.json` | MXNet network graph |
| `label_cn.txt` | Character set, one label per line |

## Usage

```python
import os

import alasocr

print(alasocr.__version__)        # '0.4.13'
print(alasocr.__version_tuple__)  # (0, 4, 13)

# Absolute path of the bundled models folder, derived from __file__
model_dir = os.path.join(alasocr.PATH_MODELS, 'azur_lane')
```

`PATH_MODELS` is resolved from `__file__`, so it does not depend on the current
working directory.

## Note

These are the MXNet models. ONNX versions of the same networks are not part of
this package.
