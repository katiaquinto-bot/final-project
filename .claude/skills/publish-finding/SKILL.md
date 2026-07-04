---
name: publish-finding
description: Publishes one completed finding to the Notion Findings Tracker database and creates a Notion page for it
---

Publishes one completed finding to the Notion **Findings Tracker** database
via the Notion **REST API** (the Notion MCP server tools are not reliably
exposed to the session, so we call the API directly with a stdlib Python
script — no pip dependencies).

## Input

A completed finding with:
- **number** — finding number (integer)
- **title** — short title
- **key statistic** — the headline stat (e.g. "34% del ingreso mensual")
- **scope** — country name, or "Muestra completa" for the full sample
- **priority** — one of `Alta` / `Media` / `Baja`
- **interpretation** — the 3-sentence policy interpretation (see `/interpret`)
- **next steps** — the programme recommendation ("Próximos pasos")

## How to publish

Requires `NOTION_TOKEN` in the environment (already set on this machine).
Run the helper script from the project root:

```
python .claude/skills/publish-finding/publish_finding.py \
  --number 3 \
  --title "Carga de vivienda en Chile" \
  --key-stat "34% del ingreso mensual" \
  --scope "Chile" \
  --priority Alta \
  --interpretation "Oración 1. Oración 2. Oración 3." \
  --next-steps "Recomendación de programa."
```

On Windows PowerShell, use backtick line continuations (or put it on one line).
Add `--dry-run` to print the payload without creating anything.

The script creates one database entry (which is itself the Notion page) with:
- Properties: ` Título` (title — note the leading space in the DB), `Estadística
  Clave`, `Alcance`, `Prioridad` (all rich_text), and `Publicado` (checkbox, set
  to true).
- Page body: a callout with the key statistic at the top (📊), the 3-sentence
  interpretation, a `Próximos pasos` heading, and the recommendation.

On success it prints `PUBLISHED:`, `PAGE_ID:`, and the page `URL:`. Report the
URL back. On failure it prints `PUBLISH FAILED:` with the Notion error body and
exits non-zero.

## Notes / gotchas (why it's built this way)

- The DB title property name has a **leading space** (` Título`) and `Prioridad`
  is **rich_text**, not a select — the script already matches these exactly.
- The script is invoked with the system `python` and uses only the standard
  library (`urllib`, `json`), so it does not depend on the analysis venv.
- Accents/emoji are sent as UTF-8 (`json.dumps(..., ensure_ascii=False)` →
  encoded to bytes), verified round-trip against Notion.
- "Delete" in Notion = archive (`PATCH {"archived": true}`); pages are
  recoverable from trash.
