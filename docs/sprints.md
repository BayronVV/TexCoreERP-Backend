# Sprints del proyecto (Sprint 0 a Sprint 4)

Esta página reúne en un solo lugar lo que el lineamiento del informe final ubica en `/docs/sprints/sprint-N/`: fechas, objetivo,
historias, puntos, versión, revisión, retrospectiva y retroalimentación de cada sprint. Las cifras salen de Jira (proyecto **TE**,
consulta del 04/12/2026) y de las presentaciones de cada Sprint Review. El equipo no entregó Informes de Sprint como documento aparte:
las presentaciones, las grabaciones de los Dailies en Read AI y los reportes de Jira cumplen ese papel.

## Resumen

| Sprint | Fechas (Jira) | Objetivo | Historias | Puntos comprometidos / terminados | Versión | Sprint Review | Evaluación de la docente |
|---|---|---|---|---|---|---|---|
| 0 | Semanas 1–3 (sin sprint en Jira) | Comprender el negocio y fijar la línea base | — | — | — | Exposición del 09/09/2026 | Informe comentado el 20/09/2026 (70 comentarios) |
| 1 | 14/09 – 05/10/2026 | Fundamentos e inventario base | 8 historias + TE-167 (tarea) + TE-168 (error) | 35 / 35 | `v0.1` | 08/10/2026 | No ha llegado |
| 2 | 05/10 – 19/10/2026 | Producción de punta a punta | 10 historias | 43 / 37 | `v0.2` | 22/10/2026 | 3,68 / 5,0 (hallazgos H01 a H08) |
| 3 | 20/10 – 09/11/2026 | Cerrar el ciclo del jean hasta la venta y el recaudo | 9 historias | 14 → 35 / 35 | `v0.3` | 10/11/2026 | 3,58 / 5,0 (hallazgos H01 a H10) |
| 4 | 10/11 – 29/11/2026 | Integrar los módulos y cerrar la deuda técnica | 10 historias + TE-184 (10 subtareas) | 40 / 40 | `v1.0` | Sustentación final | Pendiente |
| **Total** | | | **37 historias, tareas y errores** | **147 terminados** | | | |

- **Velocidad media:** 36,75 puntos por sprint (147 / 4); 35,7 en los Sprints 1 a 3. El cálculo y la regla de compromiso están en
  [capacidad y compromiso](gestion/capacidad-y-compromiso.md).
- **Versiones:** etiquetas anotadas en los dos repositorios sobre el estado de `main` al cerrar cada sprint en Jira. `v0.1`: backend
  `a9cd642`, frontend `cc47d90` (01/10). `v0.2`: `18b2b3b` y `e1c37ee` (18/10). `v0.3`: `139765d` y `8e100c5` (08/11). `v1.0`: `77beb15` y
  `7141c47` (28–29/11), que es lo que está desplegado. Las presentaciones del Sprint 2 y del Sprint 3 hablaban de «v2.0» y «v3.0»; al
  cierre se adoptó la numeración del lineamiento (v0.1 a v1.0).
- **Sprint 0** no se creó como sprint en Jira: fue el componente predictivo del enfoque híbrido y su producto es la línea base.
- **Fechas de cierre:** Jira guarda el cierre en UTC. Los Sprints 1 a 3 se cerraron en la noche del 05/10, 19/10 y 09/11 (hora de
  Colombia); el Sprint 4 el 29/11. El Sprint 2 estaba planeado hasta el 26/10 y se acortó una semana por ajuste del calendario.

## Sprint 0 · Línea base

- **Objetivo:** comprender la organización (una fábrica de jeans que trabaja con Excel y fichas en papel), su problema y fijar la línea
  base del sistema.
- **Producto:** visión y objetivos, BPMN del proceso actual (AS-IS) y propuesto (TO-BE), actores, 27 requisitos funcionales y 10 no
  funcionales, 12 casos de uso de alto nivel, 10 historias épicas (HU01 a HU10) priorizadas con MoSCoW, modelo entidad-relación y
  diagrama de clases inicial, ciclo de vida híbrido, Jira y GitHub. Definición de Hecho acordada: desplegada, funcionando y probada en el
  servidor.
- **Revisión:** exposición del miércoles 09/09/2026. La docente comentó el informe el 20/09/2026 con 70 observaciones, entre ellas:
  metas medibles, delimitar la empresa caso y la frontera del sistema, granularidad de los casos de uso, un diagrama de clases que no sea
  copia del MER (con multiplicidades, composición y operaciones) y un MER con PK/FK, cardinalidades y opcionalidad.
- **Qué se hizo con eso:** el [diagrama de clases de análisis](diagrama-clases.md) pasó a interfaz–control–entidad con correspondencia
  al código; el [modelo de datos](modelo-de-datos.md) y el MER se generan desde los modelos y se verifican contra las migraciones
  (TE-188); los casos de uso se renumeraron como CU-01 a CU-21 en la [matriz de trazabilidad](matriz-trazabilidad.md).

## Sprint 1 · Fundamentos e inventario base (`v0.1`)

- **Objetivo (Jira):** los empleados acceden al ERP según su rol y el almacenista controla proveedores, catálogo, movimientos y stock
  mínimo.
- **Historias:** TE-78, TE-42, TE-43, TE-44 (seguridad) y TE-45, TE-46, TE-47, TE-48 (inventario), más TE-167 (despliegues de Render
  visibles en Jira) y TE-168 (error 400 al registrar el ingreso de una orden). 28 puntos planificados y 7 añadidos: 35 de 35.
- **Revisión (08/10/2026):** demo en la URL pública de inicio de sesión por rol, proveedores, catálogo, movimientos y alertas de stock
  mínimo; 142 pruebas automáticas. Feedback del Scrum Master en el Daily del 16/09: dividir las funcionalidades en historias
  independientes; quedó en Jira como TE-42 a TE-48 y TE-78.
- **Retrospectiva:** funcionó el PR con la clave TE en cada commit y el despliegue visible en Jira. A mejorar: las historias se
  cargaron el 21/09 con el sprint ya iniciado el 14/09, así que el burndown arrancó tarde. Acción: planificar el Sprint 2 con historias y
  puntos antes de iniciarlo (Adrián Ortiz, 05/10).
- **Impedimentos:** backlog sin dividir (16/09), integrantes sin historias asignadas (22/09) y el SMTP bloqueado en el plan gratuito de
  Render, que se resolvió con Brevo por el puerto 2525.

## Sprint 2 · Producción de punta a punta (`v0.2`)

- **Objetivo (Jira):** el Jefe de Producción planifica y ejecuta la producción de jeans de punta a punta: referencias y consumo,
  validación de material, órdenes y lotes con etapas, recursos y costos, y lavandería.
- **Historias:** TE-49 a TE-56 terminadas (37 puntos). TE-57 y TE-58 (lavandería, 6 puntos) pasaron al Sprint 3 porque el sprint se
  acortó una semana.
- **Revisión (22/10/2026):** demo de validación de material y creación de la orden con lotes, monitor Kanban con arrastrar y soltar y
  liquidación de costos; 837 pruebas automáticas.
- **Evaluación de la docente (3,68 / 5,0):** ocho hallazgos. Cómo se atendieron:

  | Hallazgo | Respuesta | Evidencia |
  |---|---|---|
  | H01 Sobreventa de capacidad y consumo duplicado de material | Bloqueo de filas en la creación de órdenes y prueba de concurrencia | [Calidad y cobertura](calidad-y-cobertura.md) |
  | H02 ¿Costo estimado o real? | Método de costeo documentado | [Método de costeo](metodo-costeo.md) |
  | H03 El Kanban valida solo en la interfaz | La API rechaza las transiciones inválidas (400) | [Matriz de trazabilidad](matriz-trazabilidad.md) |
  | H04 Base compartida entre desarrollo y producción | `texcore-dev` y `texcore-prod` separadas (TE-185) | [Despliegue en Render](despliegue-render.md) |
  | H05 Controles de seguridad aplazados | Bloqueo por intentos fallidos y auditoría (TE-175, TE-179) | [Roles y permisos](roles-y-permisos.md) |
  | H06 Cobertura no demostrada | Cobertura medida en el CI con umbral del 85 % (TE-180) | [Calidad y cobertura](calidad-y-cobertura.md) |
  | H07 Trazabilidad parcial | Matriz completa y diagrama de clases de análisis | [Matriz de trazabilidad](matriz-trazabilidad.md) |
  | H08 Inconsistencias de gestión | Acta del cambio de alcance y capacidad documentada | [Acta](gestion/acta-cambio-alcance-sprint-3.md) |

- **Retrospectiva:** funcionó un PR por historia con su clave TE y las pruebas en verde antes de integrar. A mejorar: el avance se
  concentró del 15 al 18/10 y el burndown estuvo plano hasta el 13/10. Acción: cerrar una historia cada dos días desde el Sprint 3 (todo
  el equipo).
- **Impedimentos:** una sola base de Supabase para desarrollo y producción (09/10), el plan gratuito de Render que duerme el servicio
  (14/10) y el sprint acortado una semana (16/10).

## Sprint 3 · Del producto terminado a la venta y el recaudo (`v0.3`)

- **Objetivo (Jira):** completar el cierre del ciclo productivo (lavandería, calidad e inventario final) y, con el alcance añadido el
  20/10, vender, despachar, recaudar y reportar.
- **Historias:** TE-57, TE-58, TE-59, TE-60 y TE-61 (14 puntos al planificar) y, añadidas el día de inicio, TE-62, TE-63, TE-64 y TE-65
  (21 puntos): 35 de 35. La decisión está en el [acta del cambio de alcance](gestion/acta-cambio-alcance-sprint-3.md).
- **Revisión (10/11/2026):** demo de recepción de lavandería, inspección de calidad, ingreso a producto terminado, factura POS, guía de
  envío, cartera contraentrega y reportes; 1.143 pruebas automáticas.
- **Evaluación de la docente (3,58 / 5,0):** diez hallazgos, que se convirtieron en historias del Sprint 4. Los principales: la DoD solo
  se reconoció en 7 de 9 historias y hubo merges directos (H01 a H03), lo que llevó a la [Definición de Hecho](gestion/definicion-de-hecho.md),
  el [registro de aceptación](gestion/registro-de-aceptacion.md) y la [revisión retroactiva](gestion/revision-retroactiva.md) (TE-186).
  Las pruebas corrían en SQLite (H04) y se pasaron a PostgreSQL en el CI (TE-180). La lavandería tenía datos simulados (H05, TE-172) y la
  cartera no miraba la guía (H06, TE-173). La deuda técnica se [clasificó](gestion/deuda-tecnica-clasificada.md) (H07) y la
  [capacidad](gestion/capacidad-y-compromiso.md) se documentó (H08 a H10).
- **Retrospectiva:** funcionó verificar en la URL pública después de cada fusión. A mejorar: dos errores llegaron a producción porque las
  pruebas no corrían en PostgreSQL, y dos historias entraron por merge directo. Acción: pruebas en PostgreSQL y CI (TE-180) y PR
  obligatorio por historia en el Sprint 4 (todo el equipo).
- **Impedimentos:** errores que solo aparecen en PostgreSQL (05/11 y 08/11), las historias de calidad bloqueadas por la recepción de
  lavandería (24/10) y la cuota de 50 registros de Track123 (08/11).

## Sprint 4 · Integración y cierre (`v1.0`)

- **Objetivo (Jira):** consolidar TexCore como un sistema integrado y confiable: unificar las existencias de producto terminado, retirar
  el flujo provisional de lavandería, conectar la cartera con las guías y el costo de fábrica con la producción, dar trazabilidad de punta
  a punta y cerrar los pendientes de seguridad, compras, marras y filtros, junto con la calidad interna.
- **Historias:** TE-169 a TE-178 (32 puntos) y TE-184, calidad de vida (8 puntos), con las subtareas TE-179 a TE-183 y TE-185 a TE-189.
  40 de 40, todas integradas y desplegadas en `main`.
- **Revisión:** sustentación final con la demo en la URL pública y el [guion de sustentación](guion-sustentacion.md).
- **Retrospectiva:** se cumplió la acción del Sprint 3 (PR revisado por otra persona y CI con PostgreSQL en cada historia). A mejorar:
  tres historias pasaron a «Listo» antes de estar en `main` (TE-169, TE-170 y TE-174), lo que ya registra
  [capacidad y compromiso](gestion/capacidad-y-compromiso.md) y prohíbe la [regla de cambios de alcance](gestion/regla-cambios-de-alcance.md).

## Dónde está cada evidencia

| Evidencia | Dónde |
|---|---|
| Historias, subtareas, puntos, burndown y velocidad | Jira, proyecto TE (tablero, informes de sprint y de velocidad) |
| Código, PR y versiones | Repositorios [backend](https://github.com/BayronVV/TexCoreERP-Backend) y [frontend](https://github.com/BayronVV/TexCoreERP-Frontend), etiquetas `v0.1` a `v1.0` |
| Dailies | 14 grabaciones en Read AI (16/09 a 24/11/2026); asistencia en [capacidad y compromiso](gestion/capacidad-y-compromiso.md) |
| Presentaciones de cada Sprint Review y evaluaciones de la docente | Carpeta compartida del equipo en Google Drive |
| Aceptación de cada historia | [Registro de aceptación](gestion/registro-de-aceptacion.md) |
