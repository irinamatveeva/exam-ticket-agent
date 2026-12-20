import nbformat as nbf

SRC_NB = "sources/Kod-k-ekzamenu.ipynb"

def source_code():
    nb = nbf.read(SRC_NB, as_version=4)
    return "\n\n".join(c.source for c in nb.cells if c.cell_type == "code")
