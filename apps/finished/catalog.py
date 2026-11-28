"""Valores fijos del inventario de producto terminado (HU 6.2 / RF21), nombrados una sola vez."""

FINISHED_VIEW = "producto_terminado.ver"
FINISHED_MANAGE = "producto_terminado.gestionar"  # ingresa producto terminado (Secretaria y Administrador)
FINISHED_ADJUST = "producto_terminado.ajustar"  # corrige descuadres del conteo físico (Secretaria y Administrador)

ENTRY_PREFIX = "IPT"  # no "PT": ese prefijo ya es el de los productos de la categoría Producto terminado del inventario

MAX_ENTRY_LINES = 100  # variantes (talla y color) distintas en un solo ingreso

# Tipo de movimiento del libro de producto terminado. Solo se agregan filas: una corrección es otro movimiento.
# La entrada por producción (HU 6.2) y el ajuste manual (HU 6.3) ya escriben en él; la salida por venta y su anulación (HU 7.1) también.
ENTRY_PRODUCTION = "ENTRADA_PRODUCCION"
ADJUSTMENT = "AJUSTE"
SALE_EXIT = "SALIDA_VENTA"
SALE_RETURN = "DEVOLUCION_VENTA"  # reingreso por anular una factura (HU 7.1)
ENTRY_REWORK = "ENTRADA_REPROCESO"  # marra corregible reparada que vuelve a primera (HU 6.4)
MOVEMENT_TYPES = [
    (ENTRY_PRODUCTION, "Entrada de producción"),
    (ADJUSTMENT, "Ajuste manual"),
    (SALE_EXIT, "Salida por venta"),
    (SALE_RETURN, "Reingreso por anulación de venta"),
    (ENTRY_REWORK, "Entrada por reproceso"),
]
MOVEMENT_TYPE_NAMES = dict(MOVEMENT_TYPES)

# --- Ajuste manual (HU 6.3 / RF22) ---------------------------------------------------------------------------------
ADJUST_PREFIX = "AJT"
MAX_ADJUST_LINES = 200  # variantes distintas en un solo ajuste
MIN_OBSERVATION = 10  # caracteres de la observación, siempre obligatoria
LARGE_ADJUSTMENT = 20  # una línea que cambia MÁS de estas unidades exige más justificación (MSG-ERR-18)
MIN_OBSERVATION_LARGE = 30
OTHER = "OTRO"

# Motivos de un catálogo cerrado, con el signo que admiten: "-" solo resta, "+" solo suma, "+-" ambos.
ADJUST_REASONS = [
    ("ERROR_CONTEO", "Error de conteo", "+-"),
    ("MUESTRA_COMERCIAL", "Muestra comercial", "-"),
    ("PERDIDA", "Pérdida", "-"),
    ("PRENDA_DANADA", "Prenda dañada", "-"),
    ("SOBRANTE", "Sobrante o hallazgo", "+"),
    (OTHER, "Otro", "+-"),
]
ADJUST_REASON_CHOICES = [(code, name) for code, name, _ in ADJUST_REASONS]
ADJUST_REASON_NAMES = dict(ADJUST_REASON_CHOICES)
ADJUST_REASON_SIGNS = {code: sign for code, _, sign in ADJUST_REASONS}

# --- Liquidación de marras y reproceso (HU 6.4 / TE-169) ---------------------------------------------------------------
REWORK_MANAGE = "produccion.gestionar"  # el Jefe de Producción manda a reproceso y lo cierra
REWORK_VIEW = "produccion.ver"
LIQUIDATION_PREFIX = "IML"  # ingreso de marras a liquidación
REWORK_PREFIX = "REP"
REWORK_OPEN = "ABIERTA"
REWORK_CLOSED = "CERRADA"
REWORK_STATES = [(REWORK_OPEN, "En reproceso"), (REWORK_CLOSED, "Cerrada")]
REWORK_STATE_NAMES = dict(REWORK_STATES)

MARRA_ENTRY = "ENTRADA_INSPECCION"  # marras de una inspección repartidas por talla
MARRA_TO_REWORK = "SALIDA_REPROCESO"  # corregibles enviadas a reparar
MARRA_REWORK_FAILED = "RETORNO_REPROCESO"  # no se pudieron reparar: vuelven como marra definitiva
MARRA_SALE = "SALIDA_REMATE"  # venta a precio de remate (HU 7.1)
MARRA_SALE_RETURN = "REINGRESO_REMATE"  # anulación o devolución de una venta de remate
MARRA_MOVEMENT_TYPES = [
    (MARRA_ENTRY, "Entrada desde inspección"),
    (MARRA_TO_REWORK, "Salida a reproceso"),
    (MARRA_REWORK_FAILED, "Retorno de reproceso (no reparada)"),
    (MARRA_SALE, "Venta de remate"),
    (MARRA_SALE_RETURN, "Reingreso por anulación o devolución de remate"),
]
MARRA_MOVEMENT_NAMES = dict(MARRA_MOVEMENT_TYPES)
