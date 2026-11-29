# Acta del cambio de alcance del Sprint 3 (TE-189, H08)

Registro de decisión (formato ADR ligero: contexto, decisión y consecuencias). Los registros de este tipo no se borran: si una decisión
cambia, se escribe otra acta que la reemplaza.

| Campo | Valor |
|---|---|
| Sprint | TE Sprint 3 (20/10/2026 – 10/11/2026) |
| Fecha del cambio | 20/10/2026, 19:40 (historial de Jira de TE-62 a TE-65) |
| Registró el cambio en Jira | Bayron Vargas (administrador del tablero) |
| Decidió | **Por confirmar con el equipo** (en Jira solo consta quién lo registró) |
| Alcance planeado | 14 puntos: TE-57 y TE-58 (vienen del Sprint 2), TE-59, TE-60 y TE-61 |
| Alcance agregado | **21 puntos**: TE-62 (8), TE-63 (5), TE-64 (3) y TE-65 (5), la épica de Comercialización y Analítica completa |
| Alcance final | 35 puntos (+150 % sobre lo planeado) |

## Contexto

- **Velocidad:** los Sprints 1 y 2 entregaron 35 y 37 puntos, así que un compromiso de 14 dejaba al equipo con capacidad libre.
- **Plazo:** el proyecto tiene una fecha fija (cuatro sprints). La épica de comercialización (facturación, guías, cartera y reportes) era
  la última del producto y quedaba poco calendario para ella.
- **Motivo declarado por el equipo:** _por completar en la reunión de cierre_.
- **Lo que no se hizo:** el cambio entró el mismo día del arranque del sprint, pero sin redefinir el Sprint Goal ni dejar constancia
  escrita. Esa falta de registro es lo que señala el hallazgo H08.

## Decisión

Agregar TE-62 a TE-65 al Sprint 3 el día de su inicio, para completar el flujo de venta → envío → recaudo → reporte antes del Sprint 4.

## Consecuencias

- **Lo entregado:** las 9 historias quedaron en «Listo» (35 puntos), pero solo 5 de 9 entraron por PR propio e integración en `main`
  (ver el [registro de aceptación](registro-de-aceptacion.md)). TE-57 y TE-58 entraron por merge directo, y TE-64 y TE-65 dentro del PR
  de otra historia. La revisión de esas cuatro historias se cerró de forma retroactiva ([revisión](revision-retroactiva.md)).
- **Lo que apareció después:** la auditoría del 08/11 encontró 59 hallazgos, varios de severidad alta en lo agregado: conciliación sin
  guía (B-01) y permiso del Vendedor para conciliar (B-11), entre otros. Se resolvieron en el Sprint 4 (TE-172, TE-173, TE-179 a
  TE-181); ver la [deuda clasificada](deuda-tecnica-clasificada.md).
- **Lo que cambió en la gestión:** desde entonces rige la [regla para cambios de alcance](regla-cambios-de-alcance.md) y el compromiso se
  calcula con la [capacidad real](capacidad-y-compromiso.md).
