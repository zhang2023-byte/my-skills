#!/usr/bin/env python3
"""Build and audit the local Gaia DR4 draft PDF index (requires PyMuPDF)."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

import pymupdf


TABLE = re.compile(r"([a-z][a-z0-9_]*) \[(TAP|DataLink)\]")
FIELD = re.compile(r"([A-Za-z][A-Za-z0-9_]*)\s*:\s*(.*)")
SECTION = re.compile(r"(\d+)\.(\d+)")
METADATA = re.compile(
    r"\(\s*((?:boolean|byte|short|int|integer|long|float|double|string|char)"
    r"(?:\s*\[[^\]\n]*\])*\s*(?:array|matrix)?)\s*(?:,\s*(.+?))?\s*\)\s*$",
    re.IGNORECASE,
)
TOC_ENTRY = re.compile(r"^(\d+\.\d+)\s+([a-z][a-z0-9_]*)\b")
DOT_PAGE = re.compile(r"(?:\s\.\s|^\s*\.)[^\d]*(\d+)\s*$")
LAYOUT_FONTS = {"txex", "rtxex", "txsyc"}
REPLACEMENT = re.compile(r"[\ufffd\ue000-\uf8ff\x00-\x08\x0b\x0c\x0e-\x1f]")
COLUMN_LABEL = "Columns description:"


def read_blocks(page):
    # LaTeX can place a long identifier beyond the physical right page edge.
    # Keep the embedded glyphs and record affected entries for QA.
    flags = pymupdf.TEXTFLAGS_TEXT
    flags &= ~(pymupdf.TEXT_MEDIABOX_CLIP | pymupdf.TEXT_USE_CID_FOR_UNKNOWN_UNICODE)
    for block in page.get_text("dict", flags=flags, clip=pymupdf.INFINITE_RECT())["blocks"]:
        lines = []
        for line in block["lines"]:
            spans = line["spans"]
            first = spans[0]
            if not 110 < line["bbox"][1] < 790 or first["size"] >= 100:
                continue
            text = "".join(span["text"] for span in spans).strip()
            if text:
                lines.append({
                    "text": text,
                    "font": first["font"],
                    "size": first["size"],
                    "x": line["bbox"][0],
                    "y": line["bbox"][1],
                    "right": line["bbox"][2],
                    "math": any(span["font"] in LAYOUT_FONTS for span in spans),
                    "small_math": any(span["size"] < 10 for span in spans)
                    and any(span["font"].startswith(("rtx", "txs")) for span in spans),
                })
        if lines:
            yield lines


def printed_contents(document, first_section_page):
    entries = []
    pending = None
    for page in range(2, first_section_page - 1):
        for lines in read_blocks(document[page]):
            for line in lines:
                text = line["text"]
                entry = TOC_ENTRY.match(text)
                if entry:
                    if pending:
                        raise ValueError(f"Missing printed page for {pending}")
                    pending = entry.groups()
                if pending is None:
                    continue
                printed_page = DOT_PAGE.search(text)
                if printed_page:
                    entries.append((*pending, int(printed_page[1])))
                    pending = None
                elif text.isdigit():
                    entries.append((*pending, int(text)))
                    pending = None
    if pending:
        raise ValueError(f"Missing printed page for {pending}")
    return entries


def header_text(lines):
    return " ".join(line["text"] for line in lines)


def join_wrapped_tokens(text, tokens):
    # The PDF wraps quantity names mid-word even on a single heading block.
    for name in tokens:
        letters = r"(?:- )?".join(map(re.escape, name))
        pattern = r"(?<![A-Za-z])(?=[A-Za-z]+- )" + letters + r"(?![A-Za-z])"
        text = re.sub(pattern, lambda match: match[0].replace("- ", ""), text, flags=re.IGNORECASE)
    return text



def save_field(header, page_number):
    name, caption = FIELD.fullmatch(header).groups()
    normalized_caption = join_wrapped_tokens(caption, ("array", "double"))
    metadata = METADATA.search(normalized_caption)
    if metadata:
        label = normalized_caption[:metadata.start()].strip()
        data_type = re.sub(r"\s*\[\s*\]", "[]", metadata[1].strip())
        quantity_unit = metadata[2]
    else:
        label, data_type, quantity_unit = caption, None, None
    dimension = unit = None
    if quantity_unit:
        normalized_unit = join_wrapped_tokens(quantity_unit, (
            "Abundances", "Angle", "Dimensionless", "Distance", "Frequency", "Magnitude",
            "Temperature", "Velocity", "Wavelength", "Density",
        ))
        match = re.fullmatch(r"(.*?)\s*\[(.*)\]\s*", normalized_unit)
        if match:
            dimension = match[1].strip() or None
            unit = match[2].strip()
        else:
            unit = normalized_unit.strip()
    return {
        "name": name, "type": data_type, "unit": unit, "dimension": dimension,
        "quantity_unit_raw": quantity_unit, "label": label, "heading": header,
        "page": page_number, "heading_end_page": page_number, "end_page": page_number, "description": "",
    }


def append_body(entry, lines, page_number, page_width):
    text = "\n".join(line["text"] for line in lines)
    if "columns" in entry and not entry["description"]:
        entry["summary"] = " ".join(text.split())
    entry["description"] += ("\n\n" if entry["description"] else "") + text
    entry["end_page"] = page_number
    for key, flagged in (
        ("encoding_pages", bool(REPLACEMENT.search(text))),
        ("math_pages", any(line["math"] or line["small_math"] for line in lines)),
        ("overfull_pages", any(line["right"] > page_width + 1 for line in lines)),
    ):
        if flagged:
            pages = entry.setdefault(key, [])
            if page_number not in pages:
                pages.append(page_number)


def extract(document):
    outline = document.get_toc()
    chapters = [name.strip() for level, name, _ in outline if level == 1]
    bookmarks = [(name, page) for level, name, page in outline if level == 2]
    contents = printed_contents(document, outline[0][2])
    tables = {}
    table = entry = None
    heading_count = column_markers = 0
    for page in document:
        number = page.number + 1
        if number < outline[0][2]:
            continue
        for block_index, lines in enumerate(read_blocks(page)):
            first = lines[0]
            text, size = first["text"], first["size"]
            if (
                block_index == 0 and entry is not None and "heading" in entry
                and entry["type"] is None and not entry["description"]
                and entry["page"] == number - 1 and 156 < first["y"] < 160
            ):
                candidate = save_field(entry["heading"] + " " + header_text(lines), entry["page"])
                if candidate["type"] is not None and 14 > first["size"] and first["x"] < 75:
                    candidate["heading_end_page"] = candidate["end_page"] = number
                    entry.update(candidate)
                    table["end_page"] = number
                    continue
            if size > 16 and (
                re.fullmatch(r"\d+", text) or text == "References"
            ):
                table = entry = None
                continue
            if 14 < size < 15:
                if SECTION.fullmatch(text):
                    table_heading = TABLE.fullmatch(" ".join(line["text"] for line in lines[1:]))
                    if not table_heading:
                        raise ValueError(f"Missing table title for §{text} on PDF p. {number}")
                    name, access = table_heading.groups()
                    if name in tables:
                        raise ValueError(f"Duplicate table heading {name} on PDF p. {number}")
                    table = tables[name] = {
                        "section": text,
                        "chapter": chapters[int(text.split(".")[0]) - 1],
                        "page": number, "end_page": number, "access": access,
                        "summary": "", "description": "", "columns": [],
                    }
                    entry = table
                    continue
                if first["font"] == "rtxbsc":
                    header = header_text(lines)
                    if not FIELD.fullmatch(header) or table is None or "columns_page" not in table:
                        raise ValueError(f"Unexpected column heading {header!r} on PDF p. {number}")
                    entry = save_field(header, number)
                    table["columns"].append(entry)
                    heading_count += 1
                    table["end_page"] = number
                    continue
            if (
                entry is not None and "heading" in entry and entry["type"] is None
                and not entry["description"] and entry["page"] == number
                and METADATA.fullmatch(header_text(lines))
            ):
                entry.update(save_field(entry["heading"] + " " + header_text(lines), number))
                continue
            if text == COLUMN_LABEL and table is not None:
                table["columns_page"] = number
                column_markers += 1
                entry = None
                continue
            if entry is not None:
                append_body(entry, lines, number, page.rect.width)
                table["end_page"] = number

    return tables, chapters, bookmarks, contents, heading_count, column_markers


def audit(source, tables, chapters, bookmarks, contents, headings, markers, page_count):
    rows = [(table["section"], name, table["page"]) for name, table in tables.items()]
    fields = [(name, field) for name, table in tables.items() for field in table["columns"]]
    total = len(fields)
    missing_metadata = []
    empty = []
    suspicious = []
    duplicates = []
    for name, table in tables.items():
        seen = Counter(field["name"] for field in table["columns"])
        duplicates.extend(f"`{name}.{field}` ({count} headings)" for field, count in seen.items() if count > 1)
    for name, field in fields:
        location = f"`{name}.{field['name']}` (p. {field['page']})"
        if field["type"] is None:
            missing_metadata.append(location + f" — {field['heading']}")
        if not field["description"]:
            empty.append(location)
        if not field["label"]:
            suspicious.append(location + " — missing label")
        if field["description"] and re.search(r"[-\(\[]\s*$", field["description"]):
            suspicious.append(location + " — description ends with punctuation consistent with a possible cutoff")
    no_columns = [f"`{name}`" for name, table in tables.items() if not table["columns"]]
    no_summary = [f"`{name}`" for name, table in tables.items() if not table["summary"]]
    encoding = []
    overfull = []
    math = []
    for name, entry in list(tables.items()) + [(f"{n}.{f['name']}", f) for n, f in fields]:
        for key, collection in (
            ("encoding_pages", encoding), ("overfull_pages", overfull), ("math_pages", math)
        ):
            if key in entry:
                collection.append(f"`{name}` (pp. {', '.join(map(str, entry[key]))})")
    actual_bookmarks = [(name, page) for _, name, page in rows]
    contents_set, bookmarks_set = set(contents), set(bookmarks)
    access = Counter(table["access"] for table in tables.values())
    statement = [
        "# Gaia DR4 draft PDF parse QA", "",
        f"- Source file `{source.name}`, SHA-256 `{hashlib.sha256(source.read_bytes()).hexdigest()}`.",
        f"- {page_count} physical pages, {len(chapters)} chapters, {len(rows)} schema entries "
        f"({access['TAP']} TAP and {access['DataLink']} DataLink).",
        f"- Printed contents entries {len(contents)}. Exact section, name and page matches "
        f"{sum(row in contents_set for row in rows)}/{len(rows)}.",
        f"- PDF outline entries {len(bookmarks)}. Exact name and page matches "
        f"{sum(row in bookmarks_set for row in actual_bookmarks)}/{len(rows)}.",
        f"- Found {markers} column section markers and {headings:,} column headings. "
        f"Retained {total:,} column records.",
        f"- Tables with zero fields {len(no_columns)}. Missing table descriptions {len(no_summary)}.",
        f"- Missing column type/metadata {len(missing_metadata)}. Empty column descriptions {len(empty)}. "
        f"Duplicate headings within one entry {len(duplicates)}.",
        f"- Potential description cutoffs {len(suspicious)}. Replacement/private-use glyph entries "
        f"{len(encoding)}. Overfull text entries recovered from the source layer {len(overfull)}. "
        f"Math-layout candidates {len(math)}.",
    ]
    if actual_bookmarks != bookmarks:
        statement.extend(["", "### Outline differences", ""] + [
            f"- {name}, body p. {actual}; outline p. {expected}."
            for (name, actual), (_, expected) in zip(actual_bookmarks, bookmarks) if actual != expected
        ])
    if rows != contents:
        statement.extend(["", "### Printed contents differences", ""] + [
            f"- §{section} `{name}`, body p. {actual}; printed p. {expected}."
            for (section, name, actual), (_, _, expected) in zip(rows, contents) if actual != expected
        ])
    for title, items in (
        ("Tables with zero fields", no_columns), ("Missing table summaries", no_summary),
        ("Missing metadata", missing_metadata), ("Empty descriptions", empty),
        ("Duplicate headings", duplicates), ("Potential description cutoffs", suspicious),
        ("Replacement or private-use glyphs", encoding), ("Overfull PDF text", overfull),
    ):
        if items:
            statement.extend(["", f"### {title}", ""] + [f"- {item}" for item in items])
    statement.extend([
        "", "Math-layout candidates are discoverable through each entry’s `math_pages`. "
        "Use the cited source page for equations, superscripts, integrals, fractions, or array geometry.",
    ])
    structural_ok = (
        [name for _, name, _ in rows] == [name for name, _ in bookmarks]
        and [(section, name) for section, name, _ in rows] == [(section, name) for section, name, _ in contents]
        and not no_columns and not no_summary and headings == total and markers == len(tables)
    )
    return "\n".join(statement) + "\n", structural_ok


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--index", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    with pymupdf.open(args.pdf) as document:
        tables, chapters, bookmarks, contents, headings, markers = extract(document)
        report, structural_ok = audit(
            args.pdf, tables, chapters, bookmarks, contents, headings, markers, document.page_count
        )
    args.report.write_text(report, encoding="utf-8")
    if not structural_ok:
        parser.exit(1, "Table / section / column accounting differs. Inspect the QA report.\n")
    index = {
        "source": {
            "filename": args.pdf.name,
            "sha256": hashlib.sha256(args.pdf.read_bytes()).hexdigest(),
            "edition": "Gaia DR4: preliminary catalogue data model • Draft D/0 • 2026-05-20",
            "page_convention": "1-based physical PDF pages",
        },
        "tables": tables,
    }
    args.index.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
