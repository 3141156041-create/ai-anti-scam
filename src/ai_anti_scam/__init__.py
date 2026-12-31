"""ai-anti-scam: rule-based detector for AI deepfake & common scam scripts."""
from .detector import analyze, format_result, Result, Signal
from .i18n import LANGS, normalize_lang
__version__ = "0.1.0"
__all__ = ["analyze", "format_result", "Result", "Signal", "LANGS", "normalize_lang", "__version__"]
