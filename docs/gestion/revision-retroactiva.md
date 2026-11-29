# Revisión retroactiva y posterior al merge (TE-186)

**TE-57, TE-58, TE-64 y TE-65 llegaron a `main` sin PR propio.** TE-57 y TE-58 entraron por merge directo; TE-64 y TE-65 llegaron dentro
del PR de otra historia. Además, ningún PR fusionado en el proyecto tiene una aprobación registrada en GitHub, y GitHub no permite aprobar
un PR que ya se fusionó.

Por eso la revisión se documenta aquí, al estilo de una revisión posterior al commit:

- **Quién revisa:** alguien distinto del autor.
- **Qué revisa:** los commits ya integrados.
- **Qué deja registrado:** fecha, hallazgos y una decisión: **APROBADA**, **OBSERVACIONES** (se corrige en un PR nuevo enlazado) o
  **REVERTIR**.
- **Dónde:** el resultado se pasa a `tools/dod/historias.json` (campo `revision`) y el [registro](registro-de-aceptacion.md) lo refleja.
  Más adelante se copia como comentario en la historia de Jira.

## Paquetes de revisión de las historias sin PR propio

Revisor: **Adrián Ortiz**, que no es autor de ninguna de las cuatro.

| Historia | Commits (repositorio) | Tamaño | Pruebas que la cubren | Qué revisar |
|---|---|---|---|---|
| **TE-57** · HU 5.1 Remisión a lavandería | `a8e803f` (backend), `5636595` y `b1a5604` (frontend) — Bayron Vargas | 922 + 1.963 líneas | `apps/production/test_remisiones.py` | El lote viaja completo y queda «en tránsito»; consecutivo `REM-LAV`; permisos de lavandería; desde TE-172, sin datos simulados en la pantalla |
| **TE-58** · HU 5.2 Recepción de lavandería | `28e3625` (backend), `4c29813` (frontend) — Bayron Vargas | 951 + 1.673 líneas | `test_recepcion_lavanderia.py`, `laundryReception.test.js` | Cotejo exacto (conformes + merma + dañadas = enviadas), liquidación de pérdidas, bloqueo de fila y conservación de la cantidad original (TE-172) |
| **TE-64** · HU 7.3 Pagos contraentrega | `2d28334` (backend), `fe3140e` (frontend) — Bayron Vargas | 460 + 843 líneas | `apps/sales/test_ventas.py`, `apps/shipping/test_cartera_guias.py`, `sales.test.js` | Estados de cobro, una sola caja, movimiento de cartera de solo inserción; desde TE-173, pago solo con guía entregada y permiso `ventas.conciliar` |
| **TE-65** · HU 7.4 Reportes gerenciales | `f5977be` (backend), `a8bf1f0` (frontend) — Bayron Vargas | 829 + 1.301 líneas | `apps/reports/test_reportes.py`, `reports.test.js` | Vistas materializadas y su refresco (TE-181), KPI calculados en el servidor, exportación Excel/CSV, permisos `reportes.*` |

Para revisar un commit: `git show --stat <commit>` y luego `git show <commit>` en el repositorio correspondiente. Las pruebas citadas
corren con `python manage.py test <módulo>` o `npm test`.

## Revisión posterior de las demás historias

Las otras historias de los Sprints 3 y 4 sí tienen PR propio, pero sin aprobación. Su revisión posterior la hace alguien distinto de
quien abrió el PR:

| Autor de los PR | Historias | Revisor |
|---|---|---|
| Bayron Vargas | TE-170, TE-171, TE-172, TE-174, TE-177, TE-178 | Adrián Ortiz |
| Adrián Ortiz | TE-59, TE-60, TE-61, TE-62, TE-63, TE-169, TE-175, TE-176 | Bayron Vargas (un comentario «Revisión posterior» en cada PR) |
| Ambos | TE-173, TE-184 | Cada uno revisa los PR del otro |

Todas quedaron revisadas el 28/11/2026; el detalle por PR está en el [registro de aceptación](registro-de-aceptacion.md).

## Resultado

| Historia | Revisor | Fecha | Resultado | Hallazgos y PR de corrección |
|---|---|---|---|---|
| TE-57 | Adrián Ortiz | 28/11/2026 | APROBADA | Ninguno |
| TE-58 | Adrián Ortiz | 28/11/2026 | APROBADA | Ninguno |
| TE-64 | Adrián Ortiz | 28/11/2026 | APROBADA | Ninguno |
| TE-65 | Adrián Ortiz | 28/11/2026 | APROBADA | Ninguno |

Los hallazgos que aparezcan se corrigen en un PR nuevo con la clave de la historia. El registro de aceptación da por revisado un PR con
«OBSERVACIONES» cuando un PR posterior de la misma historia (su corrección) queda aprobado por alguien distinto del autor.

## Observaciones de la revisión de Bayron (28/11/2026)

| PR | Historia | Observaciones | Corrección |
|---|---|---|---|
| Backend #89 | TE-169 | Producción recibía 403 al consultar la liquidación para reprocesar; 4 operaciones nuevas sin auditoría; el cierre sobrescribía tallas repetidas; consultas por fila en pendientes y reprocesables | Backend #91 y frontend #82, aprobados por Bayron y en `main` desde el 28/11/2026 (#94 y #84); además corrige la lista de marras por ingresar, que salía vacía |
| Backend #85 | TE-176 | La búsqueda revelaba códigos de módulos sin permiso; el encabezado del lote mostraba la referencia sin `referencias.ver` | Mismos PR (#91 y #82), con una prueba para cada caso |
