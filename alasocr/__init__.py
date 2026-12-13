"""
Alas OCR models distributed as a standalone Python package.

The models live under ``alasocr/models/`` and keep the same per-language
layout that the AzurLaneAutoScript OCR code expects.
"""
import os

__version__ = '2.0.0'
__version_tuple__ = (2, 0, 0)

# Absolute path of the models folder shipped with this package
PATH_MODELS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models')
