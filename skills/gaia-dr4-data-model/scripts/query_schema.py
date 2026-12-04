#!/usr/bin/env python3
"""Look up tables, columns, units, flags, and TAP metadata in the Gaia DR4 release 1.0 index."""

import argparse
import json
import re
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
INDEX = SKILL_DIR / "references" / "schema_index.json"
ERRATA = SKILL_DIR / "references" / "release_errata.md"


def load_errata_lines():
    try:
        return ERRATA.read_text(encoding="utf-8").splitlines(), False
    except OSError:
        return [], True


def has_token(line, token):
    return re.search(rf"(?<![A-Za-z0-9_]){re.escape(token)}(?![A-Za-z0-9_])", line) is not None


def has_column_ref(line, table_name, col_name):
    if has_token(line, f"{table_name}.{col_name}"):
        return True
    for match in re.finditer(rf"(?<![A-Za-z0-9_]){re.escape(table_name)}\.\{{([^}}]+)\}}", line):
        members = [m.strip() for m in match.group(1).split(",")]
        if col_name in members:
            return True
    for match in re.finditer(rf"(?<![A-Za-z0-9_]){re.escape(table_name)}\.\*([A-Za-z0-9_]+)", line):
        if col_name.endswith(match.group(1)):
            return True
    return False


def summarize_errata_line(line):
    stripped = line.strip()
    if stripped.startswith("|"):
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) >= 3:
            summary = f"{cells[0]}: {cells[2]}"
            return summary if len(summary) <= 120 else f"{summary[:117]}..."
        return stripped if len(stripped) <= 120 else f"{stripped[:117]}..."
    text = stripped.lstrip("- ").strip()
    if re.search(r"`#[A-Za-z][A-Za-z0-9_]+`", text):
        head = text.split(":", 1)[0].replace("**", "").strip()
        return head if len(head) <= 100 else f"{head[:97]}..."
    return text if len(text) <= 120 else f"{text[:117]}..."


def find_errata_hints(table_name, col_name=None, parent_table=None):
    lines, missing = load_errata_lines()
    if missing:
        return [], True
    direct_col = []
    parent_col = []
    table_hits = []
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or stripped.startswith("|---"):
            continue
        if col_name and has_column_ref(stripped, table_name, col_name):
            direct_col.append(summarize_errata_line(stripped))
        elif col_name and parent_table and parent_table != table_name and has_column_ref(stripped, parent_table, col_name):
            parent_col.append(f"{summarize_errata_line(stripped)} [via parent `{parent_table}`]")
        elif has_token(stripped, table_name):
            table_hits.append(summarize_errata_line(stripped))
    if col_name:
        exact = direct_col + parent_col
        if exact:
            return exact[:3], False
        if table_hits:
            return [f"Table-level notices reference `{table_name}` ({len(table_hits)} match(es))."], False
        return [], False
    return table_hits[:3], False


def list_tables(tables):
    for name, table in tables.items():
        cols = len(table["columns"])
        print(f"{name}\t{table['access']}\t§{table['section']}\t{cols} cols\t{table['chapter']}")


def show_column(table_name, table, field, tables=None):
    parent = table.get("columns_defined_by")
    url = (tables[parent].get("url") if (parent and tables and parent in tables) else None) or table.get("url")
    anchor = field.get("anchor")
    doc_ref = f"{url}#{anchor}" if (url and anchor) else (url or "")
    print(f"{table_name}.{field['name']} | {table['access']} | §{table['section']}")
    if doc_ref:
        print(f"Doc: {doc_ref}")
    if parent:
        print(f"Schema inherited from: {parent}")
    print(f"Type: {field['type'] or 'unspecified in published heading'}")
    print(f"Unit: {field['unit'] if field['unit'] is not None else 'unspecified in published heading'}")
    if field.get("dimension"):
        print(f"Quantity: {field['dimension']}")
    print(f"Label: {field['label']}")
    tap = (table.get("tap_columns") or {}).get(field["name"])
    if tap:
        tap_parts = [f"datatype={tap.get('datatype') or '—'}"]
        if tap.get("unit"):
            tap_parts.append(f"unit={tap['unit']}")
        if tap.get("arraysize"):
            tap_parts.append(f"arraysize={tap['arraysize']}")
        if tap.get("ucd"):
            tap_parts.append(f"ucd={tap['ucd']}")
        print("TAP metadata: " + " | ".join(tap_parts))
    if field.get("description"):
        print(f"\nDescription (GDR4 release 1.0)\n{field['description']}")
    else:
        print("Published documentation supplies the heading only.")
    hints, missing_errata = find_errata_hints(table_name, field["name"], parent_table=parent)
    if missing_errata:
        print("\nNote: references/release_errata.md not found; errata hints skipped.")
    elif hints:
        print("\nErrata hint (check references/release_errata.md):")
        for hint in hints:
            print(f"  - {hint}")


def show_table(name, table):
    print(f"{name} | {table['access']} | §{table['section']}")
    if table.get("url"):
        print(f"Doc: {table['url']}")
    if table.get("columns_defined_by"):
        print(f"Columns defined by: {table['columns_defined_by']}")
    print(table["summary"])
    hints, missing_errata = find_errata_hints(name)
    if missing_errata:
        print("Note: references/release_errata.md not found; errata hints skipped.")
    elif hints:
        print(f"Errata hint: {len(hints)}+ notice(s) reference `{name}` — check references/release_errata.md")
    print(f"\n{len(table['columns'])} columns")
    for field in table["columns"]:
        unit = field["unit"] if field["unit"] is not None else "—"
        print(f"{field['name']}\t{field['type'] or '—'}\t{unit}\t{field['label']}")


def search(tables, term, limit):
    term = term.casefold()
    matches = []
    for name, table in tables.items():
        if term in name.casefold() or term in table["summary"].casefold():
            matches.append((0 if term == name.casefold() else 2, name, table, None))
        for field in table["columns"]:
            identifier = field["name"].casefold()
            qualified = f"{name}.{identifier}".casefold()
            if term in (identifier, qualified):
                rank = 0
            elif term in identifier or term in field["label"].casefold():
                rank = 1
            elif term in " ".join(field.get("description", "").split()).casefold():
                rank = 3
            else:
                continue
            matches.append((rank, name, table, field))
    matches.sort(key=lambda match: match[0])
    for _, name, table, field in matches[:limit]:
        location = f"{table['access']}, §{table['section']}"
        if field is not None:
            print(f"{name}.{field['name']}\t{location}\t{field['label']}")
        else:
            print(f"{name}\t{location}\t{table['summary']}")
    if len(matches) > limit:
        print(f"Showing {limit} of {len(matches)} matches. Increase --limit to see more.")
    return bool(matches)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list-tables", action="store_true")
    mode.add_argument("--table", metavar="TABLE", help="Print the exact published table or DataLink product")
    mode.add_argument("--search", metavar="TEXT", help="Search names, labels, and descriptions")
    parser.add_argument("--column", metavar="COLUMN", help="Show an exact column in --table")
    parser.add_argument("--limit", type=int, default=30, help="Maximum --search matches (default 30)")
    args = parser.parse_args()
    if args.column is not None and args.table is None:
        parser.error("--column requires --table")
    if not args.list_tables and args.table is None and args.search is None:
        parser.error("provide --list-tables, --table, or --search")
    if args.limit < 1:
        parser.error("--limit must be positive")
    if args.search is not None and not args.search.strip():
        parser.error("--search requires nonempty text")
    try:
        tables = json.loads(INDEX.read_text(encoding="utf-8"))["tables"]
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, f"Could not load the Gaia DR4 index: {error}\n")
    if args.list_tables:
        list_tables(tables)
        return
    if args.search is not None:
        if not search(tables, args.search.strip(), args.limit):
            parser.exit(1, f"No match in the DR4 release 1.0 index for {args.search!r}.\n")
        return
    name = args.table.strip().casefold()
    if name not in tables:
        parser.exit(1, f"Unknown DR4 release 1.0 table {args.table!r}. Use --list-tables or --search.\n")
    table = tables[name]
    if args.column is None:
        show_table(name, table)
        return
    column = args.column.strip().casefold()
    for field in table["columns"]:
        if field["name"].casefold() == column:
            show_column(name, table, field, tables)
            return
    parser.exit(1, f"Unknown DR4 column {name}.{args.column}. Use --table {name} to list its fields.\n")


if __name__ == "__main__":
    main()
