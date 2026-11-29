"""La matriz de trazabilidad usa la numeración oficial de los requerimientos (línea base de la sección 0).

Cada RF de la línea base aparece en al menos una fila de la sección 1 (historias entregadas), y la sección 1 no cita RF que no
existan. Así la numeración no se vuelve a desalinear del documento de requerimientos.
"""
import re
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

MATRIX = Path(settings.BASE_DIR) / "docs" / "matriz-trazabilidad.md"


def expand(cell):
    """`RF05–RF07, RNF01` → {RF05, RF06, RF07}."""
    found = set()
    for start, end in re.findall(r"RF(\d+)\s*[–-]\s*RF(\d+)", cell):
        found |= {f"RF{n:02d}" for n in range(int(start), int(end) + 1)}
    found |= set(re.findall(r"\bRF\d{2}\b", cell))
    return found


class MatrizRfTests(SimpleTestCase):
    def test_cada_rf_oficial_esta_en_las_historias_y_no_hay_rf_inventados(self):
        text = MATRIX.read_text(encoding="utf-8")
        base, rest = text.split("## 1. ", 1)
        stories = rest.split("## 2. ", 1)[0]
        official = set(re.findall(r"^\| (RF\d{2}) \|", base, flags=re.M))
        self.assertEqual(len(official), 27)
        cited = set()
        for line in stories.splitlines():
            if line.startswith("| **RF"):
                cited |= expand(line.split("|")[1])
        self.assertEqual(official - cited, set(), "RF de la línea base sin historia en la matriz")
        self.assertEqual(cited - official, set(), "RF citados que no existen en la línea base")
