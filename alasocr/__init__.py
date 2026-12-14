"""
Alas OCR models distributed as a standalone Python package.

The models live under ``alasocr/models/``, one self-contained ONNX file per
language.
"""
import os

__version__ = '2.0.1'
__version_tuple__ = (2, 0, 1)

# Absolute path of the models folder shipped with this package
PATH_MODELS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models')
