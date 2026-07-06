#!/usr/bin/env python3
"""Extract text from Shareworks PDF reports generated with simple encoded fonts.

This script is intentionally conservative. It only handles the Shareworks PDF
encoding observed in local reports and writes plain text for review/parsing.
"""

from __future__ import annotations

import argparse
import re
import zlib
from pathlib import Path


def unescape_pdf_literal(data: bytes) -> bytes:
    output = bytearray()
    index = 0
    while index < len(data):
        byte = data[index]
        if byte != 0x5C:
            output.append(byte)
            index += 1
            continue

        index += 1
        if index >= len(data):
            break

        escaped = data[index]
        if 0x30 <= escaped <= 0x37:
            octal = bytes([escaped])
            index += 1
            for _ in range(2):
                if index < len(data) and 0x30 <= data[index] <= 0x37:
                    octal += bytes([data[index]])
                    index += 1
                else:
                    break
            output.append(int(octal, 8))
            continue

        escape_map = {
            ord("n"): 10,
            ord("r"): 13,
            ord("t"): 9,
            ord("b"): 8,
            ord("f"): 12,
            ord("("): 40,
            ord(")"): 41,
            ord("\\"): 92,
        }
        output.append(escape_map.get(escaped, escaped))
        index += 1

    return bytes(output)


def decode_shareworks_string(data: bytes) -> str:
    if len(data) % 2:
        return ""

    chars: list[str] = []
    for index in range(0, len(data), 2):
        code = int.from_bytes(data[index : index + 2], "big")
        if code == 0x0003:
            chars.append(" ")
        elif code == 0x0261:
            continue
        elif code in {0x0BD9, 0x10E1}:
            chars.append("\n")
        elif 0x0001 <= code <= 0x00A0:
            chars.append(chr(code + 29))
        else:
            chars.append(" ")
    return "".join(chars)


def extract_text(input_path: Path) -> str:
    content = input_path.read_bytes()
    strings: list[str] = []

    for stream in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", content, re.S):
        raw_stream = stream.group(1)
        try:
            decoded_stream = zlib.decompress(raw_stream)
        except zlib.error:
            continue

        for literal in re.findall(rb"\((?:\\.|[^\\)])*\)", decoded_stream):
            decoded = decode_shareworks_string(unescape_pdf_literal(literal[1:-1])).strip()
            if decoded:
                strings.append(decoded)

    return "\n".join(strings) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract plain text from a Shareworks PDF report.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    text = extract_text(args.input)
    if not text.strip():
        raise ValueError(f"No text extracted from {args.input}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
