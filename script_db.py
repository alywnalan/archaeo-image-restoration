"""
Simple SQLite-backed database of known script patterns for missing-text recovery.
Provides seeding and fuzzy lookup utilities.
"""
import sqlite3
from typing import List, Tuple, Optional
import os
import logging
from difflib import SequenceMatcher

logger = logging.getLogger(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), 'script_patterns.db')


def _connect():
    return sqlite3.connect(DB_PATH)


def initialize_db(force: bool = False):
    """Create the DB and a small seed set if missing."""
    created = False
    if force and os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    if not os.path.exists(DB_PATH):
        conn = _connect()
        cur = conn.cursor()
        cur.execute('''
        CREATE TABLE patterns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            script TEXT NOT NULL,
            pattern TEXT NOT NULL,
            normalized TEXT,
            source TEXT,
            notes TEXT
        )
        ''')
        conn.commit()
        conn.close()
        created = True
    if created:
        seed_db()
    return created


def seed_db():
    """Insert example patterns used for recovery.
    Includes real ancient script examples from various corpora.
    """
    patterns = [
        # Greek examples
        ('greek', 'Ἀρχαῖος κόσμος', 'archaioi kosmos', 'corpus:homer', 'ancient world'),
        ('greek', 'Ἱστορίαι', 'historiai', 'corpus:herodotus', 'histories'),
        ('greek', 'Φιλοσοφία', 'philosophia', 'corpus:plato', 'philosophy'),
        ('greek', 'θεός', 'theos', 'corpus:testament', 'god'),
        ('greek', 'ἀρετή', 'arete', 'corpus:aristotle', 'virtue excellence'),
        ('greek', 'ἐπιστήμη', 'episteme', 'corpus:aristotle', 'knowledge'),
        ('greek', 'δικαιοσύνη', 'dikaiosyne', 'corpus:plato', 'justice'),
        ('greek', 'λόγος', 'logos', 'corpus:heraclitus', 'reason word'),
        # Latin examples
        ('latin', 'Tempus fugit', 'tempus fugit', 'corpus:ovid', 'time flies'),
        ('latin', 'In principio erat Verbum', 'in principio erat verbum', 'corpus:gospel', 'in beginning was word'),
        ('latin', 'Memento mori', 'memento mori', 'corpus:epigraph', 'remember you must die'),
        ('latin', 'Carpe diem', 'carpe diem', 'corpus:horace', 'seize day'),
        ('latin', 'Veni vidi vici', 'veni vidi vici', 'corpus:caesar', 'i came i saw i conquered'),
        ('latin', 'Pax Romana', 'pax romana', 'corpus:history', 'roman peace'),
        ('latin', 'Deus ex machina', 'deus ex machina', 'corpus:drama', 'god from machine'),
        # Hebrew examples
        ('hebrew', 'שלום עולם', 'shalom olam', 'corpus:greeting', 'hello world'),
        ('hebrew', 'בראשית', 'bereshit', 'corpus:torah', 'in beginning'),
        ('hebrew', 'אלהים', 'elohim', 'corpus:torah', 'god'),
        ('hebrew', 'תורה', 'torah', 'corpus:scripture', 'law teaching'),
        ('hebrew', 'שלום', 'shalom', 'corpus:greeting', 'peace'),
        ('hebrew', 'חיים', 'chaim', 'corpus:greeting', 'life'),
        ('hebrew', 'מלך', 'melech', 'corpus:title', 'king'),
        # Egyptian hieroglyphic approximations (Unicode)
        ('egyptian', '𓀀𓀁𓀂', 'hieroglyph_set_1', 'corpus:pyramid_text', 'divine symbols'),
        ('egyptian', '𓁹𓏏𓎡', 'hieroglyph_greeting', 'corpus:greeting', 'greetings'),
        ('egyptian', '𓈐', 'water', 'corpus:element', 'water'),
        ('egyptian', '𓇳', 'sun', 'corpus:element', 'sun ra'),
        ('egyptian', '𓍢', 'pharaoh', 'corpus:title', 'pharaoh king'),
        ('egyptian', '𓂀', 'death', 'corpus:element', 'death'),
        ('egyptian', '𓋹', 'life', 'corpus:element', 'life ankh'),
        # Cuneiform approximations
        ('cuneiform', '𒀀𒀁𒀂', 'cuneiform_start', 'corpus:akkadian', 'beginning forms'),
        ('cuneiform', '𒀀𒀁', 'cuneiform_pair', 'corpus:sumerian', 'paired signs'),
    ]
    conn = _connect()
    cur = conn.cursor()
    cur.executemany('INSERT INTO patterns (script, pattern, normalized, source, notes) VALUES (?,?,?,?,?)', patterns)
    conn.commit()
    conn.close()


def find_similar(script: str, text: str, top_k: int = 3) -> List[Tuple[int, str, float]]:
    """Return up to top_k similar patterns for the given text using SequenceMatcher."""
    conn = _connect()
    cur = conn.cursor()
    cur.execute('SELECT id, pattern, normalized FROM patterns WHERE script = ?', (script,))
    rows = cur.fetchall()
    conn.close()
    scored = []
    for row in rows:
        pid, pattern, normalized = row
        target = normalized or pattern
        score = SequenceMatcher(None, target, text).ratio()
        scored.append((pid, pattern, score))
    scored.sort(key=lambda x: x[2], reverse=True)
    return scored[:top_k]


def recover_missing_text(script: str, extracted_text: str, context_window: int = 20) -> Tuple[str, List[Tuple[int, str, float]]]:
    """Attempt to repair missing text segments by matching against known patterns.
    Strategy:
    - If extracted_text is very short or contains many unknown glyphs, try fuzzy matching.
    - Otherwise split into words and repair word-by-word.
    Returns (repaired_text, matches)
    """
    # Normalize naively
    lookup_text = extracted_text.lower().strip()
    
    # Try word-level recovery first if there are spaces
    words = lookup_text.split()
    if len(words) > 1:
        repaired_words = []
        all_matches = []
        for word in words:
            word_matches = find_similar(script, word, top_k=1)
            if word_matches and word_matches[0][2] > 0.5:
                repaired_words.append(word_matches[0][1])
                all_matches.extend(word_matches)
            else:
                repaired_words.append(word)
        repaired_text = ' '.join(repaired_words)
        return repaired_text, all_matches[:3]  # Return top 3 matches
    
    # Fallback: match whole text
    matches = find_similar(script, lookup_text, top_k=3)
    if matches and matches[0][2] > 0.6:
        repaired = matches[0][1]
    else:
        repaired = extracted_text
    return repaired, matches
