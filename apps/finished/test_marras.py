"""Valoración, liquidación, reproceso y remate de marras (HU 6.4, TE-169).

- Valoración: el ejemplo de la historia (55 a $30.000, 50 aptas y 5 marras → apta $33.000 y remate $30.000), costo incompleto sin
  inventar valores, corregibles e incorregibles al mismo precio.
- Anulación de una inspección mal digitada: con motivo y solo sin consumo posterior.
- Liquidación por talla, reproceso de un solo intento (reparadas a primera, no reparadas a marra definitiva) y venta de remate.
"""
import uuid
from decimal import Decimal
from io import StringIO
from types import SimpleNamespace
from unittest import mock

from django.core.management import call_command
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse

from apps.core.testing import client_for, make_user
from apps.production.models import Lote
from apps.quality import services as quality_services
from apps.quality import valuation
from apps.quality.models import Inspeccion, TipoDefecto
from apps.references.models import Variante
from apps.sales.models import Cliente, FacturaVenta

from . import catalog
from .models import IngresoMarra, MovimientoMarra, MovimientoTerminado, OrdenReproceso, StockMarra, StockTerminado

ROLES = ("ADMIN", "GERENTE", "PRODUCCION", "SECRETARIA", "VENDEDOR", "TERMINACION")


def fake_costs(lot_id, materials="1000000.00", labor="500000.00", warnings=(), missing_rate=False):
    return {
        "advertencias": list(warnings),
        "mano_obra": {"por_lote": [{
            "lote": lot_id, "materiales_asignados": materials, "total": labor,
            "etapas": [{"etapa_nombre": "Corte", "sin_tarifa": missing_rate}],
        }]},
    }


def reception(sent, received, rate="0"):
    recipe = SimpleNamespace(tarifa_sugerida=Decimal(rate))
    return SimpleNamespace(
        cantidad_enviada=sent, cantidad_recibida_conforme=received, remision_lote=SimpleNamespace(receta_id=1, receta=recipe),
    )


class ValoracionTests(SimpleTestCase):
    """La regla de la valoración, con el costo de producción simulado."""

    def value(self, costs, rec, good, flawed):
        lot = SimpleNamespace(id=7, orden=None)
        with mock.patch("apps.quality.valuation.costing.calculate_order_costs", return_value=costs):
            return valuation.value_inspection(lot, rec, good, flawed)

    def test_escenario_1_marras_al_costo_de_fabrica_y_aptas_absorben_el_lote(self):
        # 55 enviadas y recibidas; materiales + mano de obra = $1.650.000 → $30.000 por prenda
        result = self.value(fake_costs(7, "1100000.00", "550000.00"), reception(55, 55), 50, 5)
        self.assertTrue(result.completo)
        self.assertEqual(result.costo_fabrica_unitario, 30_000)
        self.assertEqual(result.costo_apta, 33_000)
        self.assertEqual(result.valor_remate_total, 150_000)

    def test_la_lavanderia_suma_por_prenda_recibida(self):
        # producción $1.200.000 sobre 60 enviadas = $20.000; lavado 50 × $3.000 = $150.000 sobre 50 recibidas = $3.000
        result = self.value(fake_costs(7, "1000000.00", "200000.00"), reception(60, 50, "3000"), 45, 5)
        self.assertEqual(result.costo_fabrica_unitario, 23_000)
        self.assertEqual(result.costo_apta, 25_556)  # 23.000 × 50 ÷ 45 = 25.555,6 → mitad hacia arriba

    def test_escenario_2_costo_incompleto_sin_inventar_valores(self):
        result = self.value(fake_costs(7, missing_rate=True), reception(55, 55), 50, 5)
        self.assertFalse(result.completo)
        self.assertIsNone(result.costo_fabrica_unitario)
        self.assertIsNone(result.costo_apta)
        self.assertIn("Falta la tarifa de la etapa Corte.", result.advertencias)
        result = self.value(fake_costs(7, warnings=["El material Denim no tiene costo."]), reception(55, 55), 50, 5)
        self.assertEqual((result.completo, result.costo_fabrica_unitario), (False, None))

    def test_sin_aptas_no_reparte_el_costo(self):
        result = self.value(fake_costs(7, "1100000.00", "550000.00"), reception(55, 55), 0, 55)
        self.assertIsNone(result.costo_apta)
        self.assertEqual(result.costo_fabrica_unitario, 30_000)
        self.assertFalse(result.completo)


@override_settings(DEBUG=False)
class MarrasFlowTests(TestCase):
    """Sobre la siembra de demostración: el lote devuelto de lavandería que todavía no se inspeccionó."""

    @classmethod
    def setUpTestData(cls):
        cls.users = {role: make_user(f"marras-{role.lower()}@t.co", role) for role in ROLES}
        call_command("seed_demo_completo", "--permitir-produccion", stdout=StringIO())
        cls.lot = Lote.objects.filter(recepciones_lavado__isnull=False, inspecciones__isnull=True).order_by("id").first()
        cls.received = quality_services.latest_reception(cls.lot.id).cantidad_recibida_conforme
        cls.fixable = TipoDefecto.objects.filter(corregible=True).first()
        cls.final = TipoDefecto.objects.filter(corregible=False).first()
        cls.variants = list(Variante.objects.filter(referencia_id=cls.lot.orden.referencia_id).order_by("id")[:2])

    def setUp(self):
        self.quality = client_for(self.users["TERMINACION"])
        self.secretary = client_for(self.users["SECRETARIA"])
        self.production = client_for(self.users["PRODUCCION"])
        self.seller = client_for(self.users["VENDEDOR"])

    def inspect(self, fixable=3, final=2):
        response = self.quality.post(reverse("calidad_inspecciones"), {
            "lote": self.lot.id, "aptas": self.received - fixable - final,
            "defectos": [row for row in ({"defecto": self.fixable.id, "cantidad": fixable}, {"defecto": self.final.id, "cantidad": final}) if row["cantidad"]],
        }, format="json")
        self.assertEqual(response.status_code, 201, response.data)
        return response.data

    def liquidate(self, inspection, split=(3, 2)):
        lines = [{"variante": variant.id, "cantidad": amount} for variant, amount in zip(self.variants, split) if amount]
        return self.secretary.post(reverse("terminado_liquidacion_ingresos"), {"inspeccion": inspection["id"], "lineas": lines}, format="json")

    def marra_stock(self, variant):
        return StockMarra.objects.filter(variante=variant).values_list("cantidad", flat=True).first() or 0

    def good_stock(self, variant):
        return StockTerminado.objects.filter(variante=variant).values_list("cantidad", flat=True).first() or 0

    # ----------------------------------------------------------------------------------------------- valoración
    def test_escenario_3_corregibles_e_incorregibles_al_mismo_precio(self):
        data = self.inspect()
        prices = {row["corregible"]: row["precio_remate_unitario"] for row in data["detalle"]}
        self.assertEqual(prices[True], prices[False])
        self.assertEqual(prices[True], data["costo_fabrica_unitario"])
        if data["costo_completo"]:
            self.assertEqual(data["valor_remate_total"], data["costo_fabrica_unitario"] * 5)
        else:
            self.assertIsNone(data["costo_fabrica_unitario"])
            self.assertTrue(data["advertencias"])

    # ------------------------------------------------------------------------------------------------ anulación
    def test_una_inspeccion_mal_digitada_se_anula_y_se_vuelve_a_registrar(self):
        data = self.inspect()
        url = reverse("calidad_inspeccion_anular", args=[data["id"]])
        self.assertEqual(self.quality.post(url, {"motivo": "corto"}, format="json").status_code, 400)
        self.assertEqual(self.seller.post(url, {"motivo": "Se digitaron mal las aptas"}, format="json").status_code, 403)
        response = self.quality.post(url, {"motivo": "Se digitaron mal las aptas del lote"}, format="json")
        self.assertEqual(response.status_code, 200, response.data)
        self.assertFalse(Inspeccion.objects.filter(pk=data["id"]).exists())
        self.assertTrue(Inspeccion.all_objects.filter(pk=data["id"], motivo_anulacion__startswith="Se digitaron").exists())
        self.inspect(fixable=1, final=0)  # el lote vuelve a quedar por inspeccionar

    def test_no_se_anula_con_consumo_posterior(self):
        data = self.inspect()
        self.assertEqual(self.liquidate(data).status_code, 201)
        response = self.quality.post(reverse("calidad_inspeccion_anular", args=[data["id"]]), {"motivo": "Se digitaron mal las aptas"}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("marras en liquidación", str(response.data))

    # ---------------------------------------------------------------------------------------------- liquidación
    def test_las_marras_entran_a_liquidacion_por_talla_una_sola_vez(self):
        data = self.inspect()
        before = [self.marra_stock(variant) for variant in self.variants]
        self.assertEqual(self.liquidate(data, split=(3, 1)).status_code, 400)  # suman 4 y son 5
        response = self.liquidate(data)
        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual([self.marra_stock(v) - b for v, b in zip(self.variants, before)], [3, 2])
        self.assertEqual(self.liquidate(data).status_code, 400)  # una sola vez
        self.assertEqual(self.seller.get(reverse("terminado_liquidacion_existencias")).status_code, 200)

    # ------------------------------------------------------------------------------------------------ reproceso
    def test_reproceso_de_un_solo_intento_reparadas_a_primera(self):
        data = self.inspect(fixable=3, final=2)
        self.liquidate(data)
        url = reverse("terminado_reprocesos")
        too_many = [{"variante": self.variants[0].id, "cantidad": 3}, {"variante": self.variants[1].id, "cantidad": 1}]
        response = self.production.post(url, {"inspeccion": data["id"], "responsable": "Taller", "lineas": too_many}, format="json")
        self.assertEqual(response.status_code, 400)  # solo 3 corregibles
        self.assertEqual(self.secretary.post(url, {"inspeccion": data["id"], "responsable": "Taller", "lineas": too_many[:1]}, format="json").status_code, 403)
        good_before, marra_before = self.good_stock(self.variants[0]), self.marra_stock(self.variants[0])
        response = self.production.post(url, {"inspeccion": data["id"], "responsable": "Taller de arreglos", "lineas": too_many[:1]}, format="json")
        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual(self.marra_stock(self.variants[0]), marra_before - 3)
        again = self.production.post(url, {"inspeccion": data["id"], "responsable": "Taller", "lineas": [{"variante": self.variants[1].id, "cantidad": 1}]}, format="json")
        self.assertEqual(again.status_code, 400)  # las 3 corregibles ya tuvieron su intento

        close = reverse("terminado_reproceso_cerrar", args=[response.data["id"]])
        result = self.production.post(close, {"lineas": [{"variante": self.variants[0].id, "reparadas": 2}], "costo_reproceso": 9000}, format="json")
        self.assertEqual(result.status_code, 200, result.data)
        self.assertEqual((result.data["reparadas"], result.data["no_reparadas"], result.data["estado"]), (2, 1, catalog.REWORK_CLOSED))
        self.assertEqual(self.good_stock(self.variants[0]), good_before + 2)  # vuelven a primera, a precio normal
        self.assertEqual(self.marra_stock(self.variants[0]), marra_before - 2)  # la no reparada queda como marra definitiva
        self.assertTrue(MovimientoTerminado.objects.filter(tipo=catalog.ENTRY_REWORK, reproceso_id=response.data["id"], cantidad=2).exists())
        self.assertEqual(self.production.post(close, {"lineas": [{"variante": self.variants[0].id, "reparadas": 3}]}, format="json").status_code, 400)

    # ---------------------------------------------------------------------------------------------- remate
    def test_venta_de_remate_sale_de_liquidacion_sin_piso_y_la_anulacion_la_devuelve(self):
        data = self.inspect()
        if not data["costo_completo"]:
            self.skipTest("La siembra no deja la valoración completa para este lote.")
        self.liquidate(data)
        variant = self.variants[0]
        good_before, marra_before = self.good_stock(variant), self.marra_stock(variant)
        client = Cliente.objects.filter(activo=True).first()
        response = self.seller.post(reverse("ventas_facturas"), {
            "cliente": client.id, "token": str(uuid.uuid4()),
            "lineas": [{"variante": variant.id, "cantidad": 2, "es_marra": True}],
        }, format="json")
        self.assertEqual(response.status_code, 201, response.data)
        line = response.data["lineas"][0]
        self.assertTrue(line["es_marra"])
        self.assertEqual(line["precio_unitario"], data["costo_fabrica_unitario"])
        self.assertEqual(self.marra_stock(variant), marra_before - 2)
        self.assertEqual(self.good_stock(variant), good_before)
        invoice = FacturaVenta.objects.get(pk=response.data["id"])
        self.assertEqual(MovimientoMarra.objects.filter(factura=invoice, tipo=catalog.MARRA_SALE).count(), 1)
        too_many = self.seller.post(reverse("ventas_facturas"), {
            "cliente": client.id, "token": str(uuid.uuid4()), "lineas": [{"variante": variant.id, "cantidad": 99, "es_marra": True}],
        }, format="json")
        self.assertEqual(too_many.status_code, 400)
        cancel = client_for(self.users["GERENTE"]).post(reverse("ventas_factura_anular", args=[invoice.id]), {"motivo": "Prueba de anulación de remate"}, format="json")
        self.assertIn(cancel.status_code, (200, 201), cancel.data)
        self.assertEqual(self.marra_stock(variant), marra_before)

    def test_coherencia_con_el_libro_de_marras(self):
        from apps.core import demo_integrity

        data = self.inspect()
        self.liquidate(data)
        self.assertEqual(demo_integrity.marras_ledger(), [])
        self.assertTrue(IngresoMarra.objects.filter(inspeccion_id=data["id"]).exists())
        self.assertFalse(OrdenReproceso.objects.filter(inspeccion_id=data["id"]).exists())

    # ---------------------------------------------------------------------------------------------- reporte
    def test_el_tablero_gerencial_muestra_marras_reproceso_y_remate(self):
        report = client_for(self.users["GERENTE"]).get(reverse("reportes-gerencial")).json()["marras"]
        self.assertGreaterEqual(report["reproceso_enviadas"], 1)  # la siembra deja un reproceso cerrado y una venta de remate
        self.assertGreaterEqual(report["reproceso_reparadas"], 1)
        self.assertGreater(report["recuperacion_remate"], 0)
        self.assertEqual(report["inspeccionadas"], report["aptas_primera"] + report["marras"])
        self.assertTrue(report["por_defecto"])
        self.assertEqual(self.seller.get(reverse("reportes-gerencial")).status_code, 403)


    # ------------------------------------------------------------ revisión posterior de TE-186 (observaciones de Bayron)
    def test_produccion_consulta_la_liquidacion_para_mandar_a_reproceso(self):
        response = self.production.get(reverse("terminado_liquidacion_existencias"), {"referencia": self.lot.orden.referencia_id})
        self.assertEqual(response.status_code, 200)

    def test_el_cierre_rechaza_tallas_repetidas(self):
        data = self.inspect(fixable=3, final=2)
        self.liquidate(data)
        order = self.production.post(reverse("terminado_reprocesos"), {
            "inspeccion": data["id"], "responsable": "Taller", "lineas": [{"variante": self.variants[0].id, "cantidad": 2}],
        }, format="json").data
        repeated = [{"variante": self.variants[0].id, "reparadas": 2}, {"variante": self.variants[0].id, "reparadas": 0}]
        response = self.production.post(reverse("terminado_reproceso_cerrar", args=[order["id"]]), {"lineas": repeated}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(OrdenReproceso.objects.get(pk=order["id"]).estado, catalog.REWORK_OPEN)

    def test_las_operaciones_de_marras_quedan_en_la_auditoria(self):
        from apps.users.models import AuditRecord

        data = self.inspect()
        self.liquidate(data)
        self.production.post(reverse("terminado_reprocesos"), {
            "inspeccion": data["id"], "responsable": "Taller", "lineas": [{"variante": self.variants[0].id, "cantidad": 1}],
        }, format="json")
        actions = set(AuditRecord.objects.values_list("action", flat=True))
        self.assertTrue({"marras.liquidar", "reproceso.crear"} <= actions, actions)

    def test_pendientes_y_reprocesables_sin_consultas_por_fila(self):
        from django.db import connection
        from django.test.utils import CaptureQueriesContext

        def count(url):
            client = self.secretary if "liquidacion" in url else self.production
            client.get(reverse(url))  # primero, para que los permisos del usuario queden en caché
            with CaptureQueriesContext(connection) as ctx:
                self.assertEqual(client.get(reverse(url)).status_code, 200)
            return len(ctx.captured_queries)

        reworkable = count("terminado_reprocesables")  # la inspección de la siembra con su corregible pendiente
        data = self.inspect()
        pending = self.secretary.get(reverse("terminado_liquidacion_pendientes")).json()
        self.assertEqual([row["id"] for row in pending], [data["id"]])  # la inspección nueva aparece por ingresar
        self.assertTrue(pending[0]["variantes"])
        self.assertEqual(count("terminado_liquidacion_pendientes"), 2)  # inspecciones y variantes, en una consulta cada una
        self.liquidate(data)
        self.assertEqual(count("terminado_reprocesables"), reworkable)  # una inspección más, mismas consultas
