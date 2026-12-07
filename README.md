# AI Growth Ops

Autonomous CRM hygiene, chat-room triage, deck-engagement joins, and cross-workspace agent synchronization patterns.

## Runnable Python Modules

- [`src/room_classifier.py`](src/room_classifier.py) — Commercial signal and stale-thread triage classifier (`investor` / `partner` / `community`, priority scoring, urgent keyword detection).
- [`src/docsend_crm_joiner.py`](src/docsend_crm_joiner.py) — Concatenated deck-export parser (`HH:MM:SS` + visit count) and multi-source CRM engagement joiner.
- [`tests/test_growth_ops.py`](tests/test_growth_ops.py) — Unit tests for parser, joiner, and classifier.

```bash
PYTHONPATH=src python3 -m unittest -v tests/test_growth_ops.py
```

## Architecture Docs

- [Telegram MTProto Pipeline](docs/telegram-mtproto-pipeline.md)
- [Autonomous CRM Hygiene](docs/autonomous-crm-hygiene.md)
- [Notion & AFFiNE Agent Sync](docs/notion-and-affine-agent-sync.md)
- [Outbound & Social Cohorts](docs/x-and-outbound-cohorts.md)
