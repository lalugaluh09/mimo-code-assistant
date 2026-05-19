"""Tests for utility modules."""

import pytest
from pathlib import Path

from mimo_assistant.utils.files import detect_language, SUPPORTED_EXTENSIONS


def test_detect_language_python():
    assert detect_language("main.py") == "python"


def test_detect_language_javascript():
    assert detect_language("app.js") == "javascript"


def test_detect_language_typescript():
    assert detect_language("index.ts") == "typescript"


def test_detect_language_unknown():
    assert detect_language("file.xyz") == "text"


def test_detect_language_case_insensitive():
    assert detect_language("Main.PY") == "python"


def test_supported_extensions_complete():
    """Ensure common languages are supported."""
    required = {".py", ".js", ".ts", ".go", ".rs", ".java", ".cpp"}
    assert required.issubset(set(SUPPORTED_EXTENSIONS.keys()))
