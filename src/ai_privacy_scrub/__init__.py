"""ai-privacy-scrub: scrub personal data before pasting text into an AI.

Placeholder mode + restore is the core workflow: send ``[手机号1]`` to the
AI, then swap real values back into its reply locally. Zero dependencies,
fully offline.
"""
from .core import (
    CATEGORIES, MODES, Finding, ScrubResult, detect, fake_value,
    format_report, mask_value, restore, scrub,
)
from .i18n import LANGS, detect_lang, normalize_lang, t

__version__ = "0.1.0"
__all__ = [
    "CATEGORIES", "MODES", "Finding", "ScrubResult", "detect", "fake_value",
    "format_report", "mask_value", "restore", "scrub",
    "LANGS", "detect_lang", "normalize_lang", "t", "__version__",
]
