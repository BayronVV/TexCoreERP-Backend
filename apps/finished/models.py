"""
Inventario de producto terminado (HU 6.2 / RF21). Nombres de tabla en español y borrado lógico en todo
(ver docs/convenciones-base-de-datos.md).

- StockTerminado: cuántas prendas de primera calidad hay de cada variante (referencia, color y talla). Nunca es negativo.
- MovimientoTerminado: el libro del stock. Solo se agregan filas; cada una guarda el saldo antes y después. El saldo y su
  movimiento se escriben siempre en la misma transacción, así que el saldo siempre es la suma del libro.
- AjusteTerminado y AjusteLinea (HU 6.3): el comprobante inalterable de una corrección manual del stock contra el conteo físico.
- IngresoTerminado e IngresoLinea: el ingreso de las aptas de una inspección (HU 6.1), repartidas por talla. Una inspección
  se ingresa una sola vez. Las marras no entran a este saldo.
"""
from django.conf import settings
from django.db import models
from django.db.models import F, Q

from apps.core.models import AppendOnlyModel, BaseModel

from . import catalog


class StockTerminado(BaseModel):
    """Prendas de primera calidad disponibles de una variante."""
    variante = models.ForeignKey("references.Variante", on_delete=models.PROTECT, related_name="stock")
    cantidad = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "terminado_stock"
        ordering = ["variante_id"]
        constraints = [
            models.UniqueConstraint(fields=["variante"], condition=Q(deleted_at__isnull=True), name="uq_terminado_stock_variante"),
        ]

    def __str__(self):
        return f"{self.variante_id}: {self.cantidad}"


class IngresoTerminado(BaseModel):
    """Ingreso de las aptas de un lote inspeccionado al inventario final, repartidas por talla."""
    codigo = models.CharField(max_length=20)
    inspeccion = models.ForeignKey("quality.Inspeccion", on_delete=models.PROTECT, related_name="ingresos")
    lote = models.ForeignKey("production.Lote", on_delete=models.PROTECT, related_name="ingresos_terminado")
    aptas = models.PositiveIntegerField(help_text="Aptas de la inspección: lo que se ingresa, tal como estaban al ingresar")
    ubicacion = models.CharField(max_length=80, blank=True, help_text="Dónde queda en la bodega (texto libre, opcional)")
    observaciones = models.CharField(max_length=500, blank=True)
    recibido_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", null=True)
    fecha = models.DateField()

    class Meta:
        db_table = "terminado_ingreso"
        ordering = ["-created_at", "-id"]
        constraints = [
            models.UniqueConstraint(fields=["codigo"], condition=Q(deleted_at__isnull=True), name="uq_terminado_ingreso_codigo_activo"),
            models.UniqueConstraint(fields=["inspeccion"], condition=Q(deleted_at__isnull=True), name="uq_terminado_ingreso_inspeccion"),
            models.CheckConstraint(condition=Q(aptas__gte=1), name="ck_terminado_ingreso_aptas"),
        ]
        indexes = [models.Index(fields=["fecha"], name="ix_terminado_ingreso_fecha")]

    def __str__(self):
        return self.codigo


class IngresoLinea(BaseModel):
    """Cuántas prendas de una variante entraron en un ingreso. Guarda talla y color tal como estaban."""
    ingreso = models.ForeignKey(IngresoTerminado, on_delete=models.PROTECT, related_name="lineas")
    variante = models.ForeignKey("references.Variante", on_delete=models.PROTECT, related_name="+")
    talla = models.CharField(max_length=10)
    color = models.CharField(max_length=60)
    cantidad = models.PositiveIntegerField()
    planificada = models.PositiveIntegerField(null=True, blank=True, help_text="Lo planificado de esa variante en el lote (dato, no regla)")

    class Meta:
        db_table = "terminado_ingreso_linea"
        ordering = ["ingreso_id", "id"]
        constraints = [
            models.UniqueConstraint(fields=["ingreso", "variante"], condition=Q(deleted_at__isnull=True), name="uq_terminado_linea_variante"),
            models.CheckConstraint(condition=Q(cantidad__gte=1), name="ck_terminado_linea_cantidad"),
        ]


class AjusteTerminado(BaseModel):
    """Comprobante de un ajuste manual: quién corrigió qué contra el conteo físico, cuándo y por qué. No se edita ni se borra."""
    codigo = models.CharField(max_length=20)
    motivo = models.CharField(max_length=20, choices=catalog.ADJUST_REASON_CHOICES)
    observacion = models.CharField(max_length=500)
    realizado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", null=True)
    fecha = models.DateField()
    token = models.UUIDField(help_text="Lo genera el formulario: el mismo token no ajusta dos veces (doble clic o reintento)")
    unidades_faltantes = models.PositiveIntegerField(help_text="Suma de lo que faltaba (nunca se netea contra los sobrantes)")
    unidades_sobrantes = models.PositiveIntegerField(help_text="Suma de lo que sobraba")

    class Meta:
        db_table = "terminado_ajuste"
        ordering = ["-created_at", "-id"]
        constraints = [
            models.UniqueConstraint(fields=["codigo"], condition=Q(deleted_at__isnull=True), name="uq_terminado_ajuste_codigo_activo"),
            models.UniqueConstraint(fields=["token"], name="uq_terminado_ajuste_token"),
            models.CheckConstraint(condition=~Q(observacion=""), name="ck_terminado_ajuste_observacion"),
        ]
        indexes = [models.Index(fields=["fecha"], name="ix_terminado_ajuste_fecha")]

    def __str__(self):
        return self.codigo


class AjusteLinea(BaseModel):
    """Una variante corregida: lo que decía el sistema, lo que se contó y la diferencia. Guarda talla y color tal como estaban."""
    ajuste = models.ForeignKey(AjusteTerminado, on_delete=models.PROTECT, related_name="lineas")
    variante = models.ForeignKey("references.Variante", on_delete=models.PROTECT, related_name="+")
    talla = models.CharField(max_length=10)
    color = models.CharField(max_length=60)
    stock_antes = models.PositiveIntegerField()
    stock_contado = models.PositiveIntegerField()
    diferencia = models.IntegerField(help_text="Contado menos el stock anterior: negativa si faltaba, positiva si sobraba")

    class Meta:
        db_table = "terminado_ajuste_linea"
        ordering = ["ajuste_id", "id"]
        constraints = [
            models.UniqueConstraint(fields=["ajuste", "variante"], condition=Q(deleted_at__isnull=True), name="uq_terminado_ajuste_linea_variante"),
            models.CheckConstraint(condition=~Q(diferencia=0), name="ck_terminado_ajuste_linea_diferencia"),
            models.CheckConstraint(condition=Q(diferencia=F("stock_contado") - F("stock_antes")), name="ck_terminado_ajuste_linea_cuadra"),
        ]


class MovimientoTerminado(AppendOnlyModel):
    """Una fila del libro del stock: de cuánto a cuánto pasó el saldo de una variante y por qué."""
    variante = models.ForeignKey("references.Variante", on_delete=models.PROTECT, related_name="movimientos_terminado")
    tipo = models.CharField(max_length=20, choices=catalog.MOVEMENT_TYPES)
    cantidad = models.IntegerField(help_text="Con signo: positiva suma al saldo y negativa lo resta")
    saldo_antes = models.PositiveIntegerField()
    saldo_despues = models.PositiveIntegerField()
    ingreso = models.ForeignKey(IngresoTerminado, on_delete=models.PROTECT, related_name="movimientos", null=True, blank=True)
    ajuste = models.ForeignKey(AjusteTerminado, on_delete=models.PROTECT, related_name="movimientos", null=True, blank=True)
    factura = models.ForeignKey("sales.FacturaVenta", on_delete=models.PROTECT, related_name="movimientos", null=True, blank=True)
    lote = models.ForeignKey("production.Lote", on_delete=models.PROTECT, related_name="+", null=True, blank=True)
    reproceso = models.ForeignKey(
        "finished.OrdenReproceso", on_delete=models.PROTECT, related_name="movimientos_terminado", null=True, blank=True,
    )
    usuario =models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", null=True)
    motivo = models.CharField(max_length=255, blank=True)

    class Meta:
        db_table = "terminado_movimiento"
        ordering = ["-created_at", "-id"]
        constraints = [
            models.CheckConstraint(condition=~Q(cantidad=0), name="ck_terminado_movimiento_cantidad"),
            models.CheckConstraint(condition=Q(saldo_despues=F("saldo_antes") + F("cantidad")), name="ck_terminado_movimiento_saldo"),
        ]
        indexes = [models.Index(fields=["variante", "-created_at"], name="ix_terminado_mov_variante")]


# --- Liquidación de marras y reproceso (HU 6.4 / TE-169) ---------------------------------------------------------------

class StockMarra(BaseModel):
    """Marras disponibles para remate de una variante (stock de liquidación, separado del vendible). Nunca es negativo."""
    variante = models.ForeignKey("references.Variante", on_delete=models.PROTECT, related_name="stock_marra")
    cantidad = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "terminado_stock_marra"
        ordering = ["variante_id"]
        constraints = [
            models.UniqueConstraint(fields=["variante"], condition=Q(deleted_at__isnull=True), name="uq_terminado_stock_marra_variante"),
        ]

    def __str__(self):
        return f"{self.variante_id}: {self.cantidad}"


class IngresoMarra(BaseModel):
    """Ingreso de las marras de una inspección a liquidación, repartidas por talla (una sola vez por inspección)."""
    codigo = models.CharField(max_length=20)
    inspeccion = models.ForeignKey("quality.Inspeccion", on_delete=models.PROTECT, related_name="ingresos_marra")
    lote = models.ForeignKey("production.Lote", on_delete=models.PROTECT, related_name="ingresos_marra")
    marras = models.PositiveIntegerField()
    precio_remate_unitario = models.PositiveBigIntegerField(null=True, blank=True, help_text="Copia de la valoración de la inspección")
    recibido_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", null=True)
    fecha = models.DateField()
    observaciones = models.CharField(max_length=500, blank=True)

    class Meta:
        db_table = "terminado_ingreso_marra"
        ordering = ["-created_at", "-id"]
        constraints = [
            models.UniqueConstraint(fields=["codigo"], condition=Q(deleted_at__isnull=True), name="uq_terminado_ingreso_marra_codigo"),
            models.UniqueConstraint(
                fields=["inspeccion"], condition=Q(deleted_at__isnull=True), name="uq_terminado_ingreso_marra_inspeccion",
            ),
            models.CheckConstraint(condition=Q(marras__gte=1), name="ck_terminado_ingreso_marra_cantidad"),
        ]

    def __str__(self):
        return self.codigo


class OrdenReproceso(BaseModel):
    """Envío de marras corregibles de una inspección a reparar (un solo intento) y su resultado."""
    codigo = models.CharField(max_length=20)
    inspeccion = models.ForeignKey("quality.Inspeccion", on_delete=models.PROTECT, related_name="reprocesos")
    lote = models.ForeignKey("production.Lote", on_delete=models.PROTECT, related_name="reprocesos")
    estado = models.CharField(max_length=10, choices=catalog.REWORK_STATES, default=catalog.REWORK_OPEN)
    responsable = models.CharField(max_length=120)
    enviadas = models.PositiveIntegerField()
    reparadas = models.PositiveIntegerField(null=True, blank=True)
    no_reparadas = models.PositiveIntegerField(null=True, blank=True)
    costo_reproceso = models.PositiveBigIntegerField(null=True, blank=True, help_text="Gasto del reproceso en pesos (no revalúa las aptas)")
    observaciones = models.CharField(max_length=500, blank=True)
    creada_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", null=True)
    fecha = models.DateField()
    cerrada_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", null=True, blank=True)
    cerrada_en = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "terminado_reproceso"
        ordering = ["-created_at", "-id"]
        constraints = [
            models.UniqueConstraint(fields=["codigo"], condition=Q(deleted_at__isnull=True), name="uq_terminado_reproceso_codigo"),
            models.CheckConstraint(condition=Q(enviadas__gte=1), name="ck_terminado_reproceso_enviadas"),
            models.CheckConstraint(
                condition=Q(estado=catalog.REWORK_OPEN) | Q(enviadas=F("reparadas") + F("no_reparadas")),
                name="ck_terminado_reproceso_resultado",
            ),
        ]

    def __str__(self):
        return self.codigo


class ReprocesoLinea(BaseModel):
    """Prendas de una talla y color enviadas a reproceso y cuántas se repararon."""
    reproceso = models.ForeignKey(OrdenReproceso, on_delete=models.PROTECT, related_name="lineas")
    variante = models.ForeignKey("references.Variante", on_delete=models.PROTECT, related_name="+")
    talla = models.CharField(max_length=10)
    color = models.CharField(max_length=60)
    cantidad = models.PositiveIntegerField()
    reparadas = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        db_table = "terminado_reproceso_linea"
        ordering = ["reproceso_id", "id"]
        constraints = [
            models.UniqueConstraint(
                fields=["reproceso", "variante"], condition=Q(deleted_at__isnull=True), name="uq_terminado_reproceso_variante",
            ),
            models.CheckConstraint(condition=Q(cantidad__gte=1), name="ck_terminado_reproceso_linea_cantidad"),
            models.CheckConstraint(
                condition=Q(reparadas__isnull=True) | Q(reparadas__lte=F("cantidad")), name="ck_terminado_reproceso_linea_reparadas",
            ),
        ]


class MovimientoMarra(AppendOnlyModel):
    """Libro del stock de liquidación. Solo se agregan filas; cada una guarda el saldo antes y después (TE-188)."""
    variante = models.ForeignKey("references.Variante", on_delete=models.PROTECT, related_name="movimientos_marra")
    tipo = models.CharField(max_length=20, choices=catalog.MARRA_MOVEMENT_TYPES)
    cantidad = models.IntegerField(help_text="Con signo: positiva suma al saldo y negativa lo resta")
    saldo_antes = models.PositiveIntegerField()
    saldo_despues = models.PositiveIntegerField()
    ingreso = models.ForeignKey(IngresoMarra, on_delete=models.PROTECT, related_name="movimientos", null=True, blank=True)
    reproceso = models.ForeignKey(OrdenReproceso, on_delete=models.PROTECT, related_name="movimientos_marra", null=True, blank=True)
    factura = models.ForeignKey("sales.FacturaVenta", on_delete=models.PROTECT, related_name="movimientos_marra", null=True, blank=True)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+", null=True)
    motivo = models.CharField(max_length=255, blank=True)

    class Meta:
        db_table = "terminado_movimiento_marra"
        ordering = ["-created_at", "-id"]
        constraints = [
            models.CheckConstraint(condition=~Q(cantidad=0), name="ck_terminado_movimiento_marra_cantidad"),
            models.CheckConstraint(
                condition=Q(saldo_despues=F("saldo_antes") + F("cantidad")), name="ck_terminado_movimiento_marra_saldo",
            ),
        ]
        indexes = [models.Index(fields=["variante", "-created_at"], name="ix_marra_mov_variante")]
