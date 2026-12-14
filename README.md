# alasocr

[![PyPI](https://img.shields.io/pypi/v/alasocr.svg)](https://pypi.org/project/alasocr/)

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

Each folder contains a single `model.onnx`, a complete ONNX graph (opset 13)
with the input `data` of shape `[batch, 1, 32, width]`. The graph outputs the
best class of every time step as `scores` `[steps, 1]` and `indices`
`[steps, 1]` (`TopK(1)` over the softmax), and embeds the character set in its
ONNX metadata as `alphabet`; the consumer prepends the CTC blank at index 0.

## Usage

```python
import os

import alasocr

print(alasocr.__version__)        # '2.0.1'
print(alasocr.__version_tuple__)  # (2, 0, 1)

# Absolute path of the bundled models folder, derived from __file__
onnx_file = os.path.join(alasocr.PATH_MODELS, 'azur_lane', 'model.onnx')
```

`PATH_MODELS` is resolved from `__file__`, so it does not depend on the current
working directory.

## History

The models are taken from AzurLaneAutoScript, one package version per model
format that project shipped.

### 0.4.13 — MXNet

Source: [AzurLaneAutoScript v2026.10.09](https://github.com/LmeSzinc/AzurLaneAutoScript/releases/tag/v2026.10.09)

The legacy MXNet cnocr checkpoints, the format AzurLaneAutoScript used before
the OCR backend moved to ONNX. Each server folder holds three files:

```
cnocr-v1.2.0-densenet-lite-gru-*.params      MXNet weights
cnocr-v1.2.0-densenet-lite-gru-symbol.json   MXNet network graph
label_cn.txt                                 character set
```

These are kept for the AzurLaneAutoScript builds that still run the MXNet
`AlOcr` backend.

### 2.0.0 — ONNX

Source: [AzurLaneAutoScript PR #5893](https://github.com/LmeSzinc/AzurLaneAutoScript/pull/5893)
(*Add: ONNX support for OCR backend*)

The ONNX graphs the same networks were converted to. A server folder now holds
two files, `model.onnx` and `label_cn.txt`: the graph carries the weights
inline, and the separate MXNet symbol file is gone.

The conversion does not touch the character set, so `label_cn.txt` is the same
file the MXNet package shipped.

### 2.0.1 — ONNX, self-contained

Source: [AzurLaneAutoScript PR #6248](https://github.com/LmeSzinc/AzurLaneAutoScript/pull/6248)

The models were rebuilt as one self-contained `<name>/model.onnx` file per game
server. Compared with 2.0.0:

- The character set is embedded in the model metadata (`alphabet`); the
  separate `label_cn.txt` is gone.
- The graph returns `TopK(1)` `scores`/`indices` instead of the full softmax.
- GRU and classifier weights are stored in FP16 and cast to FP32 inside the
  graph; convolution and batch-normalisation weights stay FP32.

## Note

The MXNet checkpoints the ONNX graphs were converted from are not part of this
package.
