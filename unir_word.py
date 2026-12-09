#!/usr/bin/env python3
"""Une todos los documentos Word (.docx) de una carpeta en un solo archivo.

Uso:
    python unir_word.py CARPETA
    python unir_word.py CARPETA -o resultado.docx
    python unir_word.py CARPETA --sin-salto-pagina
    python unir_word.py CARPETA -r          # incluye subcarpetas

Instalación:
    pip install python-docx docxcompose
"""
import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docxcompose.composer import Composer


def clave_natural(ruta: Path):
    """Orden natural: 2.docx va antes que 10.docx."""
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", ruta.name)]


def buscar_documentos(carpeta: Path, salida: Path, recursivo: bool):
    patron = "**/*.docx" if recursivo else "*.docx"
    archivos = [
        f for f in carpeta.glob(patron)
        if not f.name.startswith("~$")      # temporales de Word
        and f.resolve() != salida.resolve()  # no incluir el archivo de salida
    ]
    return sorted(archivos, key=clave_natural)


def unir(archivos, salida: Path, salto_pagina: bool = True):
    maestro = Document(str(archivos[0]))
    compositor = Composer(maestro)
    unidos = [archivos[0]]

    for archivo in archivos[1:]:
        try:
            doc = Document(str(archivo))
        except Exception as e:
            print(f"  [!] No se pudo abrir {archivo.name}: {e}")
            continue
        if salto_pagina:
            maestro.add_page_break()
        compositor.append(doc)
        unidos.append(archivo)

    compositor.save(str(salida))
    return unidos


def main():
    p = argparse.ArgumentParser(description="Une todos los .docx de una carpeta en uno solo.")
    p.add_argument("carpeta", type=Path, help="Carpeta con los documentos Word")
    p.add_argument("-o", "--salida", type=Path, default=None,
                   help="Archivo de salida (por defecto: <carpeta>/documento_unido.docx)")
    p.add_argument("-r", "--recursivo", action="store_true", help="Buscar también en subcarpetas")
    p.add_argument("--sin-salto-pagina", action="store_true",
                   help="No insertar salto de página entre documentos")
    args = p.parse_args()

    if not args.carpeta.is_dir():
        sys.exit(f"Error: '{args.carpeta}' no es una carpeta válida.")

    salida = args.salida or args.carpeta / "documento_unido.docx"
    archivos = buscar_documentos(args.carpeta, salida, args.recursivo)

    if not archivos:
        sys.exit("No se encontraron archivos .docx en la carpeta.")

    print(f"Se unirán {len(archivos)} documentos en este orden:")
    for i, f in enumerate(archivos, 1):
        print(f"  {i}. {f.name}")

    unidos = unir(archivos, salida, salto_pagina=not args.sin_salto_pagina)
    print(f"\nListo: {len(unidos)} documentos unidos en '{salida}'")


if __name__ == "__main__":
    main()
