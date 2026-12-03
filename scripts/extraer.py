# /// script
# requires-python = ">=3.10"
# dependencies = ["python-pptx==1.0.2", "python-docx==1.1.2"]
# ///
"""Extrae el texto de los .pptx y .docx del repo a texto/<nombre>.md.

Uso: uv run scripts/extraer.py
Los .md permiten ver en git qué texto cambió entre versiones y que una IA lea los lineamientos.
"""
import unicodedata
from pathlib import Path

import docx
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "texto"
EXCLUIR = {"Anteriores", "texto", ".git"}


def nfc(s: str) -> str:
    """macOS guarda acentos en NFC o NFD según de dónde vino el archivo; fijamos NFC."""
    return unicodedata.normalize("NFC", s)


def limpiar(t: str) -> str:
    return " ".join(t.replace("\x0b", " ").split())


def tabla_md(filas: list[list[str]]) -> list[str]:
    if not filas:
        return []
    ancho = max(len(f) for f in filas)
    filas = [[c.replace("|", "\\|") for c in f] + [""] * (ancho - len(f)) for f in filas]
    out = ["| " + " | ".join(filas[0]) + " |", "|" + " --- |" * ancho]
    out += ["| " + " | ".join(f) + " |" for f in filas[1:]]
    return out + [""]


def formas(shapes):
    """Formas en orden de lectura (arriba→abajo, izquierda→derecha), abriendo grupos."""
    for s in sorted(shapes, key=lambda s: ((s.top or 0) // 100000, s.left or 0)):
        if s.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from formas(s.shapes)
        else:
            yield s


def diapositiva(n: int, slide) -> list[str]:
    titulo = slide.shapes.title
    encabezado = limpiar(titulo.text_frame.text) if titulo is not None and titulo.has_text_frame else ""
    out = [f"## Diapositiva {n}" + (f": {encabezado}" if encabezado else ""), ""]
    for s in formas(slide.shapes):
        if titulo is not None and s.shape_id == titulo.shape_id:
            continue
        if s.shape_type == MSO_SHAPE_TYPE.PICTURE:
            alt = limpiar(s._element._nvXxPr.cNvPr.get("descr", ""))
            out.append(f"- _[imagen{': ' + alt if alt else ''}]_")
        elif s.has_table:
            out += tabla_md([[limpiar(c.text) for c in fila.cells] for fila in s.table.rows])
        elif s.has_text_frame:
            for p in s.text_frame.paragraphs:
                t = limpiar("".join(r.text for r in p.runs))
                if t:
                    out.append("  " * p.level + f"- {t}")
    if slide.has_notes_slide:
        notas = limpiar(slide.notes_slide.notes_text_frame.text)
        if notas:
            out += ["", f"> Notas: {notas}"]
    return out + [""]


def pptx_md(ruta: Path) -> str:
    out = [f"# {ruta.stem}", "", f"Extraído de `{ruta.relative_to(RAIZ)}`. No editar: se regenera con `uv run scripts/extraer.py`.", ""]
    for n, slide in enumerate(Presentation(ruta).slides, 1):
        out += diapositiva(n, slide)
    return "\n".join(out)


def docx_md(ruta: Path) -> str:
    d = docx.Document(ruta)
    out = [f"# {ruta.stem}", "", f"Extraído de `{ruta.relative_to(RAIZ)}`. No editar: se regenera con `uv run scripts/extraer.py`.", ""]
    for p in d.paragraphs:
        t = limpiar(p.text)
        if not t:
            continue
        estilo = (p.style.name or "") if p.style is not None else ""
        if estilo.startswith(("Heading", "Título")) and estilo[-1:].isdigit():
            out += ["", "#" * (int(estilo[-1]) + 1) + " " + t, ""]
        elif "List" in estilo or "Lista" in estilo:
            out.append(f"- {t}")
        else:
            out += [t, ""]
    for tabla in d.tables:
        out += [""] + tabla_md([[limpiar(c.text) for c in fila.cells] for fila in tabla.rows])
    return "\n".join(out)


def main():
    SALIDA.mkdir(exist_ok=True)
    esperados = set()
    for ruta in sorted(RAIZ.rglob("*")):
        rel = ruta.relative_to(RAIZ)
        if rel.parts[0] in EXCLUIR or ruta.name.startswith("~$") or ruta.suffix not in (".pptx", ".docx"):
            continue
        destino = SALIDA / (nfc(ruta.stem) + ".md")
        esperados.add(destino.name)
        texto = nfc((pptx_md if ruta.suffix == ".pptx" else docx_md)(ruta).rstrip()) + "\n"
        destino.write_text(texto, encoding="utf-8")
        print(f"{rel} → {destino.relative_to(RAIZ)}")
    for viejo in SALIDA.glob("*.md"):
        if nfc(viejo.name) not in esperados:  # su archivo fuente ya no existe
            viejo.unlink()
            print(f"eliminado {viejo.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
