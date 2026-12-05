# Notion and AFFiNE Agent Synchronization

How to keep humans and multiple AI coding agents aligned on one source of truth without duplicate copies drifting out of sync.

## The three homes of an artifact

Every piece of work has exactly one editable home at a time:

| Home | Best for | Edited by |
|---|---|---|
| Git-backed Markdown (Notebook) | Technical plans, briefs, runbooks, code-adjacent docs | Agents and one human at a time |
| Collaboration workspace (Notion or self-hosted AFFiNE) | Multi-person co-editing, CRMs, whiteboards, live databases | Humans live; agents append or update via API/CRDT |
| Generated HTML | Finished one-pagers, dashboards, decks | Rebuilt from source only, never hand-edited |

## 15-minute read-only Session Map export

When running dozens of parallel initiatives across humans and coding agents:
- Keep the canonical `Session Map` and `Initiatives` tables in Notion or AFFiNE so humans can edit them in a browser.
- Run a 15-minute cron that exports them to a read-only (`0444`) local `session-map.md` file on the workstation.
- Every agent session reads `session-map.md` on boot so it immediately knows active initiatives, working folders, and ownership without polling APIs.

## Direct AFFiNE CRDT CLI (`affine-doc` pattern)

Self-hosted AFFiNE stores documents as CRDT blobs in Postgres rather than files on disk. To give agents reliable, login-free access:
- Mount AFFiNE behind the primary portal login using a lightweight SSO sidecar (`affine-sso`) so humans never see a second login form.
- Give agents a direct Postgres CRDT CLI (`list`, `read`, `create`, `append`, `edit`) that merges updates cleanly without overwriting human edits.
- Enforce a mandatory daily `pg_dump` before the first write each day; if the backup fails, the write aborts.
- When moving a Markdown file into AFFiNE, stamp line 1 of the frozen file with `> **SUPERSEDED <date>** IN AFFINE` so local RAG indexes rank down the frozen copy automatically.
