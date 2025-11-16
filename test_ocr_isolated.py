#!/usr/bin/env python
"""Isolated test for OCR module."""

from ocr_full_image import ocr_engine
from PIL import Image
import numpy as np

try:
    img = Image.open('sample_images/greek_sample.png').convert('RGB')
    arr = np.array(img)
    result = ocr_engine.extract(arr)
    print(f"✅ OCR works!")
    print(f"Text: {result.get('text', 'NO TEXT')}")
    print(f"Language: {result.get('language', 'UNKNOWN')}")
    print(f"Confidence: {result.get('confidence', 0)}")
    print(f"Engine: {result.get('engine', 'UNKNOWN')}")
except Exception as e:
    print(f"❌ OCR error: {e}")
    import traceback
    traceback.print_exc()
