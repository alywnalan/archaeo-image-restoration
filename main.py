"""
Main FastAPI Application - Archaeological Image Processing
Enhanced with Restoration, Colorization, OCR, Translation, and Multi-Format Support
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import numpy as np
from PIL import Image
import io
import os
import base64
import logging
from datetime import datetime
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================================================
# IMPORT NEW ENHANCED MODULES
# ============================================================================

try:
    from restoration_simple import restoration, array_to_base64 as resto_to_b64
    logger.info("✅ Restoration module loaded")
except Exception as e:
    logger.error(f"❌ Restoration module error: {e}")
    restoration = None

try:
    from colorization_simple import colorizer, array_to_base64 as color_to_b64
    logger.info("✅ Colorization module loaded")
except Exception as e:
    logger.error(f"❌ Colorization module error: {e}")
    colorizer = None

try:
    from ocr_full_image import ocr_engine
    logger.info("✅ OCR Full-Image module loaded")
except Exception as e:
    logger.error(f"❌ OCR module error: {e}")
    ocr_engine = None

try:
    from translator_enhanced import translator
    logger.info("✅ Enhanced Translator module loaded")
except Exception as e:
    logger.error(f"❌ Translator module error: {e}")
    translator = None

try:
    from file_converter import converter
    logger.info("✅ Multi-Format Converter module loaded")
except Exception as e:
    logger.error(f"❌ Converter module error: {e}")
    converter = None

try:
    from script_db import initialize_db, recover_missing_text
    initialize_db()
    logger.info("✅ Script database loaded")
except Exception as e:
    logger.error(f"❌ Database error: {e}")
    def recover_missing_text(script, extracted_text):
        return extracted_text, []

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def image_to_base64(image: np.ndarray) -> str:
    """Convert numpy array to base64 string."""
    if len(image.shape) == 2:
        img = Image.fromarray(image, mode='L')
    else:
        image = np.clip(image, 0, 255).astype(np.uint8)
        img = Image.fromarray(image, mode='RGB')
    
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    img_base64 = base64.b64encode(buffer.getvalue()).decode()
    return f"data:image/png;base64,{img_base64}"

def get_image_statistics(image: np.ndarray) -> Dict:
    """Get basic image statistics."""
    arr = np.array(image).astype(float)
    return {
        'shape': list(arr.shape),
        'dtype': str(arr.dtype),
        'min': float(np.min(arr)),
        'max': float(np.max(arr)),
        'mean': float(np.mean(arr)),
        'std': float(np.std(arr))
    }

# ============================================================================
# FASTAPI INITIALIZATION
# ============================================================================

app = FastAPI(
    title="Archaeological Image Processing API",
    description="Enhanced API with Restoration, Colorization, Full-Image OCR, Translation, and Multi-Format Support",
    version="2.0.0"
)

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ============================================================================
# HEALTH CHECK
# ============================================================================

@app.get("/")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "ok",
        "service": "Archaeological Image Processing API v2.0",
        "features": {
            "restoration": restoration is not None,
            "colorization": colorizer is not None,
            "ocr": ocr_engine is not None,
            "translation": translator is not None,
            "file_converter": converter is not None
        }
    }

# ============================================================================
# RESTORATION ENDPOINT
# ============================================================================

@app.post("/api/restore")
async def restore_image(file: UploadFile = File(...)):
    """
    Restore an archaeological image using denoising and enhancement.
    """
    try:
        start_time = datetime.now()
        # Read image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert('RGB')
        image_array = np.array(image)
        
        if restoration is None:
            raise ValueError("Restoration module not available")
        
        # Apply restoration
        restored = restoration.restore(image_array, denoise=True, enhance=True, strength=5)
        
        # Convert to base64
        restored_base64 = image_to_base64(restored)
        
        # Get statistics
        stats = get_image_statistics(restored)
        
        total_time = (datetime.now() - start_time).total_seconds()
        logger.info(f"✅ Restoration successful: {file.filename} in {total_time:.2f}s")
        
        return {
            "status": "success",
            "restored_image": restored_base64,
            "statistics": stats,
            "engine": "SimpleRestoration v1.0",
            "timestamp": datetime.now().isoformat(),
            "processing_time": total_time
        }
    
    except Exception as e:
        logger.error(f"❌ Restoration error: {e}")
        raise HTTPException(status_code=400, detail=f"Restoration failed: {str(e)}")

# ============================================================================
# COLORIZATION ENDPOINT
# ============================================================================

@app.post("/api/colorize")
async def colorize_image(file: UploadFile = File(...)):
    """
    Colorize a grayscale archaeological image.
    """
    try:
        start_time = datetime.now()
        # Read image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert('RGB')
        image_array = np.array(image)
        
        if colorizer is None:
            raise ValueError("Colorization module not available")
        
        # Apply colorization
        colorized = colorizer.auto_colorize(image_array)
        
        # Convert to base64
        colorized_base64 = image_to_base64(colorized)
        
        # Get statistics
        stats = get_image_statistics(colorized)
        
        total_time = (datetime.now() - start_time).total_seconds()
        logger.info(f"✅ Colorization successful: {file.filename} in {total_time:.2f}s")
        
        return {
            "status": "success",
            "colorized_image": colorized_base64,
            "statistics": stats,
            "engine": "SimpleColorization v1.0",
            "method": "sepia-based",
            "timestamp": datetime.now().isoformat(),
            "processing_time": total_time
        }
    
    except Exception as e:
        logger.error(f"❌ Colorization error: {e}")
        raise HTTPException(status_code=400, detail=f"Colorization failed: {str(e)}")

# ============================================================================
# OCR + TRANSLATION ENDPOINT (FULL IMAGE)
# ============================================================================

@app.post("/api/ocr_translate")
async def ocr_and_translate(file: UploadFile = File(...), script_hint: str = Form('auto'), target_language: str = Form('english')):
    """
    Extract text from entire image and translate.
    Supports multiple ancient languages and file formats.
    """
    try:
        # Read file content
        contents = await file.read()
        filename = file.filename
        
        # Convert file if needed
        if converter and not filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            logger.info(f"Converting file format: {filename}")
            images, ftype = converter.convert_file(contents, filename)
            if not images:
                raise ValueError(f"Could not convert {filename}")
            image_array = np.array(images[0])
        else:
            image = Image.open(io.BytesIO(contents)).convert('RGB')
            image_array = np.array(image)
        
        # OCR - READS FULL IMAGE
        if ocr_engine is None:
            raise ValueError("OCR engine not available")
        
        ocr_result = ocr_engine.extract(image_array)
        extracted_text = ocr_result.get('text', '')
        detected_language = ocr_result.get('language', 'unknown')
        # If the user provided a script hint, prefer it over auto-detection
        if script_hint and script_hint.lower() != 'auto':
            detected_language = script_hint.lower()
        
        # Text recovery (repair damaged text)
        repaired_text, matches = recover_missing_text(detected_language, extracted_text)
        
        # Translation - TRANSLATES ENTIRE TEXT
        if translator:
            translation_result = translator.translate(
                repaired_text, 
                detected_language, 
                'english'
            )
            translated_text = translation_result.get('translated_text', repaired_text)
        else:
            translated_text = repaired_text
        
        logger.info(f"✅ OCR + Translation successful: {filename} ({ocr_result.get('line_count', 0)} lines)")
        
        return {
            "status": "success",
            "filename": filename,
            "ocr_result": {
                "text": extracted_text,
                "language": detected_language,
                "confidence": ocr_result.get('confidence', 0),
                "line_count": ocr_result.get('line_count', 0),
                "engine": "FullImageOCR v2.0"
            },
            "recovery": {
                "repaired_text": repaired_text,
                "method": "pattern-matching-database"
            },
            "recovery_matches": [
                {"pattern": m[1], "score": m[2]} for m in matches
            ],
            # Backward compatible keys and explicit 'translated_text' key
            "translation": {
                "original": repaired_text,
                "translated": translated_text,
                "translated_text": translated_text,
                "source_language": detected_language,
                "target_language": "english",
                "confidence": translation_result.get('confidence', 0) if translator else 0,
                "engine": "AncientLanguageTranslator v2.0"
            },
            "ocr_text": extracted_text,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        logger.error(f"❌ OCR/Translation error: {e}")
        raise HTTPException(status_code=400, detail=f"OCR/Translation failed: {str(e)}")

# ============================================================================
# FULL PROCESSING PIPELINE
# ============================================================================

@app.post("/api/process")
async def process_image(file: UploadFile = File(...), use_real_pipeline: bool = Form(True), script_hint: str = Form('auto'), target_language: str = Form('english')):
    """
    Full processing pipeline:
    1. File format conversion (if needed)
    2. Image restoration
    3. Colorization (if grayscale)
    4. OCR on entire image
    5. Text recovery
    6. Translation
    """
    try:
        start_time = datetime.now()
        
        # Read file
        contents = await file.read()
        filename = file.filename
        
        # Handle file conversion
        original_format = filename.split('.')[-1].lower()
        if converter and original_format not in ['png', 'jpg', 'jpeg']:
            logger.info(f"Converting {original_format} to image...")
            images, ftype = converter.convert_file(contents, filename)
            if not images:
                raise ValueError(f"Could not convert {filename}")
            image_array = np.array(images[0])
            logger.info(f"✅ File converted from {original_format} to image")
        else:
            image = Image.open(io.BytesIO(contents)).convert('RGB')
            image_array = np.array(image)
        
        # IMPORTANT: OCR MUST RUN ON ORIGINAL IMAGE BEFORE RESTORATION
        # Restoration denoising can destroy text clarity that OCR needs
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
        
        # Calculate timing
        total_time = (datetime.now() - start_time).total_seconds()
        
        logger.info(f"✅ Full processing complete: {filename} in {total_time:.2f}s")
        
        return {
            "status": "success",
            "filename": filename,
            "format_converted": original_format not in ['png', 'jpg', 'jpeg'],
            "restoration": restoration_result,
            "colorization": colorization_result,
            "ocr": {
                "text": ocr_result.get('text', ''),
                "language": ocr_result.get('language', ''),
                "confidence": ocr_result.get('confidence', 0),
                "line_count": ocr_result.get('line_count', 0),
                "engine": ocr_result.get('engine', '')
            },
            # Backwards compatible top-level key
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
                "source_language": ocr_result.get('language', ''),
                "target_language": "english"
            },
            "annotated_image": (
                restoration_result.get('image') if restoration_result else 
                (colorization_result.get('image') if colorization_result else None)
            ),
            "timing": {
                "total_seconds": total_time,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    except Exception as e:
        logger.error(f"❌ Processing error: {e}")
        raise HTTPException(status_code=400, detail=f"Processing failed: {str(e)}")

# ============================================================================
# PLACEHOLDER ENDPOINTS (For compatibility)
# ============================================================================

@app.post("/api/detect")
async def detect_objects(file: UploadFile = File(...)):
    """Artifact detection placeholder."""
    return {"status": "ok", "message": "Detection endpoint available"}

@app.post("/api/classify")
async def classify_artifact(file: UploadFile = File(...)):
    """Artifact classification placeholder."""
    return {"status": "ok", "message": "Classification endpoint available"}

# ============================================================================
# RUN THE SERVER
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
