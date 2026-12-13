# alasocr

OCR models for [AzurLaneAutoScript](https://github.com/LmeSzinc/AzurLaneAutoScript),
packaged as a standalone Python distribution so that the model weights do not
have to live in the main repository.

## Contents

This release ships the **ONNX** cnocr models, one folder per game server:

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
| `model.onnx` | ONNX weights and graph, opset 13 |
| `label_cn.txt` | Character set, one label per line |

These are the two files `OnnxOcr` looks for in its model directory.

## Usage

```python
import os

import alasocr

print(alasocr.__version__)        # '0.4.13'
print(alasocr.__version_tuple__)  # (0, 4, 13)

# Absolute path of the bundled models folder, derived from __file__
model_dir = os.path.join(alasocr.PATH_MODELS, 'azur_lane')
onnx_file = os.path.join(model_dir, 'model.onnx')
```

`PATH_MODELS` is resolved from `__file__`, so it does not depend on the current
working directory.

## Note

The MXNet checkpoints the ONNX graphs were converted from are not part of this
package.
