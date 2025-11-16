"""
Full processing pipeline that ties preprocessing, real OCR, DB recovery, and translation.
Designed to run with fallbacks so it works in development even if heavy dependencies are missing.
"""
import time
import logging
from typing import Dict, Any, Optional
from preprocessing import preprocess_for_ocr, pil_to_bytes
from ocr_real import RealAncientOCR
from script_db import initialize_db, recover_missing_text
from translator_real import RealTranslator

logger = logging.getLogger(__name__)


class RealProcessingPipeline:
    def __init__(self, seed_db: bool = True):
        # initialize DB if needed
        initialize_db()
        self.ocr = RealAncientOCR()
        self.translator = RealTranslator()

    def process_image(self, image_path_or_bytes, script_hint: Optional[str] = None, do_translate: bool = True) -> Dict[str, Any]:
        start = time.time()
        # Preprocess image
        try:
            pre = preprocess_for_ocr(image_path_or_bytes)
            pre_bytes = pil_to_bytes(pre)
        except Exception as e:
            logger.debug(f'Preprocessing failed: {e}')
            pre_bytes = image_path_or_bytes

        # OCR
        ocr_res = self.ocr.extract_text(pre_bytes, script_hint)
        text = ocr_res.get('text', '')
        confidence = ocr_res.get('confidence', 0.0)
        engine = ocr_res.get('engine', 'unknown')

        # Recover missing text
        repaired, matches = recover_missing_text((script_hint or 'latin'), text)

        # Translate
        translation = None
        if do_translate:
            try:
                translation = self.translator.translate_to_english(repaired, source_language=(script_hint or 'latin'))
            except Exception as e:
                logger.debug(f'Translation failed: {e}')
                translation = {'success': False}

        duration = time.time() - start

        return {
            'text': text,
            'repaired_text': repaired,
            'ocr_confidence': confidence,
            'ocr_engine': engine,
            'recovery_matches': matches,
            'translation': translation,
            'processing_time': duration,
        }


# Self-test helper
if __name__ == '__main__':
    import sys
    rp = RealProcessingPipeline()
    path = sys.argv[1] if len(sys.argv) > 1 else None
    if not path:
        print('Provide an image path to test')
    else:
        res = rp.process_image(path)
        print(res)
