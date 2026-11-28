# Registro de aceptación por historia (TE-186)

> Generado con `python tools/dod/registro.py` el 2026-11-28 a partir de los PR fusionados de GitHub y de `tools/dod/historias.json`. No se edita a mano: se actualiza el JSON y se vuelve a generar.

Una historia solo pasa a **«Listo»** con su fila completa: criterios y pruebas, PR propio a `pruebas` **revisado por alguien distinto del autor** (o revisión retroactiva aprobada si entró sin PR), integración en `main` (que Render despliega solo) y la aceptación del PO con fecha. Ver la [Definición de Hecho](definicion-de-hecho.md).

## Indicador por sprint

| Sprint | Historias | Con PR propio e integración en `main` | DoD completa (con revisión y aceptación del PO) |
|---|---|---|---|
| Sprint 3 | 9 | 5/9 | 4/9 |
| Sprint 4 | 11 | 11/11 | 6/11 |

## Detalle

| Clave | Historia | Pts | Criterios | Pruebas | PR a `pruebas` | Revisión | PR a `main` | Desplegado | Aceptación PO | DoD |
|---|---|---|---|---|---|---|---|---|---|---|
| `TE-57` | HU 5.1 · Factura de salida a lavandería | 3 | docs/modulos.md (Lavandería: remisión) | `test_remisiones.py` | sin PR propio (merge directo) | retroactiva (sin PR propio): Adrián Ortiz | dentro de otro PR | Sí (Render despliega main) | 2026-10-23 | Completa |
| `TE-58` | HU 5.2 · Recepción de lavandería | 3 | docs/modulos.md (Lavandería: recepción con cotejo) | `test_recepcion_lavanderia.py`, `laundryReception.test.js` | sin PR propio (merge directo) | retroactiva (sin PR propio): Adrián Ortiz | dentro de otro PR | Sí (Render despliega main) | 2026-10-30 | Completa |
| `TE-59` | HU 6.1 · Registro de marras y calidad | 3 | docs/modulos.md (Control de calidad) | `test_calidad.py`, `quality.test.js` | B#43, F#44 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#43, F#44 | B#44, F#45 | Sí (Render despliega main) | 2026-11-03 | Falta: revisión |
| `TE-60` | HU 6.2 · Ingreso a inventario final | 3 | docs/modulos.md (Producto terminado: ingreso) | `test_terminado.py`, `finished.test.js` | B#45, F#46 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#45, F#46 | B#46, F#47 | Sí (Render despliega main) | 2026-11-03 | Falta: revisión |
| `TE-61` | HU 6.3 · Ajuste manual de inventario | 2 | docs/modulos.md (Producto terminado: ajuste manual) | `test_ajustes.py`, `finished.test.js` | B#47, F#48 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#47, F#48 | B#48, F#49 | Sí (Render despliega main) | 2026-11-03 | Falta: revisión |
| `TE-62` | HU 7.1 · Facturación y descuento | 8 | docs/modulos.md (Ventas: factura POS) | `test_ventas.py`, `sales.test.js` | B#49, F#50 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#49, F#50 | B#50, F#51 | Sí (Render despliega main) | 2026-11-05 | Falta: revisión |
| `TE-63` | HU 7.2 · Gestión de guías de envío | 5 | docs/modulos.md (Envíos) | `test_envios.py`, `test_rastreo.py`, `shipping.test.js` | B#53, F#52 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#53, F#52 | B#54, F#53 | Sí (Render despliega main) | 2026-11-08 | Falta: revisión |
| `TE-64` | HU 7.3 · Control de pagos contraentrega | 3 | docs/modulos.md (Cartera y pagos contraentrega) | `test_ventas.py`, `test_cartera_guias.py`, `sales.test.js` | sin PR propio (merge directo) | retroactiva (sin PR propio): Adrián Ortiz | dentro de otro PR | Sí (Render despliega main) | 2026-11-07 | Completa |
| `TE-65` | HU 7.4 · Tablero de reportes gerenciales | 5 | docs/modulos.md (Reportes gerenciales) | `test_reportes.py`, `reports.test.js` | sin PR propio (merge directo) | retroactiva (sin PR propio): Adrián Ortiz | dentro de otro PR | Sí (Render despliega main) | 2026-11-07 | Completa |
| `TE-169` | HU 6.4 · Valoración y liquidación de marras | 5 | Jira TE-169 (3 escenarios) y docs/modulos.md (Marras) | `test_marras.py`, `marras.test.js`, `sales.test.js` | B#89, F#80 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#89, F#80 | B#90, F#81 | Sí (Render despliega main) | 2026-11-28 | Falta: revisión |
| `TE-170` | HU 6.5 · Unificación de existencias de producto terminado | 3 | Jira TE-170 | `test_unificacion_pt.py` | B#75, F#68 | posterior al merge: Adrián Ortiz (2026-11-28) | B#76, F#69 | Sí (Render despliega main) | 2026-11-26 | Completa |
| `TE-171` | HU 5.3 · Retiro de la salida a lavandería provisional | 2 | Jira TE-171 | `tests.py` | B#66, F#59 | posterior al merge: Adrián Ortiz (2026-11-28) | B#67, F#60 | Sí (Render despliega main) | 2026-11-20 | Completa |
| `TE-172` | HU 5.4 · Lavandería confiable | 3 | Jira TE-172 | `test_recepcion_lavanderia.py`, `test_postgres.py` | B#71, F#64 | posterior al merge: Adrián Ortiz (2026-11-28) | B#72, F#65 | Sí (Render despliega main) | 2026-11-25 | Completa |
| `TE-173` | HU 7.5 · Coherencia entre cartera y guías | 3 | Jira TE-173 | `test_cartera_guias.py` | B#81, B#77, F#74, F#70 | posterior al merge (Adrián revisa los PR de Bayron; Bayron, los de Adrián): Adrián Ortiz (2026-11-28) · sin revisar: B#77, F#70 | B#82, B#78, F#75, F#71 | Sí (Render despliega main) | 2026-11-27 | Falta: revisión |
| `TE-174` | HU 4.7 · Costo de fábrica calculado desde la producción | 3 | Jira TE-174 | `test_costo_fabrica.py` | B#73, F#66 | posterior al merge: Adrián Ortiz (2026-11-28) | B#74, F#67 | Sí (Render despliega main) | 2026-11-25 | Completa |
| `TE-175` | HU 1.5 · Bloqueo por intentos y auditoría | 3 | Jira TE-175 | `test_bloqueo.py`, `test_auditoria.py`, `test_accesos.py` | B#69, F#62 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#69, F#62 | B#70, F#63 | Sí (Render despliega main) | 2026-11-23 | Falta: revisión |
| `TE-176` | HU 7.6 · Trazabilidad de punta a punta | 5 | Jira TE-176 | `test_trazabilidad.py`, `trace.test.js` | B#85, F#78 | posterior al merge (comentario de Bayron en cada PR): Bayron Vargas · sin revisar: B#85, F#78 | B#86, F#79 | Sí (Render despliega main) | 2026-11-27 | Falta: revisión |
| `TE-177` | HU 7.7 · Filtros avanzados y devoluciones en reportes | 3 | Jira TE-177 | `test_filtros_y_devoluciones.py`, `usePersistedFilters.test.js` | B#81, B#79, F#74, F#72 | posterior al merge: Adrián Ortiz (2026-11-28) | B#82, B#80, F#75, F#73 | Sí (Render despliega main) | 2026-11-27 | Completa |
| `TE-178` | HU 2.5 · Órdenes de compra con aprobación independiente | 2 | Jira TE-178 | `test_ordenes_compra.py`, `test_recepciones.py` | B#62, F#57 | posterior al merge: Adrián Ortiz (2026-11-28) | B#63, F#58 | Sí (Render despliega main) | 2026-11-19 | Completa |
| `TE-184` | QoL · Calidad de vida (subtareas TE-179 a TE-183 y TE-185 a TE-189) | 8 | Jira TE-184 y sus subtareas | `tests.py`, `test_postgres.py`, `test_e2e_sustentacion.py` | B#87, B#83, B#64, B#60, F#76, F#55 | posterior al merge (Adrián revisa los PR de Bayron; Bayron, los de Adrián): Adrián Ortiz (2026-11-28) · sin revisar: B#87 | B#88, B#84, B#68, B#65, B#61, F#77, F#61, F#56 | Sí (Render despliega main) | Pendiente | Falta: revisión, aceptación del PO |

`B#` y `F#` son PR del backend y del frontend. «Dentro de otro PR» significa que los commits de la historia están en `main` pero llegaron sin PR propio (TE-57, TE-58, TE-64 y TE-65). Ningún PR fusionado tiene aprobación en GitHub, así que la revisión de cada historia se documenta por alguien distinto del autor ([revisiones](revision-retroactiva.md)).
