#!/usr/bin/env python
"""Test OCR on original vs restored images."""

from PIL import Image
import numpy as np
from restoration_simple import restoration
from ocr_full_image import ocr_engine

# Load original image
img = Image.open('sample_images/greek_sample.png').convert('RGB')
original_arr = np.array(img)

# OCR on original
result_original = ocr_engine.extract(original_arr)
print(f"OCR on ORIGINAL image:")
print(f"  Text: {result_original.get('text', 'NO TEXT')}")
print(f"  Engine: {result_original.get('engine', 'UNKNOWN')}")

# Restore the image
restored_arr = restoration.restore(original_arr, denoise=True, enhance=True)

# OCR on restored
result_restored = ocr_engine.extract(restored_arr)
print(f"\nOCR on RESTORED image:")
print(f"  Text: {result_restored.get('text', 'NO TEXT')}")
print(f"  Engine: {result_restored.get('engine', 'UNKNOWN')}")
