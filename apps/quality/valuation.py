"""Valoración de la inspección (HU 6.4, TE-169): costo de fábrica por prenda, costo por apta y precio de remate de las marras.

Política acordada con el PO (03/11/2026):

- **Costo de fábrica por prenda** = materiales y mano de obra del lote ÷ prendas **enviadas** a lavandería, más el servicio de
  lavandería ÷ prendas recibidas conformes. Es el costo real de liquidación (HU 4.6) más el lavado (TE-58).
- El costo de lo inspeccionado (fábrica por prenda × prendas recibidas) se **absorbe en las aptas**: costo por apta = ese costo ÷ aptas.
- Cada marra, corregible o incorregible, queda con **valor en libros 0** y un **precio de remate** = costo de fábrica por prenda. Lo
  que se cobre por ella es **recuperación** y no baja el costo de las aptas.
- Si falta una tarifa de mano de obra o el costo de un material, la valoración queda **incompleta**: se registra con el aviso y sin
  montos (no se inventan valores).

Los montos son pesos enteros, redondeados mitad hacia arriba (como el costo de fábrica de la HU 4.7).
"""
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

from apps.production import costing

ONE_PESO = Decimal("1")


def pesos(value):
    return int(Decimal(value).quantize(ONE_PESO, rounding=ROUND_HALF_UP))


@dataclass
class Valuation:
    costo_fabrica_unitario: int | None = None
    costo_apta: int | None = None
    valor_remate_total: int | None = None
    completo: bool = False
    advertencias: list[str] = field(default_factory=list)


def value_inspection(lot, reception, aptas, marras):
    """Valora la inspección de `lot` con su recepción de lavandería (`RecepcionLote`)."""
    summary = costing.calculate_order_costs(lot.orden)
    warnings = list(summary["advertencias"])
    lot_row = next((row for row in summary["mano_obra"]["por_lote"] if row["lote"] == lot.id), None)
    sent = int(reception.cantidad_enviada or 0)
    received = int(reception.cantidad_recibida_conforme or 0)
    if lot_row is None or sent < 1 or received < 1:
        return Valuation(advertencias=warnings or ["El lote no tiene datos de producción para valorarlo."])
    if any(stage["sin_tarifa"] for stage in lot_row["etapas"]):
        missing = sorted({stage["etapa_nombre"] for stage in lot_row["etapas"] if stage["sin_tarifa"]})
        warnings += [f"Falta la tarifa de la etapa {name}." for name in missing if f"Falta la tarifa de la etapa {name}." not in warnings]
    if warnings:
        return Valuation(advertencias=warnings)

    production = Decimal(lot_row["materiales_asignados"]) + Decimal(lot_row["total"])
    rate = reception.remision_lote.receta.tarifa_sugerida if reception.remision_lote.receta_id else Decimal("0")
    laundry = Decimal(received) * Decimal(rate)
    unit = production / Decimal(sent) + laundry / Decimal(received)
    unit_pesos = pesos(unit)
    per_good = pesos(unit * Decimal(received) / Decimal(aptas)) if aptas else None
    if not aptas:
        warnings.append("No hubo aptas: el costo del lote no se reparte en ninguna prenda vendible.")
    return Valuation(
        costo_fabrica_unitario=unit_pesos, costo_apta=per_good, valor_remate_total=unit_pesos * marras,
        completo=not warnings, advertencias=warnings,
    )
