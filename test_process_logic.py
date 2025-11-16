#!/usr/bin/env python
"""Test the /api/process endpoint directly without HTTP."""

import sys
sys.path.insert(0, '.')

# Manually simulate a request to test the process_image function
from fastapi import FastAPI, UploadFile
from PIL import Image
import numpy as np
import io
import asyncio

# Import the modules
from restoration_simple import restoration
from colorization_simple import colorizer
from ocr_full_image import ocr_engine
from translator_enhanced import translator
from file_converter import converter
from script_db import recover_missing_text

# Load image
img_path = 'sample_images/greek_sample.png'
with open(img_path, 'rb') as f:
    contents = f.read()

# Simulate the request handling
print("Testing /api/process logic...")
try:
    filename = 'greek_sample.png'
    image = Image.open(io.BytesIO(contents)).convert('RGB')
    image_array = np.array(image)
    
    # IMPORTANT: OCR MUST RUN ON ORIGINAL IMAGE BEFORE RESTORATION
    original_image_for_ocr = image_array.copy()
    
    # 1. OCR on ORIGINAL image
    print("1. OCR on original image...")
    ocr_result = {"text": "", "language": "unknown"}
    if ocr_engine:
        ocr_result = ocr_engine.extract(original_image_for_ocr)
        print(f"   OCR result: {ocr_result}")
    
    # 2. Restoration
    print("2. Restoration...")
    if restoration:
        restored = restoration.restore(image_array, denoise=True, enhance=True)
        print(f"   Restored image shape: {restored.shape}")
        image_array = restored
    
    # 3. Colorization
    print("3. Colorization...")
    if colorizer:
        colorized = colorizer.auto_colorize(image_array)
        print(f"   Colorized image shape: {colorized.shape}")
    
    # 4. Text Recovery
    print("4. Text recovery...")
    repaired_text, matches = recover_missing_text(ocr_result.get('language', ''), ocr_result.get('text', ''))
    print(f"   Repaired text: {repaired_text}")
    print(f"   Matches: {len(matches)} patterns found")
    
    # 5. Translation
    print("5. Translation...")
    translated_text = repaired_text
    if translator:
        trans_result = translator.translate(repaired_text, ocr_result.get('language', 'greek'), 'english')
        translated_text = trans_result.get('translated_text', repaired_text)
        print(f"   Translated text: {translated_text}")
    
    print("\n✅ ALL STEPS COMPLETED SUCCESSFULLY!")
    print(f"OCR TEXT: {ocr_result.get('text', 'NO TEXT')}")
    print(f"ENGINE: {ocr_result.get('engine', 'UNKNOWN')}")

except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
