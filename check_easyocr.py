#!/usr/bin/env python
"""Check EasyOCR installation and available languages."""

try:
    import easyocr
    print("✅ EasyOCR is installed")
    
    # Try to list available models
    import os
    model_dir = os.path.expanduser('~/.EasyOCR/model')
    if os.path.exists(model_dir):
        files = os.listdir(model_dir)
        print(f"Available EasyOCR models: {files}")
    else:
        print("No EasyOCR models downloaded yet")
    
    # Try to create reader with Greek and English
    print("\nTrying to initialize EasyOCR reader with Greek and English...")
    reader = easyocr.Reader(['el', 'en'], gpu=False)
    print("✅ Reader created successfully")
    
    # Test on a simple image
    from PIL import Image, ImageDraw, ImageFont
    import numpy as np
    
    print("\nTesting OCR on synthetic Greek text...")
    # Create test image with Greek text
    img = Image.new('RGB', (400, 100), color='white')
    draw = ImageDraw.Draw(img)
    draw.text((10, 10), "αρχαιος κοσμος", fill='black')
    
    arr = np.array(img)
    result = reader.readtext(arr)
    print(f"OCR Result: {result}")
    
    if result:
        texts = [r[1] for r in result]
        print(f"Extracted text: {' '.join(texts)}")
    
except ImportError:
    print("❌ EasyOCR not installed")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
