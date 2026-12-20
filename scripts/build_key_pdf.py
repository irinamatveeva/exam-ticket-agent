import argparse, json, glob, os
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Preformatted
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
pdfmetrics.registerFont(TTFont("Sans", os.path.join(FD, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("Mono", os.path.join(FD, "DejaVuSansMono.ttf")))

H = ParagraphStyle("H", fontName="Sans", fontSize=14, spaceBefore=12, spaceAfter=6)
T = ParagraphStyle("T", fontName="Sans", fontSize=10, leading=14)
N = ParagraphStyle("N", parent=T, backColor="#fff4d6", borderPadding=4, spaceBefore=4, spaceAfter=4)
C = ParagraphStyle("C", fontName="Mono", fontSize=7.5, leading=9.5, backColor="#f3f3f3")

def p(t, s=T): return Paragraph(escape(str(t)).replace("\n", "<br/>"), s)
def c(t): return Preformatted(t, C)

def build(d, path):
    tp = d["topics"]
    s = [p(f"Ключ преподавателя. Билет № {d['id']}", H),
         p(f"Теория: {tp['theory']}; задание 2: {tp['modify']}; задание 3: {tp['write']}"),
         p("Слабые темы: " + (", ".join(d.get("weak_topics_used", [])) or "—")),
         p("Задание 1. Теория", H), p(d["theory"]["question"]),
         p("Ответ:", H), p(d["theory"]["answer"]),
         p("На что обратить внимание: " + d["theory"]["check_notes"], N),
         p("Задание 2. Доработка кода", H), p(d["modify"]["task"]),
         p("Исправленный код (изменения помечены # [ИЗМЕНЕНО]):"), c(d["modify"]["code_solution"]),
         p("Изменения: " + d["modify"].get("changed_lines_note", "—")),
         p("На что обратить внимание: " + d["modify"]["check_notes"], N),
         p("Задание 3. Код с нуля", H), p(d["write"]["task"]),
         p("Эталонное решение:"), c(d["write"]["code_solution"]),
         p("На что обратить внимание: " + d["write"]["check_notes"], N)]
    SimpleDocTemplate(path, pagesize=A4).build(s)

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--input", default="output/keys_json")
    a.add_argument("--out", default="output/keys")
    a = a.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(a.input, "key_*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        build(d, os.path.join(a.out, f"key_{d['id']:02d}.pdf"))
        print("OK", f)
