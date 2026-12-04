import json
import re
from html import escape
from pathlib import Path
from urllib.parse import quote


START = "<!-- BEGIN ROOM DIRECTORY -->"
END = "<!-- END ROOM DIRECTORY -->"
ROOM_URL = re.compile(r"https://(?:www\.)?tryhackme\.com/room/[a-z0-9_-]+", re.IGNORECASE)


def markdown_text(value):
    value = escape(" ".join(value.split()), quote=False).replace("|", "&#124;")
    return re.sub(r"([\\*_\[\]~\x60])", r"\\\1", value)


def room_entries(root):
    entries = []
    for readme in root.glob("*/README.md"):
        folder = readme.parent
        if folder.name.startswith(".") or folder.is_symlink() or readme.is_symlink() or not readme.is_file():
            continue

        body = readme.read_text(encoding="utf-8")
        if not ROOM_URL.search(body):
            continue

        manifest = folder / "metadata.json"
        metadata = {}
        if not manifest.is_symlink() and manifest.is_file():
            metadata = json.loads(manifest.read_text(encoding="utf-8"))
            if not isinstance(metadata, dict) or any(
                key in metadata and not isinstance(metadata[key], str)
                for key in ("title", "category", "status")
            ):
                raise ValueError(f"{manifest}: title, category, and status must be strings")

        heading = re.search(r"^# +(.+?)\s*$", body, re.MULTILINE)
        title = metadata.get("title") or (heading[1] if heading else folder.name)
        category = metadata.get("category") or "—"
        status = metadata.get("status") or "Published"
        entries.append((title, category, status, readme.relative_to(root).as_posix()))

    return sorted(entries, key=lambda entry: (entry[0].casefold(), entry[3]))


def render_directory(root, readme):
    before, start, rest = readme.partition(START)
    _, end, after = rest.partition(END)
    if not start or not end or readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Expected one pair of room directory markers in README.md")

    rows = [
        "| Room | Category | Status | Write-up |",
        "| --- | --- | :---: | --- |",
    ]
    for title, category, status, path in room_entries(root):
        title = markdown_text(title)
        link = f"[{title} write-up](./{quote(path)})"
        rows.append(f"| {title} | {markdown_text(category)} | {markdown_text(status)} | {link} |")

    return f"{before}{start}\n\n" + "\n".join(rows) + f"\n\n{end}{after}"


def main():
    root = Path(__file__).resolve().parents[2]
    readme = root / "README.md"
    current = readme.read_text(encoding="utf-8")
    updated = render_directory(root, current)
    if updated != current:
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
