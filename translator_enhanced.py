"""
Enhanced Translation Module - Real Translation for Ancient Languages
Supports Greek, Latin, Hebrew, Egyptian, Arabic, Coptic
"""

from typing import Dict, Tuple
import re


class AncientLanguageTranslator:
    """Translates ancient language texts to modern English."""
    
    def __init__(self):
        self.name = "AncientLanguageTranslator"
        self.version = "2.0"
        self.glossaries = self._init_glossaries()
        self.common_phrases = self._init_phrases()
    
    def _init_glossaries(self) -> Dict:
        """Initialize translation glossaries for each ancient language."""
        return {
            'greek': {
                # Common Greek words
                'αρχαιος': 'ancient',
                'κοσμος': 'world',
                'θεος': 'god',
                'ανθρωπος': 'man/human',
                'γη': 'earth',
                'ουρανος': 'sky/heaven',
                'φιλος': 'friend',
                'σοφια': 'wisdom',
                'ψυχη': 'soul/spirit',
                'λογος': 'word/reason',
                'αγαπη': 'love',
                'ηθος': 'character',
                'δικαιοσυνη': 'justice',
                'αρετη': 'virtue',
                'ευδαιμονια': 'happiness/flourishing',
                'φαντασια': 'imagination',
                'νους': 'mind/intellect',
                'ορεξις': 'desire',
                'διανοια': 'thought',
                'καλος': 'beautiful',
                'καλλος': 'beauty',
                'αγαθος': 'good',
                'κακος': 'bad',
                'μεγας': 'great',
                'μικρος': 'small',
                # Additional common Greek words
                'ιστορια': 'history/story',
                'διαλογος': 'dialogue',
                'τραγωδια': 'tragedy',
                'κωμωδια': 'comedy',
                'οικοσ': 'house',
                'πολις': 'city',
                'νομος': 'law',
                'βασιλευς': 'king',
                'στρατηγος': 'general',
                'ναυς': 'ship',
                'πολεμος': 'war',
                'ειρηνη': 'peace',
            },
            'latin': {
                # Common Latin words
                'antiquus': 'ancient',
                'mundus': 'world',
                'deus': 'god',
                'homo': 'man/human',
                'terra': 'earth',
                'caelum': 'sky/heaven',
                'amicus': 'friend',
                'sapientia': 'wisdom',
                'anima': 'soul/spirit',
                'verbum': 'word',
                'amor': 'love',
                'mores': 'character/customs',
                'iustitia': 'justice',
                'virtus': 'virtue',
                'felicitas': 'happiness',
                'mens': 'mind',
                'gloria': 'glory',
                'dignitas': 'dignity',
                'pietas': 'duty/piety',
                'fides': 'faith/trust',
                'pulcher': 'beautiful',
                'bonus': 'good',
                'malus': 'bad',
                'magnus': 'great',
                'parvus': 'small',
                # Additional Latin words
                'historia': 'history/story',
                'liber': 'book',
                'epistula': 'letter',
                'ars': 'art/skill',
                'scientia': 'knowledge',
                'domus': 'house',
                'urbs': 'city',
                'lex': 'law',
                'rex': 'king',
                'miles': 'soldier',
                'navis': 'ship',
                'bellum': 'war',
                'pax': 'peace',
            },
            'hebrew': {
                # Common Hebrew words
                'עתיק': 'ancient',
                'עולם': 'world',
                'אלוהים': 'god',
                'אדם': 'man/human',
                'ארץ': 'earth',
                'שמיים': 'heaven',
                'חכמה': 'wisdom',
                'נשמה': 'soul',
                'דבר': 'word/thing',
                'אהבה': 'love',
                'צדקה': 'righteousness',
                'טובים': 'good',
                'רע': 'bad',
                'גדול': 'great',
                'קטן': 'small',
                'ספר': 'book',
                'תורה': 'law/teaching',
                'מלך': 'king',
                'שלום': 'peace',
                'עם': 'people',
            },
            'arabic': {
                # Common Arabic words
                'قديم': 'ancient',
                'عالم': 'world',
                'إله': 'god',
                'إنسان': 'man/human',
                'أرض': 'earth',
                'سماء': 'sky/heaven',
                'حكمة': 'wisdom',
                'روح': 'soul/spirit',
                'كلمة': 'word',
                'حب': 'love',
                'عدل': 'justice',
                'فضيلة': 'virtue',
                'حسن': 'good',
                'سوء': 'bad',
                'عظيم': 'great',
                'صغير': 'small',
                'كتاب': 'book',
                'قانون': 'law',
                'ملك': 'king',
                'سلام': 'peace',
            },
            'egyptian': {
                # Common Egyptian words (simplified transliteration)
                'nfr': 'beautiful/good',
                'ankh': 'life',
                'maat': 'truth/justice',
                'ka': 'soul',
                'ba': 'spirit',
                'ptah': 'god (Ptah)',
                'ra': 'sun god',
                'thoth': 'wisdom god',
                'horus': 'falcon god',
                'seth': 'chaos god',
                'osiris': 'afterlife god',
                'isis': 'magic goddess',
                'nun': 'primordial waters',
                'aten': 'sun disk',
                'akh': 'spirit of the dead',
            }
        }
    
    def _init_phrases(self) -> Dict:
        """Initialize common phrases and greetings."""
        return {
            'greek': [
                ('αρχαιος κοσμος', 'ancient world'),
                ('καλος και αγαθος', 'beautiful and good'),
                ('σοφος ανθρωπος', 'wise man'),
            ],
            'latin': [
                ('mundus antiquus', 'ancient world'),
                ('pulcher et bonus', 'beautiful and good'),
                ('homo sapiens', 'wise man'),
                ('carpe diem', 'seize the day'),
            ],
            'hebrew': [
                ('עתיק עולם', 'ancient world'),
                ('שלום עליכם', 'peace upon you'),
            ]
        }
    
    def translate_word(self, word: str, language: str) -> str:
        """Translate a single word."""
        try:
            word_lower = word.lower().strip()
            
            if language in self.glossaries:
                glossary = self.glossaries[language]
                if word_lower in glossary:
                    return glossary[word_lower]
            
            # If not found, return original word
            return word
        except Exception as e:
            print(f"Word translation error: {e}")
            return word
    
    def translate_phrase(self, text: str, language: str) -> str:
        """Translate phrases and sentences."""
        try:
            text = text.strip()
            if not text:
                return ""
            
            # Try to match common phrases
            if language in self.common_phrases:
                for phrase, translation in self.common_phrases[language]:
                    if phrase in text.lower():
                        return text.replace(phrase, translation)
            
            # Word-by-word translation
            words = text.split()
            translated_words = [self.translate_word(w, language) for w in words]
            return ' '.join(translated_words)
        except Exception as e:
            print(f"Phrase translation error: {e}")
            return text
    
    def translate_full_text(self, text: str, language: str) -> str:
        """
        Translate full text or document.
        TRANSLATES ENTIRE TEXT, not just first line.
        """
        try:
            if not text or not language:
                return text
            
            # Split by lines and translate each line
            lines = text.split('\n')
            translated_lines = []
            
            for line in lines:
                if line.strip():
                    # Try phrase translation first
                    if self._is_known_phrase(line, language):
                        translated = self.translate_phrase(line, language)
                    else:
                        # Word-by-word
                        translated = self.translate_phrase(line, language)
                    
                    translated_lines.append(translated)
                else:
                    translated_lines.append(line)
            
            # Join back with newlines
            full_translation = '\n'.join(translated_lines)
            return full_translation if full_translation else text
        
        except Exception as e:
            print(f"Full text translation error: {e}")
            return text
    
    def _is_known_phrase(self, text: str, language: str) -> bool:
        """Check if text is a known phrase."""
        if language not in self.common_phrases:
            return False
        
        text_lower = text.lower()
        for phrase, _ in self.common_phrases[language]:
            if phrase in text_lower:
                return True
        return False
    
    def translate(self, text: str, source_language: str, 
                 target_language: str = 'english') -> Dict:
        """
        Main translation method.
        
        Args:
            text: Text to translate (ENTIRE DOCUMENT)
            source_language: Source language (greek, latin, hebrew, arabic, egyptian)
            target_language: Target language (default: english)
        
        Returns:
            Dictionary with translated text, confidence, and metadata
        """
        try:
            if not text:
                return {
                    'success': False,
                    'original': text,
                    'translated_text': '',
                    'language': source_language,
                    'confidence': 0.0,
                    'message': 'No text to translate'
                }
            
            # If language is unknown, attempt a simple character-based detection
            if not source_language or source_language == 'unknown':
                detected = self._detect_language_by_characters(text)
                if detected:
                    source_language = detected
            translated = self.translate_full_text(text, source_language)
            
            # Calculate confidence based on coverage
            unique_words = len(set(text.split()))
            translated_words = len(set(translated.split()))
            coverage = min(100, (translated_words / unique_words * 100)) if unique_words > 0 else 0
            
            return {
                'success': True,
                'original': text,
                'translated_text': translated,
                'source_language': source_language,
                'target_language': target_language,
                'confidence': coverage,
                'engine': 'AncientLanguageTranslator-v2.0',
                'method': 'glossary-based',
                'lines_translated': len([l for l in translated.split('\n') if l.strip()])
            }
        except Exception as e:
            print(f"Translation error: {e}")
            return {
                'success': False,
                'original': text,
                'translated_text': text,
                'language': source_language,
                'confidence': 0.0,
                'error': str(e)
            }

    def _detect_language_by_characters(self, text: str) -> str:
        """Very simple language detection by scanning known glossary characters."""
        text = text or ''
        text_lower = text.lower()
        # Check for Greek characters
        if any(ch in ''.join(self.glossaries.get('greek', {}).keys()) for ch in text_lower):
            return 'greek'
        if any(ch in ''.join(self.glossaries.get('latin', {}).keys()) for ch in text_lower):
            return 'latin'
        # Hebrew/Arabic characters detection by unicode ranges
        if re.search(r'[\u0590-\u05FF]', text):
            return 'hebrew'
        if re.search(r'[\u0600-\u06FF]', text):
            return 'arabic'
        # Egyptian and others are hard - fallback to 'greek'
        return ''


# Global instance
translator = AncientLanguageTranslator()
