#!/usr/bin/env python3
"""Publish one finding to the Notion "Findings Tracker" database via the REST API.

Creates a database entry (page) whose body holds the interpretation, a key-stat
callout, and a "Próximos pasos" section, then prints the created page URL.

Uses only the Python standard library (no pip deps). Requires NOTION_TOKEN in
the environment.

Example:
    python publish_finding.py \
        --number 3 --title "Carga de vivienda en Chile" \
        --key-stat "34% del ingreso mensual" --scope "Chile" --priority Alta \
        --interpretation "Oración 1. Oración 2. Oración 3." \
        --next-steps "Recomendación de programa."
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

DATABASE_ID = "39328890-5917-8018-be8e-dd5ceff8b43b"  # Findings Tracker
NOTION_VERSION = "2022-06-28"

# Exact DB property names (note the leading space in the title property).
PROP_TITLE = " Título"
PROP_KEYSTAT = "Estadística Clave"
PROP_SCOPE = "Alcance"
PROP_PRIORITY = "Prioridad"
PROP_PUBLISHED = "Publicado"


def rich_text(text):
    return [{"type": "text", "text": {"content": text}}]


def build_payload(args):
    title_text = f"{args.number}. {args.title}"
    return {
        "parent": {"database_id": DATABASE_ID},
        "properties": {
            PROP_TITLE: {"title": rich_text(title_text)},
            PROP_KEYSTAT: {"rich_text": rich_text(args.key_stat)},
            PROP_SCOPE: {"rich_text": rich_text(args.scope)},
            PROP_PRIORITY: {"rich_text": rich_text(args.priority)},
            PROP_PUBLISHED: {"checkbox": True},
        },
        "children": [
            {
                "object": "block",
                "type": "callout",
                "callout": {
                    "rich_text": rich_text(args.key_stat),
                    "icon": {"type": "emoji", "emoji": "📊"},
                },
            },
            {
                "object": "block",
                "type": "paragraph",
                "paragraph": {"rich_text": rich_text(args.interpretation)},
            },
            {
                "object": "block",
                "type": "heading_2",
                "heading_2": {"rich_text": rich_text("Próximos pasos")},
            },
            {
                "object": "block",
                "type": "paragraph",
                "paragraph": {"rich_text": rich_text(args.next_steps)},
            },
        ],
    }


def main():
    p = argparse.ArgumentParser(description="Publish a finding to Notion Findings Tracker.")
    p.add_argument("--number", type=int, required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--key-stat", required=True)
    p.add_argument("--scope", required=True)
    p.add_argument("--priority", required=True, choices=["Alta", "Media", "Baja"])
    p.add_argument("--interpretation", required=True)
    p.add_argument("--next-steps", required=True)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    token = os.environ.get("NOTION_TOKEN")
    if not token:
        print("NOTION_TOKEN not set in environment.", file=sys.stderr)
        sys.exit(1)

    payload = build_payload(args)
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")

    if args.dry_run:
        print("DRY RUN - payload that would be POSTed to /v1/pages:")
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    req = urllib.request.Request(
        "https://api.notion.com/v1/pages",
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req) as resp:
            page = json.load(resp)
        print("PUBLISHED: " + f"{args.number}. {args.title}")
        print("PAGE_ID: " + page.get("id", ""))
        print("URL: " + page.get("url", ""))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        print(f"PUBLISH FAILED: HTTP {e.code}", file=sys.stderr)
        print(detail, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
