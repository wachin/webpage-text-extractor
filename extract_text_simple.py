#!/usr/bin/env python3
"""
extract_text_simple.py — Minimal version of the script.

No command-line arguments: edit the two variables at the end of the file and
run `python extract_text_simple.py`.

The text detection and the report format are reused from `extract_text.py`,
so this version produces exactly the same output as the command-line one
(same encoding detection, same headers). If `extract_text.py` is not next to
this file, the program tells you instead of silently producing a report with
a different format.
"""

import os
import sys

try:
    from extract_text import header_non_text, header_text, leer_archivo_texto
except ImportError:  # extract_text.py is missing from this folder.
    sys.exit(
        "Error: extract_text.py must be in the same folder as "
        "extract_text_simple.py (this version reuses it to read files and "
        "to write the report headers)."
    )


def analizar_directorio(directorio, archivo_salida):
    """Walk `directorio` and write every text file into `archivo_salida`."""
    if not os.path.isdir(directorio):
        sys.exit(f"Error: the directory '{directorio}' does not exist")

    contador_texto = 0
    contador_binario = 0

    with open(archivo_salida, "w", encoding="utf-8") as salida:
        for ruta_directorio, subdirectorios, archivos in os.walk(directorio):
            subdirectorios.sort()
            for archivo in sorted(archivos):
                ruta_completa = os.path.join(ruta_directorio, archivo)
                # Read once: the same bytes decide whether the file is text
                # and provide its content.
                contenido = leer_archivo_texto(ruta_completa)
                if contenido is not None:
                    salida.write("\n" + header_text(ruta_completa) + "\n")
                    salida.write(contenido)
                    salida.write("\n")
                    contador_texto += 1
                else:
                    salida.write("\n" + header_non_text(ruta_completa) + "\n")
                    contador_binario += 1

    return contador_texto, contador_binario


# Define the directory to analyze and the output file.
directorio_a_analizar = "Promts"
archivo_de_salida = "Promts_src.txt"

# Run the analysis.
texto, binarios = analizar_directorio(directorio_a_analizar, archivo_de_salida)

print(f"Extraction completed: {texto} text files, {binarios} non-text/skipped.")
print(f"Report saved to {archivo_de_salida}.")
