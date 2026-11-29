"""Vistas de liquidación de marras y reproceso (HU 6.4, TE-169)."""
from django.db.models import Prefetch, Q
from django.http import Http404
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import serializers, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.core.listing import PAGINATION_PARAMS, paginate_or_limit, parse_int_param

from . import catalog, liquidation
from .models import IngresoMarra, MovimientoMarra, OrdenReproceso, ReprocesoLinea

VIEW_LIQUIDATION = {"GET": catalog.FINISHED_VIEW}
LIQUIDATION_PERMISSIONS = {"GET": catalog.FINISHED_VIEW, "POST": catalog.FINISHED_MANAGE}
REWORK_READ = (catalog.REWORK_VIEW, catalog.FINISHED_VIEW)
REWORK_PERMISSIONS = {"GET": REWORK_READ, "POST": catalog.REWORK_MANAGE}


def _name(user):
    return (user.get_full_name() or user.email) if user else ""


# ------------------------------------------------------------------------------------------------------- serializers

class LineaMarraInputSerializer(serializers.Serializer):
    variante = serializers.IntegerField()
    cantidad = serializers.IntegerField(min_value=1)


class IngresoMarraInputSerializer(serializers.Serializer):
    """Marras de una inspección repartidas por talla y color: la suma debe ser igual a las marras de la inspección."""
    inspeccion = serializers.IntegerField()
    lineas = LineaMarraInputSerializer(many=True)
    observaciones = serializers.CharField(max_length=500, required=False, allow_blank=True, default="")


class IngresoMarraSerializer(serializers.ModelSerializer):
    inspeccion_codigo = serializers.CharField(source="inspeccion.codigo", read_only=True)
    lote_codigo = serializers.CharField(source="lote.codigo", read_only=True)
    referencia_codigo = serializers.CharField(source="lote.orden.referencia.codigo", read_only=True)
    recibido_por_nombre = serializers.SerializerMethodField()
    lineas = serializers.SerializerMethodField()

    class Meta:
        model = IngresoMarra
        fields = [
            "id", "codigo", "inspeccion", "inspeccion_codigo", "lote", "lote_codigo", "referencia_codigo", "marras",
            "precio_remate_unitario", "fecha", "observaciones", "recibido_por_nombre", "lineas", "created_at",
        ]

    def get_recibido_por_nombre(self, obj) -> str:
        return _name(obj.recibido_por)

    def get_lineas(self, obj) -> list[dict]:
        return [{"variante": m.variante_id, "talla": m.variante.talla, "color": m.variante.color, "cantidad": m.cantidad}
                for m in obj.movimientos.all()]


class PendienteLiquidacionSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    codigo = serializers.CharField()
    fecha = serializers.DateField()
    lote = serializers.IntegerField(source="lote_id")
    lote_codigo = serializers.CharField(source="lote.codigo")
    referencia = serializers.IntegerField(source="lote.orden.referencia_id")
    referencia_codigo = serializers.CharField(source="lote.orden.referencia.codigo")
    marras = serializers.IntegerField()
    precio_remate_unitario = serializers.IntegerField(source="costo_fabrica_unitario", allow_null=True)
    variantes = serializers.SerializerMethodField()

    def get_variantes(self, obj) -> list[dict]:
        variants = self.context.get("variantes", {}).get(obj.lote.orden.referencia_id, [])
        return [{"id": v.id, "talla": v.talla, "color": v.color} for v in variants]


class ExistenciaMarraSerializer(serializers.Serializer):
    variante = serializers.IntegerField()
    referencia = serializers.IntegerField()
    referencia_codigo = serializers.CharField()
    referencia_nombre = serializers.CharField()
    talla = serializers.CharField()
    color = serializers.CharField()
    cantidad = serializers.IntegerField()
    precio_remate = serializers.IntegerField(allow_null=True)


class MovimientoMarraSerializer(serializers.ModelSerializer):
    tipo_nombre = serializers.CharField(source="get_tipo_display", read_only=True)
    referencia_codigo = serializers.CharField(source="variante.referencia.codigo", read_only=True)
    talla = serializers.CharField(source="variante.talla", read_only=True)
    color = serializers.CharField(source="variante.color", read_only=True)
    documento = serializers.SerializerMethodField()
    usuario_nombre = serializers.SerializerMethodField()

    class Meta:
        model = MovimientoMarra
        fields = [
            "id", "created_at", "tipo", "tipo_nombre", "referencia_codigo", "talla", "color", "cantidad", "saldo_antes", "saldo_despues",
            "documento", "motivo", "usuario_nombre",
        ]

    def get_documento(self, obj) -> str:
        for link in (obj.ingreso, obj.reproceso, obj.factura):
            if link is not None:
                return getattr(link, "codigo", None) or getattr(link, "numero", "")
        return ""

    def get_usuario_nombre(self, obj) -> str:
        return _name(obj.usuario)


class ReprocesoInputSerializer(serializers.Serializer):
    """Marras corregibles a reparar, por talla y color (a lo sumo las corregibles de la inspección; un solo intento)."""
    inspeccion = serializers.IntegerField()
    responsable = serializers.CharField(max_length=120)
    lineas = LineaMarraInputSerializer(many=True)
    observaciones = serializers.CharField(max_length=500, required=False, allow_blank=True, default="")


class CierreLineaSerializer(serializers.Serializer):
    variante = serializers.IntegerField()
    reparadas = serializers.IntegerField(min_value=0)


class CierreReprocesoInputSerializer(serializers.Serializer):
    """Resultado del reproceso: reparadas por talla (vuelven a primera); el resto queda como marra definitiva."""
    lineas = CierreLineaSerializer(many=True)

    def validate_lineas(self, value):
        variants = [line["variante"] for line in value]
        if len(variants) != len(set(variants)):
            raise serializers.ValidationError("Una talla y color no puede repetirse en el cierre.")
        return value
    costo_reproceso = serializers.IntegerField(min_value=0, required=False, allow_null=True, help_text="Gasto en pesos (opcional)")
    observaciones = serializers.CharField(max_length=500, required=False, allow_blank=True, default="")


class ReprocesoLineaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReprocesoLinea
        fields = ["variante", "talla", "color", "cantidad", "reparadas"]


class ReprocesoSerializer(serializers.ModelSerializer):
    estado_nombre = serializers.CharField(source="get_estado_display", read_only=True)
    inspeccion_codigo = serializers.CharField(source="inspeccion.codigo", read_only=True)
    lote_codigo = serializers.CharField(source="lote.codigo", read_only=True)
    referencia_codigo = serializers.CharField(source="lote.orden.referencia.codigo", read_only=True)
    creada_por_nombre = serializers.SerializerMethodField()
    cerrada_por_nombre = serializers.SerializerMethodField()
    lineas = ReprocesoLineaSerializer(many=True, read_only=True)

    class Meta:
        model = OrdenReproceso
        fields = [
            "id", "codigo", "estado", "estado_nombre", "inspeccion", "inspeccion_codigo", "lote", "lote_codigo", "referencia_codigo",
            "responsable", "enviadas", "reparadas", "no_reparadas", "costo_reproceso", "observaciones", "fecha", "creada_por_nombre",
            "cerrada_por_nombre", "cerrada_en", "lineas",
        ]

    def get_creada_por_nombre(self, obj) -> str:
        return _name(obj.creada_por)

    def get_cerrada_por_nombre(self, obj) -> str:
        return _name(obj.cerrada_por)


class ReprocesableSerializer(serializers.Serializer):
    """Inspección con marras corregibles ya en liquidación que todavía pueden repararse."""
    inspeccion = serializers.IntegerField()
    codigo = serializers.CharField()
    lote_codigo = serializers.CharField()
    referencia = serializers.IntegerField()
    referencia_codigo = serializers.CharField()
    disponibles = serializers.IntegerField()


# ------------------------------------------------------------------------------------------------------------ vistas

def entries():
    return IngresoMarra.objects.select_related("inspeccion", "lote__orden__referencia", "recibido_por").prefetch_related(
        Prefetch("movimientos", queryset=MovimientoMarra.objects.select_related("variante").order_by("id"))
    )


def reworks():
    return OrdenReproceso.objects.select_related(
        "inspeccion", "lote__orden__referencia", "creada_por", "cerrada_por",
    ).prefetch_related(Prefetch("lineas", queryset=ReprocesoLinea.objects.order_by("id")))


@extend_schema(tags=["producto-terminado"])
class LiquidacionPendientesView(APIView):
    """Inspecciones con marras que todavía no entraron a liquidación."""
    required_permissions = VIEW_LIQUIDATION

    @extend_schema(summary="Marras por ingresar a liquidación", responses={200: PendienteLiquidacionSerializer(many=True)})
    def get(self, request):
        from .services import variants_of

        pending = list(liquidation.pending_liquidations())
        variants = variants_of({row.lote.orden.referencia_id for row in pending})  # una sola consulta para todas
        return Response(PendienteLiquidacionSerializer(pending, many=True, context={"variantes": variants}).data)


@extend_schema(tags=["producto-terminado"])
class LiquidacionIngresoListCreateView(APIView):
    """Ingresos de marras a liquidación (una sola vez por inspección)."""
    required_permissions = LIQUIDATION_PERMISSIONS

    @extend_schema(summary="Listar los ingresos de marras", parameters=[*PAGINATION_PARAMS], responses={200: IngresoMarraSerializer(many=True)})
    def get(self, request):
        return paginate_or_limit(entries(), request, IngresoMarraSerializer)

    @extend_schema(summary="Ingresar las marras de una inspección a liquidación", request=IngresoMarraInputSerializer,
                   responses={201: IngresoMarraSerializer})
    def post(self, request):
        data = IngresoMarraInputSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        values = data.validated_data
        entry = liquidation.register_marras_entry(
            user=request.user, inspeccion_id=values["inspeccion"], lineas=[dict(line) for line in values["lineas"]],
            observaciones=values.get("observaciones", ""),
        )
        return Response(IngresoMarraSerializer(entries().get(pk=entry.pk)).data, status=status.HTTP_201_CREATED)


@extend_schema(tags=["producto-terminado"])
class LiquidacionExistenciasView(APIView):
    """Existencias de liquidación por referencia, talla y color, con el precio de remate sugerido."""
    required_permissions = {"GET": (catalog.FINISHED_VIEW, "ventas.ver", catalog.REWORK_VIEW)}

    @extend_schema(summary="Existencias de marras", parameters=[OpenApiParameter("referencia", int, description="Id de la referencia")],
                   responses={200: ExistenciaMarraSerializer(many=True)})
    def get(self, request):
        reference = parse_int_param(request.query_params, "referencia", minimum=1)
        return Response(ExistenciaMarraSerializer(liquidation.marra_matrix(reference), many=True).data)


@extend_schema(tags=["producto-terminado"])
class LiquidacionMovimientosView(APIView):
    """Libro de movimientos de liquidación (solo lectura)."""
    required_permissions = VIEW_LIQUIDATION

    @extend_schema(summary="Movimientos de marras", parameters=[*PAGINATION_PARAMS, OpenApiParameter("q", str)],
                   responses={200: MovimientoMarraSerializer(many=True)})
    def get(self, request):
        rows = MovimientoMarra.objects.select_related("variante__referencia", "ingreso", "reproceso", "factura", "usuario")
        q = (request.query_params.get("q") or "").strip()
        if q:
            rows = rows.filter(
                Q(variante__referencia__codigo__icontains=q) | Q(ingreso__codigo__icontains=q) | Q(reproceso__codigo__icontains=q)
                | Q(factura__numero__icontains=q)
            )
        return paginate_or_limit(rows, request, MovimientoMarraSerializer)


@extend_schema(tags=["producto-terminado"])
class ReprocesablesView(APIView):
    """Inspecciones con marras corregibles en liquidación que todavía pueden mandarse a reproceso."""
    required_permissions = {"GET": REWORK_READ}

    @extend_schema(summary="Marras corregibles por reprocesar", responses={200: ReprocesableSerializer(many=True)})
    def get(self, request):
        rows = []
        entries = list(IngresoMarra.objects.select_related("inspeccion", "lote__orden__referencia").order_by("fecha", "id"))
        available_by = liquidation.corregibles_available_many([entry.inspeccion_id for entry in entries])
        for entry in entries:
            available = available_by.get(entry.inspeccion_id, 0)
            if available > 0:
                rows.append({
                    "inspeccion": entry.inspeccion_id, "codigo": entry.inspeccion.codigo, "lote_codigo": entry.lote.codigo,
                    "referencia": entry.lote.orden.referencia_id, "referencia_codigo": entry.lote.orden.referencia.codigo,
                    "disponibles": available,
                })
        return Response(ReprocesableSerializer(rows, many=True).data)


@extend_schema(tags=["producto-terminado"])
class ReprocesoListCreateView(APIView):
    """Órdenes de reproceso: lista y envío de marras corregibles a reparar."""
    required_permissions = REWORK_PERMISSIONS

    @extend_schema(summary="Listar los reprocesos", parameters=[*PAGINATION_PARAMS, OpenApiParameter("estado", str)],
                   responses={200: ReprocesoSerializer(many=True)})
    def get(self, request):
        rows = reworks()
        state = (request.query_params.get("estado") or "").strip().upper()
        if state:
            rows = rows.filter(estado=state)
        return paginate_or_limit(rows, request, ReprocesoSerializer)

    @extend_schema(summary="Mandar marras corregibles a reproceso", request=ReprocesoInputSerializer, responses={201: ReprocesoSerializer})
    def post(self, request):
        data = ReprocesoInputSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        values = data.validated_data
        order = liquidation.create_rework(
            user=request.user, inspeccion_id=values["inspeccion"], lineas=[dict(line) for line in values["lineas"]],
            responsable=values["responsable"], observaciones=values.get("observaciones", ""),
        )
        return Response(ReprocesoSerializer(reworks().get(pk=order.pk)).data, status=status.HTTP_201_CREATED)


@extend_schema(tags=["producto-terminado"])
class ReprocesoCerrarView(APIView):
    """Cierra un reproceso: reparadas a primera calidad, el resto a liquidación como marra definitiva."""
    required_permissions = {"POST": catalog.REWORK_MANAGE}

    @extend_schema(summary="Cerrar un reproceso", request=CierreReprocesoInputSerializer, responses={200: ReprocesoSerializer})
    def post(self, request, pk):
        data = CierreReprocesoInputSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        values = data.validated_data
        if not OrdenReproceso.objects.filter(pk=pk).exists():
            raise Http404("El reproceso no existe.")
        order = liquidation.close_rework(
            user=request.user, reproceso_id=pk, reparadas={line["variante"]: line["reparadas"] for line in values["lineas"]},
            costo_reproceso=values.get("costo_reproceso"), observaciones=values.get("observaciones", ""),
        )
        return Response(ReprocesoSerializer(reworks().get(pk=order.pk)).data)
