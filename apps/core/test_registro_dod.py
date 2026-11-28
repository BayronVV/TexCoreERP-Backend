"""Registro de aceptación de la Definición de Hecho (TE-186): la regla que decide si una historia cumple la DoD, sin GitHub."""
import importlib.util
import json
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

ROOT = Path(settings.BASE_DIR)
spec = importlib.util.spec_from_file_location("registro", ROOT / "tools" / "dod" / "registro.py")
registro = importlib.util.module_from_spec(spec)
spec.loader.exec_module(registro)


def pr(number, base, head, title, approvals=()):
    keys = {key.upper() for key in registro.KEY.findall(f"{title} {head}")}
    return {"number": number, "baseRefName": base, "headRefName": head, "claves": keys, "aprobado_por": list(approvals)}


STORY = {"clave": "TE-1", "criterios": "Jira", "pruebas": ["t.py"], "aceptacion_po": "2026-11-30", "revision": {"revisor": "Otro", "resultado": None}}


class RegistroDodTests(SimpleTestCase):
    def evaluate(self, story, prs):
        return registro.evaluate(story, {"backend": prs, "frontend": []}, {"backend": None, "frontend": None})

    def test_completa_con_pr_aprobado_integracion_y_aceptacion(self):
        row = self.evaluate(STORY, [pr(1, "pruebas", "TE-1", "TE-1: algo", ["revisor"]), pr(2, "main", "pruebas", "TE-1: algo")])
        self.assertTrue(row["completa"], row["faltante"])

    def test_sin_revision_ni_aceptacion_no_pasa(self):
        story = {**STORY, "aceptacion_po": None}
        row = self.evaluate(story, [pr(1, "pruebas", "TE-1", "TE-1: algo"), pr(2, "main", "pruebas", "TE-1: algo")])
        self.assertFalse(row["completa"])
        self.assertEqual(row["faltante"], ["revisión", "aceptación del PO"])

    def test_la_revision_documentada_aprobada_cuenta(self):
        story = {**STORY, "revision": {"revisor": "Otro", "resultado": "APROBADA", "fecha": "2026-11-29"}}
        row = self.evaluate(story, [pr(1, "pruebas", "TE-1", "TE-1: algo"), pr(2, "main", "pruebas", "TE-1: algo")])
        self.assertTrue(row["completa"], row["faltante"])

    def test_sin_pr_propio_ni_integracion(self):
        row = self.evaluate(STORY, [])
        self.assertIn("PR propio", row["faltante"])
        self.assertIn("integración en main", row["faltante"])

    def test_el_registro_publicado_cubre_las_historias_del_json(self):
        stories = json.loads((ROOT / "tools" / "dod" / "historias.json").read_text(encoding="utf-8"))["historias"]
        page = (ROOT / "docs" / "gestion" / "registro-de-aceptacion.md").read_text(encoding="utf-8")
        for story in stories:
            self.assertIn(f"| `{story['clave']}` |", page)
            self.assertNotEqual(story["revision"]["revisor"], "", story["clave"])
