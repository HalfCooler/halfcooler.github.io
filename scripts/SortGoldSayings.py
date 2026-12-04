"""Sort and deduplicate the SubTitle array in src/config/goldSayings.ts (A-Z)."""

from __future__ import annotations

import json
import locale
import re
import sys
from collections import Counter
from pathlib import Path

TARGET_FILE = Path(__file__).resolve().parent.parent / "src" / "config" / "goldSayings.ts"

SUBTITLE_BLOCK_RE = re.compile(
    r"(export\s+const\s+SubTitle\s*:\s*string\[\]\s*=\s*\[)(.*?)(\];)",
    re.DOTALL,
)

# Matches double-quoted or single-quoted JS/TS string literals
STRING_LITERAL_RE = re.compile(
    r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',
)


def make_sort_key():
    """Return a sort key function for A-Z (Chinese Pinyin) ordering."""
    try:
        from pypinyin import Style, lazy_pinyin  # type: ignore

        def pinyin_key(text: str) -> tuple[list[str], str]:
            return ([p.lower() for p in lazy_pinyin(text, style=Style.NORMAL)], text)

        return pinyin_key, "pypinyin"
    except ImportError:
        pass

    for loc in ("zh_CN.UTF-8", "zh_CN", "Chinese_China.936", "Chinese_China", ""):
        try:
            locale.setlocale(locale.LC_COLLATE, loc)
            return lambda text: (locale.strxfrm(text.lower()), text), f"locale ({loc or 'default'})"
        except locale.Error:
            continue

    def gbk_key(text: str) -> tuple[bytes, str]:
        return (text.lower().encode("gbk", errors="replace"), text)

    return gbk_key, "gbk"


def parse_string_literal(token: str) -> str:
    """Decode a JS/TS single- or double-quoted string literal."""
    if token.startswith('"'):
        return json.loads(token)
    # Convert single-quoted JS string to JSON double-quoted string
    inner = token[1:-1].replace('\\"', '"').replace('"', '\\"').replace("\\'", "'")
    return json.loads(f'"{inner}"')


def detect_indent(body: str) -> str:
    """Detect the indentation used by items inside the array body."""
    for line in body.splitlines():
        stripped = line.lstrip()
        if stripped.startswith(('"', "'")):
            return line[: len(line) - len(stripped)]
    return "    "


def sort_gold_sayings(file_path: Path = TARGET_FILE) -> None:
    raw = file_path.read_bytes()
    newline = "\r\n" if b"\r\n" in raw else "\n"
    content = raw.decode("utf-8")

    match = SUBTITLE_BLOCK_RE.search(content)
    if not match:
        raise ValueError(f"Could not find `export const SubTitle: string[] = [...]` in {file_path}")

    prefix, body, suffix = match.group(1), match.group(2), match.group(3)
    indent = detect_indent(body)

    items = [parse_string_literal(m.group(0)) for m in STRING_LITERAL_RE.finditer(body)]
    total_before = len(items)

    counts = Counter(items)
    duplicates = [(item, count) for item, count in counts.items() if count > 1]

    unique_items = list(dict.fromkeys(items))
    sort_key, method = make_sort_key()
    sorted_items = sorted(unique_items, key=sort_key)

    formatted_lines = [f"{indent}{json.dumps(item, ensure_ascii=False)}," for item in sorted_items]
    new_body = newline + newline.join(formatted_lines) + newline
    new_content = content[: match.start()] + prefix + new_body + suffix + content[match.end() :]

    file_path.write_bytes(new_content.encode("utf-8"))

    print(f"File: {file_path}")
    print(f"Sort method: {method}")
    print(f"Total entries: {total_before} -> {len(sorted_items)} (removed {total_before - len(sorted_items)} duplicates)")
    if duplicates:
        print("Duplicates removed:")
        for item, count in duplicates:
            print(f"  - ({count}x) {item}")


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else TARGET_FILE
    sort_gold_sayings(target)
