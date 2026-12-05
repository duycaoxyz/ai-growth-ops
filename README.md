# AI Growth Ops

Anonymised architecture and operational patterns for AI-driven revenue systems: Telegram MTProto room classification, DocSend/CRM joins, X browser-agent cohorts, Notion and AFFiNE agent synchronization, and autonomous CRM hygiene.

## Why these patterns exist

Most CRMs decay within weeks because founders and account leads live in Telegram, email, calls, and X rather than CRM forms. These patterns invert the workflow: read the live communication channels automatically, classify real conversation state, and push structured updates back into Notion, AFFiNE, or SQLite.

## Modules

| Guide | What it covers | Production scale |
|---|---|---|
| [Telegram MTProto Pipeline](docs/telegram-mtproto-pipeline.md) | Reading real chat history, classifying room state, joining against deck-view analytics | 173 investor rooms joined with 327 deck viewers; 2,536 partners tracked |
| [X and Outbound Cohorts](docs/x-and-outbound-cohorts.md) | Browser-agent X cohorts, deck-engagement email nudges, warm referrer mapping | Daily 25-email batches; 41 mapped warm referrer threads |
| [Notion and AFFiNE Agent Sync](docs/notion-and-affine-agent-sync.md) | Single-source-of-truth workspaces, 15-min read-only session maps, direct CRDT writes | 60+ concurrent initiatives synced across humans and agents |
| [Autonomous CRM Hygiene](docs/autonomous-crm-hygiene.md) | Scheduled 6-hourly oneshot agents auditing stale deals and overdue follow-ups | Continuous automated triage with zero manual form entry |

## Related repos

- [sovereign-ai-stack](https://github.com/duycaoxyz/sovereign-ai-stack): Local GPU serving, Hermes + Telegram gateway, and remote MCP server.
- [ai-deployment-playbook](https://github.com/duycaoxyz/ai-deployment-playbook): Hybrid RAG, multi-agent workflow, and QA standards.
- [ai-video-pipeline](https://github.com/duycaoxyz/ai-video-pipeline): Local 4K launch film pipeline.
