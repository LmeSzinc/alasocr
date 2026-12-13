"""
Alas OCR models distributed as a standalone Python package.

The models live under ``alasocr/models/`` and keep the same per-language
layout that the AzurLaneAutoScript OCR code expects.
"""
import os

__version__ = '0.4.13'
__version_tuple__ = (0, 4, 13)

# Absolute path of the models folder shipped with this package
PATH_MODELS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models')
