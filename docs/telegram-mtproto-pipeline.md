# Telegram MTProto Pipeline and Deck-View Joins

How to turn unstructured Telegram DMs, group chats, and deck analytics into an accurate live sales pipeline.

## The core problem: relationship inventories are not pipelines

Joining a CRM's Telegram folder list (169 chats) against a deck-analytics export (327 viewers) tells you who you have *met*, not where a deal actually stands. In one production audit, 70 organizations appeared in both datasets, yet reading actual message content revealed only 18 live conversations and 27 rooms where the counterparty spoke last and never received a reply.

## Five-state room classifier

Read the last N messages of every tracked room via a read-only MTProto user client (Telethon or GramJS) and classify each room deterministically before invoking an LLM:

1. **Live:** Counterparty posted within the last 45 days.
2. **Ball with us:** Counterparty sent the last message; highest-priority follow-up queue.
3. **Cold:** Our side sent the last message with no reply for 45+ days.
4. **Never replied:** Outbound sent, zero inbound messages.
5. **Empty:** Group created with no messages.

## Twice-daily partner swarm sync

For large distribution pipelines (2,500+ organizations, 240+ active rooms):
- Pull recent room deltas in deterministic code.
- Fan out bounded summarization workers (cheap model, strict JSON schema) to extract stage changes, blockers, and next actions.
- Write verified stage transitions back to the Notion Partner CRM, logging every change with timestamp and source room.

## Multi-source enrichment

Before outreach or calls, enrich accounts across three complementary sources:
- **Neural web search (schema-enforced JSON):** Recent funding rounds and announcements, flagging weak aggregator URLs.
- **Sector data APIs:** Structured funding/asset metrics where entitled.
- **Live X search:** Announcement posts that never become press articles.
- **Self-hosted SearXNG + Crawl4AI:** Zero-cost homepage and social-handle resolution with strict company-name match gating.
