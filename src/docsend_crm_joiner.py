"""Multi-source CRM joiner: normalizes deck-viewer analytics and chat contacts into one engagement score."""
from __future__ import annotations

import dataclasses
import re

CONCAT_DURATION_RE = re.compile(r"^(\d{2}:\d{2}:\d{2})(\d+)$")


@dataclasses.dataclass(frozen=True)
class DeckVisit:
    email: str
    org: str
    duration_seconds: int
    visits: int


@dataclasses.dataclass(frozen=True)
class JoinedContact:
    org: str
    email: str
    chat_room_id: str | None
    duration_seconds: int
    visits: int
    engagement_score: float


def parse_concatenated_duration(raw: str) -> tuple[int, int]:
    """Parse deck exports where HH:MM:SS and visit count are concatenated (e.g. '04:35:42136')."""
    m = CONCAT_DURATION_RE.match(raw.strip())
    if not m:
        raise ValueError(f"Unexpected duration format: {raw!r}")
    hh, mm, ss = (int(x) for x in m.group(1).split(":"))
    return hh * 3600 + mm * 60 + ss, int(m.group(2))


def join_deck_and_chat(
    visits: list[DeckVisit],
    org_to_room: dict[str, str],
) -> list[JoinedContact]:
    joined: list[JoinedContact] = []
    for v in visits:
        key = v.org.strip().lower()
        room = org_to_room.get(key)
        # Weighted engagement: minutes on deck + 5x visit frequency + active chat bonus
        score = round((v.duration_seconds / 60.0) + (v.visits * 5.0) + (15.0 if room else 0.0), 2)
        joined.append(
            JoinedContact(
                org=v.org,
                email=v.email,
                chat_room_id=room,
                duration_seconds=v.duration_seconds,
                visits=v.visits,
                engagement_score=score,
            )
        )
    joined.sort(key=lambda c: c.engagement_score, reverse=True)
    return joined
