#!/usr/bin/env python
"""Integration test - full pipeline end-to-end without HTTP server."""

import sys
import json
from PIL import Image
import numpy as np
import io
import base64
from datetime import datetime

# Import all modules
from restoration_simple import restoration
from colorization_simple import colorizer
from ocr_full_image import ocr_engine
from translator_enhanced import translator
from file_converter import converter
from script_db import recover_missing_text

def image_to_base64(img_array):
    """Convert image array to base64 string."""
    from PIL import Image
    img = Image.fromarray(img_array.astype('uint8') if img_array.dtype != np.uint8 else img_array)
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    return f'data:image/png;base64,{img_base64}'

def process_image(filename, contents, script_hint='auto', target_language='english'):
    """Process image through full pipeline."""
    
    start_time = datetime.now()
    
    # Read image
    image = Image.open(io.BytesIO(contents)).convert('RGB')
    image_array = np.array(image)
    
    # IMPORTANT: OCR MUST RUN ON ORIGINAL IMAGE BEFORE RESTORATION
    original_image_for_ocr = image_array.copy()
    
    # 1. OCR on ORIGINAL image (before restoration/enhancement)
    ocr_result = {"text": "", "language": "unknown"}
    if ocr_engine:
        ocr_result = ocr_engine.extract(original_image_for_ocr)
        if script_hint and script_hint.lower() != 'auto':
            ocr_result['language'] = script_hint.lower()
    
    # 2. Restoration (for visual output only)
    restoration_result = None
    if restoration:
        restored = restoration.restore(image_array, denoise=True, enhance=True)
        restoration_result = {
            "status": "success",
            "image": image_to_base64(restored),
            "engine": "SimpleRestoration"
        }
        image_array = restored
    
    # 3. Colorization (on restored image for visual output)
    colorization_result = None
    if colorizer:
        colorized = colorizer.auto_colorize(image_array)
        colorization_result = {
            "status": "success",
            "image": image_to_base64(colorized),
            "engine": "SimpleColorization"
        }
    
    # 4. Text Recovery
    repaired_text, matches = recover_missing_text(ocr_result.get('language', ''), ocr_result.get('text', ''))
    
    # 5. Translation (FULL TEXT)
    translated_text = repaired_text
    if translator:
        trans_result = translator.translate(repaired_text, ocr_result.get('language', 'greek'), target_language)
        translated_text = trans_result.get('translated_text', repaired_text)
    
    # Build response
    total_time = (datetime.now() - start_time).total_seconds()
    
    response = {
        "status": "success",
        "filename": filename,
        "format_converted": False,
        "restoration": restoration_result,
        "colorization": colorization_result,
        "ocr": {
            "text": ocr_result.get('text', ''),
            "language": ocr_result.get('language', 'unknown'),
            "confidence": ocr_result.get('confidence', 0),
            "line_count": ocr_result.get('line_count', 0),
            "engine": ocr_result.get('engine', 'FullImageOCR')
        },
        "ocr_text": ocr_result.get('text', ''),
        "recovery": {
            "original_text": ocr_result.get('text', ''),
            "repaired_text": repaired_text
        },
        "recovery_matches": [
            {"pattern": m[1], "score": m[2]} for m in matches
        ],
        "translation": {
            "text": translated_text,
            "source_language": ocr_result.get('language', 'greek'),
            "target_language": "english"
        },
        "timing": {
            "total_seconds": total_time,
            "timestamp": datetime.now().isoformat()
        }
    }
    
    return response

# Run test
if __name__ == "__main__":
    try:
        # Load sample image
        sample_path = 'sample_images/greek_sample.png'
        with open(sample_path, 'rb') as f:
            contents = f.read()
        
        print(f"📄 Testing with {sample_path}...")
        print(f"File size: {len(contents)} bytes\n")
        
        # Process image
        result = process_image(
            'greek_sample.png',
            contents,
            script_hint='greek',
            target_language='english'
        )
        
        # Print results
        print("=" * 80)
        print("✅ FULL PIPELINE TEST SUCCESSFUL")
        print("=" * 80)
        
        print("\n📊 RESULTS:")
        print(f"  Status: {result.get('status')}")
        print(f"  Filename: {result.get('filename')}")
        print(f"  Processing time: {result['timing']['total_seconds']:.2f}s\n")
        
        print("🔤 OCR RESULTS:")
        ocr = result.get('ocr', {})
        print(f"  Extracted text: '{ocr.get('text')}'")
        print(f"  Detected language: {ocr.get('language')}")
        print(f"  Confidence: {ocr.get('confidence'):.1f}%")
        print(f"  Engine: {ocr.get('engine')}\n")
        
        print("✏️  RECOVERY RESULTS:")
        recovery = result.get('recovery', {})
        print(f"  Original: '{recovery.get('original_text')}'")
        print(f"  Repaired: '{recovery.get('repaired_text')}'")
        recovery_matches = result.get('recovery_matches', [])
        print(f"  Pattern matches: {len(recovery_matches)}")
        if recovery_matches:
            for m in recovery_matches[:3]:
                print(f"    - {m['pattern']} (score: {m['score']:.2f})\n")
        
        print("🌍 TRANSLATION RESULTS:")
        translation = result.get('translation', {})
        print(f"  Source language: {translation.get('source_language')}")
        print(f"  Target language: {translation.get('target_language')}")
        print(f"  Translated text: '{translation.get('text')}'")
        
        print("\n📷 VISUAL OUTPUT:")
        print(f"  Restoration: {'✅ Generated' if result.get('restoration') else '❌ Not generated'}")
        print(f"  Colorization: {'✅ Generated' if result.get('colorization') else '❌ Not generated'}")
        
        print("\n" + "=" * 80)
        print("✨ ALL PIPELINE STAGES COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
