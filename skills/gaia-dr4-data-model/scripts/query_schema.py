#!/usr/bin/env python3
"""Look up tables, columns, units and flags in the Gaia DR4 draft index."""

import argparse
import json
from pathlib import Path


INDEX = Path(__file__).resolve().parents[1] / "references" / "schema_index.json"


def list_tables(tables):
    for name, table in tables.items():
        print(f"{name}\t{table['access']}\t§{table['section']}\tp. {table['page']}\t{table['chapter']}")


def show_column(table_name, table, field):
    page = field["page"]
    end_page = field["end_page"]
    pages = f"p. {page}" if page == end_page else f"pp. {page}–{end_page}"
    print(f"{table_name}.{field['name']} | {table['access']} | §{table['section']}, PDF {pages}")
    print(f"Type: {field['type'] or 'unspecified in the parsed draft heading'}")
    print(f"Unit: {field['unit'] if field['unit'] is not None else 'unspecified in the draft heading'}")
    if field["dimension"]:
        print(f"Quantity: {field['dimension']}")
    print(f"Label: {field['label']}")
    checks = sorted(set(field.get("math_pages", ())) | set(field.get("encoding_pages", ())))
    if checks:
        print("Check equations, glyphs, or layout against PDF pp. " + ", ".join(map(str, checks)) + ".")
    if field["description"]:
        print(f"\nSource text (PDF reading order)\n{field['description']}")
    else:
        print("The draft supplies the heading only.")


def show_table(name, table):
    print(f"{name} | {table['access']} | §{table['section']}, PDF pp. {table['page']}–{table['end_page']}")
    print(table["summary"])
    print(f"\n{len(table['columns'])} columns")
    for field in table["columns"]:
        unit = field["unit"] if field["unit"] is not None else "—"
        print(f"{field['name']}\t{field['type'] or '—'}\t{unit}\tp. {field['page']}\t{field['label']}")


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
            elif term in " ".join(field["description"].split()).casefold():
                rank = 3
            else:
                continue
            matches.append((rank, name, table, field))
    matches.sort(key=lambda match: match[0])
    for _, name, table, field in matches[:limit]:
        location = f"{table['access']}, §{table['section']}"
        if field is not None:
            print(f"{name}.{field['name']}\t{location}, p. {field['page']}\t{field['label']}")
        else:
            print(f"{name}\t{location}, p. {table['page']}\t{table['summary']}")
    if len(matches) > limit:
        print(f"Showing {limit} of {len(matches)} matches. Increase --limit to see more.")
    return bool(matches)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list-tables", action="store_true")
    mode.add_argument("--table", metavar="TABLE", help="Print the exact draft table or product")
    mode.add_argument("--search", metavar="TEXT", help="Search names, labels, and source descriptions")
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
            parser.exit(1, f"No match in the draft index for {args.search!r}.\n")
        return
    name = args.table.strip().casefold()
    if name not in tables:
        parser.exit(1, f"Unknown draft table {args.table!r}. Use --list-tables or --search.\n")
    table = tables[name]
    if args.column is None:
        show_table(name, table)
        return
    column = args.column.strip().casefold()
    for field in table["columns"]:
        if field["name"].casefold() == column:
            show_column(name, table, field)
            return
    parser.exit(1, f"Unknown draft column {name}.{args.column}. Use --table {name} to list its fields.\n")


if __name__ == "__main__":
    main()
