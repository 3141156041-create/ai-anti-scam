# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f861e5d2-5b696be2
"""Rule-based scam detector: score, level, signals, type, advice."""
from __future__ import annotations
from dataclasses import dataclass, field, asdict
from .rules import COMPILED
from .i18n import normalize_lang, t

@dataclass
class Signal:
    category: str
    weight: int
    matches: list[str] = field(default_factory=list)

@dataclass
class Result:
    score: int
    level: str  # low|medium|high|critical
    scam_type: str
    signals: list[Signal]
    advice_keys: list[str]

    def to_dict(self, lang: str = "zh") -> dict:
        lang = normalize_lang(lang)
        return {
            "score": self.score,
            "level": self.level,
            "level_label": t(lang, self.level),
            "scam_type": self.scam_type,
            "scam_type_label": t(lang, f"type_{self.scam_type}"),
            "signals": [
                {"category": s.category, "label": t(lang, f"signal_{s.category}"),
                 "weight": s.weight, "matches": s.matches}
                for s in self.signals
            ],
            "advice": [t(lang, f"advice_{k}") for k in self.advice_keys],
            "parents_tip": t(lang, "parents_tip"),
            "disclaimer": t(lang, "disclaimer"),
        }

def _level(score: int) -> str:
    return "critical" if score >= 60 else "high" if score >= 35 else "medium" if score >= 15 else "low"

def analyze(text: str) -> Result:
    text = (text or "").strip()
    if not text:
        return Result(0, "low", "unknown", [], ["verify", "tell_family"])
    signals: list[Signal] = []
    cats: set[str] = set()
    score = 0
    for rule, pats in COMPILED:
        matches: list[str] = []
        for p in pats:
            for m in p.finditer(text):
                snippet = m.group(0).strip()
                if snippet and snippet not in matches:
                    matches.append(snippet[:60])
                if len(matches) >= 4:
                    break
        if matches:
            # diminishing returns for repeated hits in same category
            extra = min(6, 2 * (len(matches) - 1))
            w = rule.weight + extra
            signals.append(Signal(rule.category, w, matches))
            cats.add(rule.category)
            score += w
    # Combination bonuses: classic scam scripts combine several levers.
    combos = [
        ({"impersonation", "transfer"}, 10),
        ({"urgency", "transfer"}, 8),
        ({"secrecy", "transfer"}, 8),
        ({"deepfake", "transfer"}, 10),
        ({"emergency", "transfer"}, 8),
        ({"verification_code", "phishing"}, 8),
        ({"threat", "account_freeze"}, 8),
        ({"remote_control", "transfer"}, 8),
    ]
    for needed, bonus in combos:
        if needed <= cats:
            score += bonus
    # Shouting / pressure formatting (weak signal, capped)
    if text.count("!") + text.count("！") >= 3:
        score += 3
    score = max(0, min(100, score))
    signals.sort(key=lambda s: -s.weight)

    # Scam type heuristic (most specific first)
    if "investment" in cats:
        scam_type = "investment"
    elif "deepfake" in cats and ("impersonation" in cats or "transfer" in cats):
        scam_type = "deepfake"
    elif "impersonation" in cats and ("threat" in cats or "account_freeze" in cats or "remote_control" in cats):
        scam_type = "official_impersonation"
    elif "verification_code" in cats or "phishing" in cats:
        scam_type = "phishing"
    elif "impersonation" in cats or "emergency" in cats:
        scam_type = "family_impersonation"
    elif cats:
        scam_type = "generic"
    else:
        scam_type = "unknown"

    advice: list[str] = []
    def add(k: str):
        if k not in advice:
            advice.append(k)
    if score >= 15:
        add("stop"); add("verify"); add("tell_family")
    if "verification_code" in cats or "personal_info" in cats:
        add("never_code")
    if "transfer" in cats or "unusual_payment" in cats:
        add("never_transfer")
    if "deepfake" in cats or scam_type in ("family_impersonation", "deepfake"):
        add("safe_word")
    if cats & {"phishing", "remote_control", "unusual_payment"}:
        add("dont_click")
    if score >= 35:
        add("report")
    if score < 15:
        add("verify"); add("tell_family")
    return Result(score, _level(score), scam_type, signals, advice)

def format_result(result: Result, lang: str = "zh", for_parents: bool = False) -> str:
    lang = normalize_lang(lang)
    d = result.to_dict(lang)
    icon = {"low": "🟢", "medium": "🟡", "high": "🟠", "critical": "🔴"}[result.level]
    lines = [
        f"🛡️ {t(lang,'title')}",
        f"{icon} {t(lang,'level')}: {d['level_label']}  |  {t(lang,'score')}: {result.score}/100",
        f"{t(lang,'scam_type')}: {d['scam_type_label']}",
        "",
        f"⚠️ {t(lang,'signals')}:",
    ]
    if result.signals:
        for s in d["signals"]:
            lines.append(f"  - {s['label']} (+{s['weight']})  [{', '.join(s['matches'])}]")
    else:
        lines.append(f"  - {t(lang,'no_signals')}")
    lines += ["", f"✅ {t(lang,'advice')}:"]
    lines += [f"  {i}. {a}" for i, a in enumerate(d["advice"], 1)]
    if for_parents or result.level in ("high", "critical"):
        lines += ["", f"👨‍👩‍👧 {d['parents_tip']}"]
    lines += ["", d["disclaimer"]]
    return "\n".join(lines)
