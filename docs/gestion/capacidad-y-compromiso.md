# Roles, capacidad real y compromiso del Sprint 4 (TE-189, H10)

## Roles y dedicación

«Cuatro integrantes» y «PO, Scrum Master y tres desarrolladores» describen al mismo equipo: los cuatro estudiantes desarrollan, uno de
ellos además hace de Product Owner, y el Scrum Master es el asesor académico, que no desarrolla.

| Integrante | Rol | Desarrolla | Horas disponibles por sprint (3 semanas) | Ausencias del Sprint 4 | Horas netas |
|---|---|---|---|---|---|
| Adrián Ortiz | Product Owner y desarrollador | Sí | _por diligenciar_ | _por diligenciar_ | _por diligenciar_ |
| Bayron Vargas | Desarrollador (administra el tablero de Jira y los repositorios) | Sí | _por diligenciar_ | _por diligenciar_ | _por diligenciar_ |
| Santiago Rozo | Desarrollador | Sí | _por diligenciar_ | _por diligenciar_ | _por diligenciar_ |
| Carlos Beltrán | Desarrollador | Sí | _por diligenciar_ | _por diligenciar_ | _por diligenciar_ |
| Nelson Beltrán | Scrum Master (asesor académico) | No | — | — | — |

Las horas las aporta cada integrante; no se deducen del código ni de Jira. Con ellas, la capacidad en horas es
**horas netas × factor de enfoque (0,6 a 0,8)**, que descuenta reuniones, revisiones e imprevistos.

## Velocidad medida (Jira)

| Sprint | Fechas | Comprometido | Entregado (en «Listo») | Observación |
|---|---|---|---|---|
| 1 | 14/09 – 05/10 | 35 | 35 | Incluye TE-167 (despliegues en Jira) y TE-168 (error) |
| 2 | 05/10 – 26/10 | 43 | 37 | TE-57 y TE-58 (6 puntos) pasaron al Sprint 3 |
| 3 | 20/10 – 10/11 | 14 → 35 | 35 | +21 puntos el día de inicio ([acta](acta-cambio-alcance-sprint-3.md)) |
| 4 | 10/11 – 01/12 | 40 | 40 | Historias de producto (32) y TE-184 (8) con sus subtareas; ver abajo |

**Velocidad media de los Sprints 1 a 3: 35,7 puntos.**

## Compromiso del Sprint 4 frente a la capacidad

- **Comprometido:** 40 puntos, un 112 % de la velocidad media, por encima de lo que aconseja la evaluación del Sprint 3 («no comprometer
  automáticamente los 40 puntos»).
- **Lo prudente:** velocidad media menos una reserva del 10 al 20 % para correcciones y regresión en PostgreSQL, es decir, **29 a 32
  puntos de historias nuevas**. El resto del tiempo iba a la deuda técnica (TE-184, 8 puntos).
- **Orden de prioridad aplicado:**
  - P0: TE-172, TE-170, TE-173, TE-180 y el cierre de la DoD;
  - P1: TE-176 y TE-175;
  - P2: TE-174, TE-177 y TE-178.
- **Resultado:** se entregaron los 40 puntos. Las historias de producto (32 puntos) y TE-184 (8 puntos, con TE-183, TE-185, TE-186,
  TE-188 y TE-189) quedaron integradas y desplegadas en `main`; el cierre de la DoD exigió una ronda de revisión posterior y de
  correcciones (PR #91 a #94 del backend y #82 a #84 del frontend), que es justo la reserva que recomienda la regla de abajo.

### Fechas reales frente a «Listo» en Jira

Tres historias pasaron a «Listo» antes de tener el código integrado en `main`:

| Historia | «Listo» en Jira | Integración en `main` | Desfase |
|---|---|---|---|
| TE-169 | 16/11 | 28/11 (PR #90 y #81) | 12 días |
| TE-170 | 17/11 | 26/11 (PR #76 y #69) | 9 días |
| TE-174 | 17/11 | 25/11 (PR #74 y #67) | 8 días |

Las tres ya cumplen sus criterios y están desplegadas, así que su estado actual es correcto. Se deja escrito que se adelantó, para que el
[registro de aceptación](registro-de-aceptacion.md) y el burndown se lean con la fecha real. La
[regla de cambios de alcance](regla-cambios-de-alcance.md) prohíbe repetirlo.

## Regla para el compromiso

Comprometer como máximo la **velocidad media menos un 10 a 20 % de reserva**. Si las horas netas del equipo bajan (parciales,
ausencias), el compromiso baja en la misma proporción.
