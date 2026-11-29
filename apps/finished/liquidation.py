"""Liquidación de marras y reproceso (HU 6.4, TE-169).

- **Liquidación:** las marras de una inspección entran una sola vez a un stock separado del vendible (`StockMarra`), repartidas
  por talla y color, con su libro de movimientos (`MovimientoMarra`, solo inserción). Valen 0 en libros; se venden a precio de
  remate (el costo de fábrica por prenda de la inspección) y lo cobrado es recuperación.
- **Reproceso (decisión del PO del 28/11/2026: no desaparece del todo):** el Jefe de Producción manda a reparar marras
  **corregibles** de una inspección, a lo sumo las corregibles que tuvo y **un solo intento** por prenda. Al cerrar la orden, las
  reparadas vuelven a primera calidad (`StockTerminado`, movimiento `ENTRADA_REPROCESO`, a precio normal) y las no reparadas
  regresan a liquidación como marra definitiva. El costo del reproceso se anota como gasto del lote: no revalúa las aptas.
- Todo saldo cambia con su movimiento en la misma transacción y con la fila bloqueada; nunca queda negativo.
"""
from django.db import IntegrityError, transaction
from django.db.models import Exists, OuterRef, Sum
from django.utils import timezone

from apps.inventory import catalog as inventory_catalog
from apps.inventory.services import fail, next_code
from apps.quality.models import Inspeccion, MarraDetalle

from . import catalog
from .models import IngresoMarra, MovimientoMarra, OrdenReproceso, ReprocesoLinea, StockMarra
from .services import clean_lines, lock_stock


def lock_marra_stock(variant_ids):
    """Saldos de liquidación bloqueados en orden de id; crea en cero los que falten."""
    stocks = {}
    for variant_id in sorted(set(variant_ids)):
        stock = StockMarra.objects.select_for_update().filter(variante_id=variant_id).first()
        if stock is None:
            try:
                with transaction.atomic():
                    stock = StockMarra.objects.create(variante_id=variant_id, cantidad=0)
            except IntegrityError:
                stock = StockMarra.objects.select_for_update().get(variante_id=variant_id)
        stocks[variant_id] = stock
    return stocks


def move_marra(stock, variant, amount, kind, user, motivo, **links):
    """Cambia el saldo de liquidación (ya bloqueado) y deja su fila en el libro."""
    before = stock.cantidad
    after = before + amount
    if after < 0:
        fail(f"No hay suficientes marras de {variant.referencia.codigo} talla {variant.talla} {variant.color}: hay {before}.", "lineas")
    stock.cantidad = after
    stock.save(update_fields=["cantidad", "updated_at"])
    return MovimientoMarra.objects.create(
        variante=variant, tipo=kind, cantidad=amount, saldo_antes=before, saldo_despues=after, usuario=user, motivo=motivo[:255],
        **links,
    )


def _locked_inspection(inspeccion_id):
    if isinstance(inspeccion_id, bool) or not isinstance(inspeccion_id, int):
        fail("Elige la inspección.", "inspeccion")
    inspection = (
        Inspeccion.objects.select_for_update(of=("self",)).select_related("lote__orden__orden_salida", "lote__orden__referencia")
        .filter(pk=inspeccion_id).first()
    )
    if inspection is None:
        fail("La inspección no existe.", "inspeccion")
    if inspection.lote.orden.orden_salida.estado == inventory_catalog.STATUS_CANCELLED:
        fail(f"La orden {inspection.lote.orden.codigo} está anulada.", "inspeccion")
    return inspection


def pending_liquidations():
    """Inspecciones con marras que todavía no entraron a liquidación."""
    return (
        Inspeccion.objects.filter(marras__gt=0)
        .exclude(Exists(IngresoMarra.objects.filter(inspeccion=OuterRef("pk"))))
        .exclude(lote__orden__orden_salida__estado=inventory_catalog.STATUS_CANCELLED)
        .select_related("lote__orden__referencia").order_by("fecha", "id")
    )


@transaction.atomic
def register_marras_entry(*, user, inspeccion_id, lineas, observaciones="", fecha=None):
    """Ingresa a liquidación las marras de una inspección, repartidas por talla y color (la suma = las marras)."""
    inspection = _locked_inspection(inspeccion_id)
    if inspection.marras < 1:
        fail(f"La inspección {inspection.codigo} no tiene marras.", "inspeccion")
    if IngresoMarra.objects.filter(inspeccion=inspection).exists():
        fail(f"Las marras de la inspección {inspection.codigo} ya están en liquidación.", "inspeccion")
    lot = inspection.lote
    rows = clean_lines(lineas, lot.orden.referencia_id)
    total = sum(amount for _, amount in rows)
    if total != inspection.marras:
        fail(f"Las tallas suman {total} y la inspección trae {inspection.marras} marras.", "lineas", marras=inspection.marras)
    entry = IngresoMarra.objects.create(
        codigo=next_code(catalog.LIQUIDATION_PREFIX), inspeccion=inspection, lote=lot, marras=inspection.marras,
        precio_remate_unitario=inspection.costo_fabrica_unitario, recibido_por=user, fecha=fecha or timezone.localdate(),
        observaciones=str(observaciones or "").strip()[:500],
    )
    stocks = lock_marra_stock([variant.id for variant, _ in rows])
    for variant, amount in sorted(rows, key=lambda row: row[0].id):
        move_marra(stocks[variant.id], variant, amount, catalog.MARRA_ENTRY, user, f"Marras {entry.codigo} del lote {lot.codigo}", ingreso=entry)
    return entry


def corregibles_available(inspection):
    """Marras corregibles de la inspección que todavía no se han mandado a reproceso (un solo intento por prenda)."""
    corregibles = MarraDetalle.objects.filter(inspeccion=inspection, corregible=True).aggregate(total=Sum("cantidad"))["total"] or 0
    sent = OrdenReproceso.objects.filter(inspeccion=inspection).aggregate(total=Sum("enviadas"))["total"] or 0
    return corregibles - sent


def corregibles_available_many(inspection_ids):
    """`{id de inspección: corregibles sin reprocesar}` para varias inspecciones con dos consultas (sin N+1)."""
    fixable = dict(
        MarraDetalle.objects.filter(inspeccion_id__in=inspection_ids, corregible=True)
        .values("inspeccion_id").annotate(total=Sum("cantidad")).values_list("inspeccion_id", "total")
    )
    sent = dict(
        OrdenReproceso.objects.filter(inspeccion_id__in=inspection_ids)
        .values("inspeccion_id").annotate(total=Sum("enviadas")).values_list("inspeccion_id", "total")
    )
    return {pk: (fixable.get(pk) or 0) - (sent.get(pk) or 0) for pk in inspection_ids}


@transaction.atomic
def create_rework(*, user, inspeccion_id, lineas, responsable, observaciones="", fecha=None):
    """Manda a reparar marras corregibles de una inspección; salen del stock de liquidación."""
    inspection = _locked_inspection(inspeccion_id)
    if not IngresoMarra.objects.filter(inspeccion=inspection).exists():
        fail(f"Primero ingresa a liquidación las marras de la inspección {inspection.codigo}.", "inspeccion")
    who = str(responsable or "").strip()
    if len(who) < 3:
        fail("Escribe quién hace el reproceso.", "responsable")
    lot = inspection.lote
    rows = clean_lines(lineas, lot.orden.referencia_id)
    total = sum(amount for _, amount in rows)
    available = corregibles_available(inspection)
    if total > available:
        fail(
            f"Solo se pueden reprocesar {available} marras corregibles de la inspección {inspection.codigo} "
            f"(cada prenda tiene un solo intento).", "lineas", disponibles=available,
        )
    order = OrdenReproceso.objects.create(
        codigo=next_code(catalog.REWORK_PREFIX), inspeccion=inspection, lote=lot, responsable=who[:120], enviadas=total,
        observaciones=str(observaciones or "").strip()[:500], creada_por=user, fecha=fecha or timezone.localdate(),
    )
    stocks = lock_marra_stock([variant.id for variant, _ in rows])
    for variant, amount in sorted(rows, key=lambda row: row[0].id):
        move_marra(stocks[variant.id], variant, -amount, catalog.MARRA_TO_REWORK, user, f"Reproceso {order.codigo}", reproceso=order)
        ReprocesoLinea.objects.create(reproceso=order, variante=variant, talla=variant.talla, color=variant.color, cantidad=amount)
    return order


@transaction.atomic
def close_rework(*, user, reproceso_id, reparadas, costo_reproceso=None, observaciones=""):
    """Cierra un reproceso: las reparadas vuelven a primera calidad y las demás a liquidación como marra definitiva.

    `reparadas` es un diccionario {variante_id: prendas reparadas} con todas las líneas de la orden.
    """
    from .models import MovimientoTerminado

    order = OrdenReproceso.objects.select_for_update().filter(pk=reproceso_id).first()
    if order is None:
        fail("El reproceso no existe.", "reproceso")
    if order.estado != catalog.REWORK_OPEN:
        fail(f"El reproceso {order.codigo} ya está cerrado.", "reproceso")
    if costo_reproceso is not None and (isinstance(costo_reproceso, bool) or not isinstance(costo_reproceso, int) or costo_reproceso < 0):
        fail("El costo del reproceso debe ser un valor en pesos, cero o más.", "costo_reproceso")
    lines = list(order.lineas.select_related("variante__referencia").order_by("id"))
    given = {int(key): value for key, value in (reparadas or {}).items()}
    if set(given) != {line.variante_id for line in lines}:
        fail("Indica cuántas prendas se repararon en cada talla y color del reproceso.", "reparadas")
    fixed_total = 0
    for line in lines:
        amount = given[line.variante_id]
        if isinstance(amount, bool) or not isinstance(amount, int) or not 0 <= amount <= line.cantidad:
            fail(f"Las reparadas de la talla {line.talla} {line.color} deben estar entre 0 y {line.cantidad}.", "reparadas")
        fixed_total += amount
    good = lock_stock([line.variante_id for line in lines if given[line.variante_id]])
    flawed = lock_marra_stock([line.variante_id for line in lines if given[line.variante_id] < line.cantidad])
    for line in lines:
        fixed = given[line.variante_id]
        line.reparadas = fixed
        line.save(update_fields=["reparadas", "updated_at"])
        if fixed:
            stock = good[line.variante_id]
            before = stock.cantidad
            stock.cantidad = before + fixed
            stock.save(update_fields=["cantidad", "updated_at"])
            MovimientoTerminado.objects.create(
                variante=line.variante, tipo=catalog.ENTRY_REWORK, cantidad=fixed, saldo_antes=before, saldo_despues=stock.cantidad,
                reproceso=order, lote=order.lote, usuario=user, motivo=f"Reparadas en el reproceso {order.codigo}",
            )
        if line.cantidad - fixed:
            move_marra(
                flawed[line.variante_id], line.variante, line.cantidad - fixed, catalog.MARRA_REWORK_FAILED, user,
                f"No reparadas en el reproceso {order.codigo}: marra definitiva", reproceso=order,
            )
    order.estado = catalog.REWORK_CLOSED
    order.reparadas, order.no_reparadas = fixed_total, order.enviadas - fixed_total
    order.costo_reproceso = costo_reproceso
    if observaciones:
        order.observaciones = str(observaciones).strip()[:500]
    order.cerrada_por, order.cerrada_en = user, timezone.now()
    order.save()
    return order


def marra_matrix(reference_id=None):
    """Existencias de liquidación por referencia, talla y color, con el precio de remate de la última valoración."""
    stocks = StockMarra.objects.filter(cantidad__gt=0).select_related("variante__referencia").order_by(
        "variante__referencia__codigo", "variante__color", "variante__talla",
    )
    if reference_id:
        stocks = stocks.filter(variante__referencia_id=reference_id)
    prices = {}
    for row in IngresoMarra.objects.filter(precio_remate_unitario__isnull=False).order_by("fecha", "id").values(
        "lote__orden__referencia_id", "precio_remate_unitario",
    ):
        prices[row["lote__orden__referencia_id"]] = row["precio_remate_unitario"]
    return [{
        "variante": stock.variante_id,
        "referencia": stock.variante.referencia_id,
        "referencia_codigo": stock.variante.referencia.codigo,
        "referencia_nombre": stock.variante.referencia.nombre,
        "talla": stock.variante.talla,
        "color": stock.variante.color,
        "cantidad": stock.cantidad,
        "precio_remate": prices.get(stock.variante.referencia_id),
    } for stock in stocks]


def remate_price(reference_id):
    """Precio de remate sugerido de una referencia: el de su ingreso a liquidación más reciente con valoración completa."""
    row = (
        IngresoMarra.objects.filter(lote__orden__referencia_id=reference_id, precio_remate_unitario__isnull=False)
        .order_by("-fecha", "-id").values_list("precio_remate_unitario", flat=True).first()
    )
    return row
