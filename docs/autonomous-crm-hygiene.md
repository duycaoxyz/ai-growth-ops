# Autonomous CRM Hygiene (`pipeline-nag` Pattern)

Using scheduled oneshot coding agents to keep deal pipelines clean without nagging founders to fill out forms.

## Architecture

1. **Systemd timer (every 6 hours):** Triggers a bounded oneshot coding-agent run against the local CRM database (`SQLite` or `Notion` API) and recent call/chat digests.
2. **Read-only audit rules:** The agent checks for:
   - Active opportunities with no recorded touchpoint in 7+ days.
   - Overdue tasks or invoices past due date.
   - Stage mismatches (for example, a proposal sent in email while the CRM still lists `discovery`).
3. **Structured output:** Emits a short, scannable digest of only actionable exceptions (silence when clean) to the team channel.

## Guardrails

- **No silent mutations:** The audit agent flags discrepancies and drafts follow-ups, but never sends external emails or messages without human approval.
- **No unsolicited status essays:** Output stays under 6 lines per run, ordered by deal priority and days overdue.
- **Audit trail:** Every oneshot transcript is archived locally rather than deleted so any flagged anomaly can be traced back to its exact source row.
