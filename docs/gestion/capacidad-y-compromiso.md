# Roles, capacidad real y compromiso del Sprint 4 (TE-189, H10)

## Roles y dedicación

«Cuatro integrantes» y «PO, Scrum Master y tres desarrolladores» describen al mismo equipo: los cuatro estudiantes desarrollan, uno de
ellos además hace de Product Owner, y el Scrum Master es el asesor académico, que no desarrolla.

| Integrante | Rol | Desarrolla | Días con commits | PR revisados | Dailies (Read AI) | Horas estimadas del Sprint 4 |
|---|---|---|---|---|---|---|
| Adrián Ortiz | Product Owner y desarrollador | Sí | 6 (32 commits) | 19 PR de Bayron + 4 historias retroactivas | 4 de 4 | 37 |
| Bayron Vargas | Desarrollador (administra el tablero de Jira y los repositorios) | Sí | 6 (22 commits) | 25 (15 del Sprint 4 y 10 del Sprint 3) | 4 de 4 | 38 |
| Santiago Rozo | Desarrollador | Sí | 2 (3 commits como coautor) | — | 3 de 4 | 9 |
| Carlos Beltrán | Desarrollador | Sí | 1 (1 commit como coautor) | — | 2 de 4 | 5 |
| Nelson Beltrán | Scrum Master (asesor académico) | No | — | — | 4 de 4 | — |
| **Equipo** | | | | | | **89** |

!!! warning "Las horas son una estimación posterior, no un registro"
    El equipo no llevó registro de horas durante el sprint. Las de esta tabla se estimaron al cierre con la actividad que sí quedó
    registrada entre el 10/11 y el 30/11/2026:

    - **Desarrollo:** 4 horas por cada día con commits en los dos repositorios, propios o como coautor (`Co-authored-by`).
    - **Revisión:** media hora por PR revisado (aprobaciones y comentarios «Revisión posterior» en GitHub, y revisiones retroactivas).
    - **Reuniones:** los minutos reales de los cuatro Dailies grabados en Read AI (10/11, 17/11, 18/11 y 24/11; 16 a 27 minutos cada uno).

    No cuenta el trabajo que no deja rastro en GitHub, como la gestión de Jira del PO y del administrador del tablero, el estudio o las
    pruebas manuales; por eso es un piso, no el total. Desde ahora cada integrante anota sus horas disponibles al planear el sprint.

### Asistencia a los Dailies del proyecto

En todo el proyecto hubo **14 Dailies grabados en Read AI** (del 16/09 al 24/11/2026; 4 de ellos en el Sprint 4):

| Integrante | Dailies a los que asistió |
|---|---|
| Adrián Ortiz | 13 de 14 |
| Bayron Vargas | 14 de 14 |
| Santiago Rozo | 9 de 14 |
| Carlos Beltrán | 8 de 14 |
| Nelson Beltrán (SM) | 13 de 14 |

Con esas horas, la capacidad del Sprint 4 fue de **89 h × factor de enfoque (0,6 a 0,8) ≈ 53 a 71 horas productivas**, para 40 puntos
entregados. Para un sprint futuro la fórmula es la misma, pero con las horas que cada integrante declare al planear.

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
