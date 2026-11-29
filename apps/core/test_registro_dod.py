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


def pr(number, base, head, title, approvals=(), author="BayronVV", comments=()):
    keys = {key.upper() for key in registro.KEY.findall(f"{title} {head}")}
    data = {"number": number, "baseRefName": base, "headRefName": head, "claves": keys, "aprobado_por": list(approvals),
            "author": {"login": author}, "comments": list(comments)}
    data["revision_posterior"] = registro.review_comments(data)
    data["mergedAt"] = f"2026-11-{10 + number:02d}T12:00:00Z"
    return data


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
        story = {**STORY, "revision": {"revisor": "Adrián Ortiz", "resultado": "APROBADA", "fecha": "2026-11-29"}}
        row = self.evaluate(story, [pr(1, "pruebas", "TE-1", "TE-1: algo"), pr(2, "main", "pruebas", "TE-1: algo")])
        self.assertTrue(row["completa"], row["faltante"])
        own = self.evaluate(story, [pr(1, "pruebas", "TE-1", "TE-1: algo", author="AdrianOrtizUFPS"), pr(2, "main", "pruebas", "TE-1: algo")])
        self.assertIn("revisión", own["faltante"])  # el autor no se revisa a sí mismo

    def test_el_comentario_de_revision_posterior_de_otro_cuenta(self):
        comment = {"author": {"login": "BayronVV"}, "createdAt": "2026-11-29T10:00:00Z",
                   "body": "Revisión posterior (TE-186)\nHistoria: TE-1\nResultado: APROBADA"}
        mine = {"author": {"login": "AdrianOrtizUFPS"}, "createdAt": "2026-11-29T10:00:00Z", "body": "Revisión posterior\nResultado: APROBADA"}
        reviewed = pr(1, "pruebas", "TE-1", "TE-1: algo", author="AdrianOrtizUFPS", comments=[comment])
        self_review = pr(3, "pruebas", "TE-1", "TE-1: otra", author="AdrianOrtizUFPS", comments=[mine])
        row = self.evaluate(STORY, [reviewed, pr(2, "main", "pruebas", "TE-1: algo")])
        self.assertTrue(row["completa"], row["faltante"])
        mixed = self.evaluate(STORY, [reviewed, self_review, pr(2, "main", "pruebas", "TE-1: algo")])
        self.assertIn("revisión", mixed["faltante"])  # cada PR de la historia necesita su revisor distinto del autor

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

    def test_las_observaciones_se_cierran_con_un_pr_de_correccion_aprobado(self):
        observed = {"author": {"login": "BayronVV"}, "createdAt": "2026-11-29T10:00:00Z",
                    "body": "Revisión posterior (TE-186)" + chr(10) + "Resultado: OBSERVACIONES"}
        first = pr(1, "pruebas", "TE-1", "TE-1: algo", author="AdrianOrtizUFPS", comments=[observed])
        main = pr(2, "main", "pruebas", "TE-1: algo")
        pending = self.evaluate(STORY, [first, main])
        self.assertIn("revisión", pending["faltante"])
        earlier = pr(3, "pruebas", "TE-1-front", "TE-1: frontend", author="AdrianOrtizUFPS", approvals=["BayronVV"])
        self.assertIn("revisión", self.evaluate(STORY, [first, main, earlier])["faltante"])  # aprobado antes del comentario: no corrige
        fix = pr(19, "pruebas", "TE-1-fix", "TE-1: correcciones", author="AdrianOrtizUFPS", approvals=["BayronVV"])
        done = self.evaluate(STORY, [first, main, fix])
        self.assertTrue(done["completa"], done["faltante"])
        self.assertIn("corregidas", done["revision"])
