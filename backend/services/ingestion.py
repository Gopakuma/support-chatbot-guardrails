from pathlib import Path


def parse_article(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0].lstrip("# ").strip()
    category = ""
    body_start = 1
    for i, line in enumerate(lines[1:], start=1):
        if line.startswith("Category:"):
            category = line.split(":", 1)[1].strip()
        elif line.startswith("Last updated:"):
            continue
        elif line.strip():
            body_start = i
            break
    body = "\n".join(lines[body_start:]).strip()
    return {"slug": path.stem, "title": title, "category": category, "body": body}


def load_articles(folder: Path):
    return [parse_article(p) for p in sorted(folder.glob("*.md"))]


def split_article(body, max_chars=700):
    blocks = [b.strip() for b in body.split("\n\n") if b.strip()]
    chunks, current = [], ""
    for block in blocks:
        if current and len(current) + len(block) + 2 > max_chars:
            chunks.append(current)
            current = block
        else:
            current = f"{current}\n\n{block}" if current else block
    if current:
        chunks.append(current)
    return chunks