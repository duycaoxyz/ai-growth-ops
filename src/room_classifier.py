"""Deterministic + LLM-assisted chat room classifier for high-volume messaging ops."""
from __future__ import annotations

import dataclasses
import re
from typing import Iterable

PARTNER_KEYWORDS = re.compile(r"\b(integrat|sdk|api|partner|co-market|listing|liquidity|pilot|mou)\b", re.I)
INVESTOR_KEYWORDS = re.compile(r"\b(pre-seed|seed|deck|docsend|round|valuation|term sheet|diligence|cap table)\b", re.I)
URGENT_KEYWORDS = re.compile(r"\b(blocked|urgent|down|outage|asap|invoice|deadline|eod)\b", re.I)


@dataclasses.dataclass(frozen=True)
class RoomMessage:
    room_id: str
    room_title: str
    sender: str
    text: str
    hours_since_reply: float


@dataclasses.dataclass(frozen=True)
class RoomClassification:
    room_id: str
    category: str       # "investor" | "partner" | "community"
    needs_reply: bool
    priority: str       # "high" | "normal" | "low"
    reasons: list[str]


def classify_room(messages: Iterable[RoomMessage], stale_hours: float = 24.0) -> list[RoomClassification]:
    results: list[RoomClassification] = []
    for m in messages:
        reasons: list[str] = []
        if INVESTOR_KEYWORDS.search(m.text):
            category = "investor"
            reasons.append("investor_signal")
        elif PARTNER_KEYWORDS.search(m.text):
            category = "partner"
            reasons.append("partner_signal")
        else:
            category = "community"

        needs_reply = m.hours_since_reply >= stale_hours or bool(URGENT_KEYWORDS.search(m.text))
        if URGENT_KEYWORDS.search(m.text):
            priority = "high"
            reasons.append("urgent_keyword")
        elif category in ("investor", "partner") and needs_reply:
            priority = "high"
            reasons.append("stale_commercial_thread")
        elif needs_reply:
            priority = "normal"
            reasons.append("stale_thread")
        else:
            priority = "low"

        results.append(
            RoomClassification(
                room_id=m.room_id,
                category=category,
                needs_reply=needs_reply,
                priority=priority,
                reasons=reasons,
            )
        )
    return results
