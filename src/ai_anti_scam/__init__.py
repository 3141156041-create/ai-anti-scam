# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f861e5d2-5b696be2
"""ai-anti-scam: rule-based detector for AI deepfake & common scam scripts."""
from .detector import analyze, format_result, Result, Signal
from .i18n import LANGS, normalize_lang
__version__ = "0.2.4"
__all__ = ["analyze", "format_result", "Result", "Signal", "LANGS", "normalize_lang", "__version__"]
