"""Los diagramas UML publicados son coherentes con el código (TE-188, ampliado a UML).

- **Casos de uso:** son exactamente los CU de la matriz de trazabilidad, cada actor es un rol base real y cada línea actor–caso de uso
  está respaldada por un permiso que ese rol tiene de verdad en la matriz inicial de permisos.
- **Secuencia (facturar, CU-17):** la ruta, el permiso, el serializador, las funciones del servicio, el bloqueo de stock, la guía y la
  acción de auditoría que dibuja el diagrama existen y son los que se ejecutan.
- **Despliegue:** las tecnologías y los puertos del diagrama coinciden con las dependencias y la configuración.
- Los SVG de `docs/img/uml-*.svg` están al día con el generador (`tools/uml/generar_uml.py`).
"""
import importlib.util
import re
from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import resolve, reverse

from apps.users.models import Role

BASE = Path(settings.BASE_DIR)
spec = importlib.util.spec_from_file_location("generar_uml", BASE / "tools" / "uml" / "generar_uml.py")
uml = importlib.util.module_from_spec(spec)
spec.loader.exec_module(uml)

# Permisos que habilitan cada caso de uso (basta uno). Sin entrada: lo usa cualquier usuario registrado.
CU_PERMISSIONS = {
    "CU-03": {"seguridad.gestionar", "seguridad.roles"},
    "CU-04": {"inventario.gestionar"},
    "CU-05": {"inventario.gestionar"},
    "CU-05b": {"compras.gestionar", "compras.aprobar", "inventario.gestionar"},
    "CU-06": {"referencias.gestionar", "fichas_tecnicas.gestionar"},
    "CU-07": {"produccion.ver"},
    "CU-08": {"produccion.gestionar"},
    "CU-09": {"produccion.gestionar"},
    "CU-10": {"produccion.gestionar"},
    "CU-11": {"produccion.ver"},
    "CU-12": {"produccion.gestionar"},
    "CU-12b": {"ventas.precios"},
    "CU-13": {"lavanderia.gestionar"},
    "CU-14": {"lavanderia.gestionar"},
    "CU-15": {"calidad.gestionar"},
    "CU-15b": {"calidad.gestionar", "producto_terminado.gestionar", "produccion.gestionar"},
    "CU-16": {"producto_terminado.gestionar", "producto_terminado.ajustar"},
    "CU-17": {"ventas.gestionar", "ventas.anular"},
    "CU-18": {"envios.anotar", "envios.gestionar"},
    "CU-19": {"ventas.conciliar"},
    "CU-20": {"reportes.ver"},
    "CU-21": {"reportes.ver", "produccion.ver", "ventas.ver"},
}


class CasosDeUsoTests(TestCase):
    def test_los_casos_de_uso_son_los_de_la_matriz(self):
        matrix = (BASE / "docs" / "matriz-trazabilidad.md").read_text(encoding="utf-8")
        in_matrix = set(re.findall(r"\| (CU-\d+b?) \|", matrix))
        self.assertEqual(in_matrix, set(uml.USE_CASES))
        placed = [key for order in uml.COLUMN_ORDER.values() for key in order]
        self.assertCountEqual(placed, list(uml.USE_CASES), "cada caso de uso se dibuja una sola vez")

    def test_cada_actor_es_un_rol_real_y_cada_linea_tiene_su_permiso(self):
        for key, (name, column, actors) in uml.USE_CASES.items():
            for actor in actors:
                code, _label = uml.ACTORS[actor]
                if code is None:  # usuario registrado o sistema externo
                    continue
                role = Role.objects.get(code=code)
                if role.has_all_permissions:
                    continue
                granted = set(role.permissions.values_list("code", flat=True))
                with self.subTest(caso=key, actor=code):
                    self.assertTrue(CU_PERMISSIONS[key] & granted, f"{code} no tiene permiso para «{name}»")

    def test_la_columna_corresponde_al_lado_de_los_actores(self):
        for key, (_name, column, actors) in uml.USE_CASES.items():
            sides = {"L" if actor in uml.LEFT_ACTORS else "R" for actor in actors}
            expected = "M" if len(sides) == 2 else sides.pop()
            self.assertEqual(column, expected, key)


class SecuenciaFacturarTests(TestCase):
    def test_la_ruta_el_permiso_y_la_vista_son_los_del_diagrama(self):
        url = reverse("ventas_facturas")
        self.assertEqual(url, "/api/ventas/facturas/")
        view = resolve(url).func.view_class
        self.assertEqual(view.__name__, "FacturaListCreateView")
        self.assertEqual(view.required_permissions["POST"], "ventas.gestionar")
        self.assertIn("rest_framework_simplejwt.authentication.JWTAuthentication",
                      settings.REST_FRAMEWORK["DEFAULT_AUTHENTICATION_CLASSES"])
        self.assertIn("apps.core.permissions.HasPermission", settings.REST_FRAMEWORK["DEFAULT_PERMISSION_CLASSES"])

    def test_las_funciones_del_servicio_existen_y_se_encadenan(self):
        import inspect

        from apps.finished import services as finished
        from apps.sales import invoicing, serializers
        from apps.shipping import services as shipping
        from apps.users import audit

        self.assertTrue(hasattr(serializers, "FacturaInputSerializer"))
        issue = inspect.getsource(invoicing.issue_invoice) + inspect.getsource(invoicing._issue)
        for name in ("token", "lock_stock(", "assign_guide_to(", "MovimientoTerminado.objects.create"):
            self.assertIn(name, issue)
        self.assertIn("select_for_update", inspect.getsource(finished.lock_stock))
        self.assertTrue(callable(shipping.assign_guide_to))
        self.assertEqual(audit.AUDITED[("ventas_facturas", "POST")][0], "factura.emitir")
        self.assertIn("apps.users.audit.AuditMiddleware", settings.MIDDLEWARE)
        texts = " ".join(str(step) for step in uml._flatten(uml.SEQUENCE))
        for name in ("/api/ventas/facturas/", "ventas.gestionar", "issue_invoice", "lock_stock", "assign_guide_to", "factura.emitir", "409"):
            self.assertIn(name, texts)


class DespliegueTests(TestCase):
    def test_las_tecnologias_y_los_puertos_coinciden_con_la_configuracion(self):
        requirements = (BASE / "requirements.txt").read_text(encoding="utf-8")
        for package in ("Django>=5.2", "djangorestframework", "djangorestframework-simplejwt", "gunicorn", "psycopg"):
            self.assertIn(package, requirements)
        drawn = " ".join(" ".join(node[2]) for node in uml.NODES.values())
        self.assertIn("Django 5.2", drawn)
        self.assertIn("gunicorn", drawn)
        self.assertIn("api.track123.com", settings.TRACK123_BASE_URL)
        deploy = (BASE / "docs" / "despliegue-render.md").read_text(encoding="utf-8")
        self.assertIn("2525", deploy)  # SMTP de Brevo por el puerto 2525 (Render bloquea 25, 465 y 587)
        self.assertIn("5432", deploy)  # session pooler de Supabase


class SvgAlDiaTests(TestCase):
    def test_los_svg_publicados_son_los_que_genera_el_codigo(self):
        for name, build in uml.DIAGRAMS.items():
            with self.subTest(diagrama=name):
                published = (BASE / "docs" / "img" / name).read_text(encoding="utf-8")
                self.assertEqual(published, build(), f"Regenera con: python tools/uml/generar_uml.py ({name})")
