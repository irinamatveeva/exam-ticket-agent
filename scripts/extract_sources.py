from docx import Document

def dump(src, dst):
    d = Document(src)
    lines = [p.text for p in d.paragraphs if p.text.strip()]
    for t in d.tables:
        for r in t.rows:
            lines.append(" | ".join(c.text.strip() for c in r.cells))
    open(dst, "w", encoding="utf-8").write("\n\n".join(lines))
    print("OK", dst)

dump("sources/Primery-voprosa-1.docx", "sources/vopros1.md")
dump("sources/Primery-voprosov-2-i-3.docx", "sources/vopros23.md")
