#!/usr/bin/env python3
"""Export an XLSX worksheet to CSV using only the Python standard library."""

from __future__ import annotations

import argparse
import csv
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


NS = {
    "a": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def column_index(cell_ref: str) -> int:
    letters = re.match(r"[A-Z]+", cell_ref.upper())
    if not letters:
        return 0
    value = 0
    for char in letters.group(0):
        value = value * 26 + (ord(char) - ord("A") + 1)
    return value - 1


def load_shared_strings(zf: zipfile.ZipFile) -> list[str]:
    if "xl/sharedStrings.xml" not in zf.namelist():
        return []
    root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
    values = []
    for item in root.findall("a:si", NS):
        values.append("".join(text.text or "" for text in item.findall(".//a:t", NS)))
    return values


def sheet_paths(zf: zipfile.ZipFile) -> dict[str, str]:
    workbook = ET.fromstring(zf.read("xl/workbook.xml"))
    rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
    relmap = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
    paths = {}
    for sheet in workbook.findall("a:sheets/a:sheet", NS):
        rel_id = sheet.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
        target = relmap[rel_id].lstrip("/")
        paths[sheet.attrib["name"]] = target if target.startswith("xl/") else f"xl/{target}"
    return paths


def cell_value(cell: ET.Element, shared_strings: list[str]) -> str:
    value = cell.find("a:v", NS)
    text = "" if value is None or value.text is None else value.text
    if cell.attrib.get("t") == "s" and text:
        return shared_strings[int(text)]
    if cell.attrib.get("t") == "inlineStr":
        return "".join(node.text or "" for node in cell.findall(".//a:t", NS))
    return text


def export_sheet(input_path: Path, output_path: Path, sheet_name: str | None) -> None:
    with zipfile.ZipFile(input_path) as zf:
        shared_strings = load_shared_strings(zf)
        paths = sheet_paths(zf)
        selected_name = sheet_name or next(iter(paths))
        if selected_name not in paths:
            available = ", ".join(paths)
            raise ValueError(f"Sheet {selected_name!r} not found. Available sheets: {available}")

        root = ET.fromstring(zf.read(paths[selected_name]))
        rows: list[list[str]] = []
        max_width = 0
        for row in root.findall("a:sheetData/a:row", NS):
            values: list[str] = []
            for cell in row.findall("a:c", NS):
                ref = cell.attrib.get("r", "")
                idx = column_index(ref)
                while len(values) <= idx:
                    values.append("")
                values[idx] = cell_value(cell, shared_strings)
            rows.append(values)
            max_width = max(max_width, len(values))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        for row in rows:
            writer.writerow(row + [""] * (max_width - len(row)))


def main() -> None:
    parser = argparse.ArgumentParser(description="Export a worksheet from an XLSX file to CSV.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--sheet", help="Worksheet name. Defaults to the first worksheet.")
    args = parser.parse_args()
    export_sheet(args.input, args.output, args.sheet)


if __name__ == "__main__":
    main()
