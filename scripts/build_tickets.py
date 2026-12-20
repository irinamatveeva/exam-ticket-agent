import argparse, json, glob, os
import nbformat as nbf
from common import source_code

md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell

def build(d):
    nb = nbf.v4.new_notebook()
    nb.cells = [
        md(f"# Экзаменационный билет № {d['id']}\n\n**ФИО:** ____________  **Группа:** ______\n\n"
           "Файл heart.csv находится в одной папке с ноутбуком."),
        md(f"## Задание 1. Теория\n\n{d['theory']['question']}"),
        md("**Ответ:**\n\n*(впишите ответ здесь)*"),
        md(f"## Задание 2. Доработка кода\n\n{d['modify']['task']}\n\n"
           "Исходный код приведён в ячейке ниже. Не изменяйте её: скопируйте код в следующую ячейку и доработайте."),
        code(source_code()),
        md("**Доработанный код:**"),
        code("# ваш код"),
        md(f"## Задание 3. Написание кода с нуля\n\n{d['write']['task']}"),
        code("# ваш код"),
    ]
    return nb

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--input", default="output/keys_json")
    p.add_argument("--out", default="output/tickets")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(a.input, "key_*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        nbf.write(build(d), os.path.join(a.out, f"ticket_{d['id']:02d}.ipynb"))
        print("OK", f)
