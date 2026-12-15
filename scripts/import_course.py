"""Convert the course slides (.pptx) and lab sheets (.docx) into markdown for the knowledge base.

    python scripts/import_course.py "/path/to/Slides Folder"      # writes docs/course/*.md

Each slide becomes a "## " section, so each slide is one searchable chunk.
Only the Python standard library is used: .pptx/.docx files are zip archives of XML.
Re-run it whenever the instructor adds or updates slides, then commit docs/course/.
"""
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "docs" / "course"

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}
MIN_SECTION_CHARS = 40  # skip slides with almost no text (pictures, "Thank you", ...)


def clean(text: str) -> str:
    return re.sub(r"[ \t ​]+", " ", text).strip()


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


# ---------- PowerPoint ----------

def _slide_paths(z: zipfile.ZipFile) -> list[str]:
    """Slide XML files in presentation order (file names are not always in order)."""
    rels = ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
    pres = ET.fromstring(z.read("ppt/presentation.xml"))
    paths = []
    for sld in pres.findall("p:sldIdLst/p:sldId", NS):
        target = targets[sld.get(f"{{{NS['r']}}}id")]
        paths.append("ppt/" + target.lstrip("/").removeprefix("ppt/"))
    return paths


def _paragraphs(element) -> list[str]:
    lines = []
    for para in element.iter(f"{{{NS['a']}}}p"):
        line = clean("".join(t.text or "" for t in para.iter(f"{{{NS['a']}}}t")))
        if line:
            lines.append(line)
    return lines


def _notes_for(z: zipfile.ZipFile, slide_path: str) -> list[str]:
    rels_path = slide_path.replace("slides/", "slides/_rels/") + ".rels"
    if rels_path not in z.namelist():
        return []
    for rel in ET.fromstring(z.read(rels_path)).findall("rel:Relationship", NS):
        if rel.get("Type", "").endswith("/notesSlide"):
            notes_path = "ppt/" + rel.get("Target").replace("../", "")
            if notes_path in z.namelist():
                body = ET.fromstring(z.read(notes_path))
                # skip the slide-image and slide-number placeholders, keep the text body
                return [l for l in _paragraphs(body) if not l.isdigit()]
    return []


def pptx_to_sections(path: Path) -> list[tuple[str, list[str]]]:
    sections = []
    with zipfile.ZipFile(path) as z:
        for number, slide_path in enumerate(_slide_paths(z), 1):
            root = ET.fromstring(z.read(slide_path))
            title, body = "", []
            for shape in root.iter(f"{{{NS['p']}}}sp"):
                ph = shape.find(".//p:nvPr/p:ph", NS)
                lines = _paragraphs(shape)
                if ph is not None and ph.get("type") in ("title", "ctrTitle") and not title:
                    title = " ".join(lines)
                else:
                    body.extend(lines)
            for table in root.iter(f"{{{NS['a']}}}tbl"):
                for row in table.iter(f"{{{NS['a']}}}tr"):
                    cells = [" ".join(_paragraphs(c)) for c in row.iter(f"{{{NS['a']}}}tc")]
                    body.append(" | ".join(cells))
            body = [l for l in body if not l.isdigit()]  # slide numbers
            if title.isdigit():
                title = ""
            notes = _notes_for(z, slide_path)
            if notes:
                body.append("Notes: " + " ".join(notes))
            heading = f"Slide {number}: {title or (body[0] if body else '')}"[:120]
            sections.append((heading, body))
    return sections


# ---------- Word ----------

def docx_to_sections(path: Path) -> list[tuple[str, list[str]]]:
    with zipfile.ZipFile(path) as z:
        body = ET.fromstring(z.read("word/document.xml")).find("w:body", NS)
    w = f"{{{NS['w']}}}"
    sections, heading, lines = [], "Overview", []

    def flush():
        if lines:
            sections.append((heading, list(lines)))
            lines.clear()

    for block in body:
        if block.tag == w + "tbl":
            for row in block.iter(w + "tr"):
                cells = [clean("".join(t.text or "" for t in c.iter(w + "t"))) for c in row.iter(w + "tc")]
                lines.append(" | ".join(cells))
            continue
        if block.tag != w + "p":
            continue
        text = clean("".join(t.text or "" for t in block.iter(w + "t")))
        if not text:
            continue
        style = block.find("w:pPr/w:pStyle", NS)
        style = style.get(w + "val", "") if style is not None else ""
        # A heading style, or a short numbered line like "Q3." / "Exercise 2", starts a new section.
        if style.lower().startswith(("heading", "title")) or (
            len(text) < 90 and re.match(r"^(q\s*\d+|question\s*\d+|exercise\s*\d+|lab\s*\d+|task\s*\d+|step\s*\d+)\b", text, re.I)
        ):
            flush()
            heading = text[:120]
        else:
            lines.append(text)
        if sum(len(l) for l in lines) > 1500:  # keep chunks small enough to be specific
            flush()
            heading += " (continued)"
    flush()
    return sections


# ---------- main ----------

def convert(src: Path, folder: Path) -> str | None:
    sections = pptx_to_sections(src) if src.suffix == ".pptx" else docx_to_sections(src)
    kept = [(h, b) for h, b in sections if sum(len(l) for l in b) >= MIN_SECTION_CHARS]
    if not kept:
        return None
    module = folder.name if folder.name[:1].isdigit() else "0_Course"
    name = f"{slug(module)}-{slug(src.stem)}.md"
    title = f"{src.stem.replace('_', ' ')} (course material, {module.split('_', 1)[-1]})"
    out = [f"# {title}", "", f"Source: {folder.name}/{src.name}" if folder.name[:1].isdigit() else f"Source: {src.name}", ""]
    for heading, body in kept:
        out += [f"## {heading}", *[f"- {l}" for l in body], ""]
    (OUT_DIR / name).write_text("\n".join(out), encoding="utf-8")
    return name


def main(src_dir: Path) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.md"):
        old.unlink()
    files = sorted(p for p in src_dir.rglob("*") if p.suffix in (".pptx", ".docx") and not p.name.startswith("~$"))
    for src in files:
        try:
            name = convert(src, src.parent)
        except (KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
            print(f"skip {src.name}: {exc}")
            continue
        print(f"{src.relative_to(src_dir)} -> {name or 'skipped (no text)'}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
