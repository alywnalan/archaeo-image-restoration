#!/usr/bin/env python
"""Isolated test for translator module."""

from translator_enhanced import translator

try:
    result = translator.translate('hello world', 'english', 'english')
    print(f"✅ Translator works!")
    print(f"Result: {result}")
except Exception as e:
    print(f"❌ Translator error: {e}")
    import traceback
    traceback.print_exc()
