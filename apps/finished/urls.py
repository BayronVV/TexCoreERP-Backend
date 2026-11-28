"""Rutas de `/api/terminado/`: ingresos, ajustes, inspecciones por ingresar, existencias y movimientos."""
from django.urls import path

from . import liquidation_views, views

urlpatterns = [
    path("terminado/pendientes/", views.PendientesView.as_view(), name="terminado_pendientes"),
    path("terminado/ingresos/", views.IngresoListCreateView.as_view(), name="terminado_ingresos"),
    path("terminado/ingresos/<int:pk>/", views.IngresoDetailView.as_view(), name="terminado_ingreso"),
    path("terminado/ajustes/", views.AjusteListCreateView.as_view(), name="terminado_ajustes"),
    path("terminado/ajustes/<int:pk>/", views.AjusteDetailView.as_view(), name="terminado_ajuste"),
    path("terminado/metadatos/", views.AjusteMetadatosView.as_view(), name="terminado_metadatos"),
    path("terminado/existencias/", views.ExistenciasView.as_view(), name="terminado_existencias"),
    path("terminado/movimientos/", views.MovimientoListView.as_view(), name="terminado_movimientos"),
    # Liquidación de marras y reproceso (HU 6.4, TE-169)
    path("terminado/liquidacion/pendientes/", liquidation_views.LiquidacionPendientesView.as_view(), name="terminado_liquidacion_pendientes"),
    path("terminado/liquidacion/ingresos/", liquidation_views.LiquidacionIngresoListCreateView.as_view(), name="terminado_liquidacion_ingresos"),
    path("terminado/liquidacion/existencias/", liquidation_views.LiquidacionExistenciasView.as_view(), name="terminado_liquidacion_existencias"),
    path("terminado/liquidacion/movimientos/", liquidation_views.LiquidacionMovimientosView.as_view(), name="terminado_liquidacion_movimientos"),
    path("terminado/reprocesos/reprocesables/", liquidation_views.ReprocesablesView.as_view(), name="terminado_reprocesables"),
    path("terminado/reprocesos/", liquidation_views.ReprocesoListCreateView.as_view(), name="terminado_reprocesos"),
    path("terminado/reprocesos/<int:pk>/cerrar/", liquidation_views.ReprocesoCerrarView.as_view(), name="terminado_reproceso_cerrar"),
]
