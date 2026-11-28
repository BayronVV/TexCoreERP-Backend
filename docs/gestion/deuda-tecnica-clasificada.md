# Deuda técnica clasificada (TE-189, H07)

Los **59 hallazgos** de la auditoría del 08/11/2026 (`Deuda-Tecnica-Sprint-4.md`: 32 de backend `B-`, 20 de frontend `F-` y 7 de documentación `D-`) con su severidad, su cuadrante de deuda técnica (Fowler: deliberada o inadvertida, prudente o imprudente), la incidencia de Jira que la resuelve y un **criterio de cierre verificable**. Estado revisado contra el código el 28/11/2026.

## Resumen

| Estado | Hallazgos |
|---|---|
| Cerrado | 43 |
| Parcial | 8 |
| Abierto (aceptado) | 8 |

| Severidad | Cerrados | Parciales | Abiertos |
|---|---|---|---|
| Alta | 12 | 0 | 0 |
| Media | 17 | 4 | 5 |
| Baja | 14 | 4 | 3 |

**Ningún hallazgo de severidad alta queda abierto.** Lo abierto o parcial es de severidad media o baja y queda **aceptado** al cierre del proyecto (no habrá Sprint 5): mantenibilidad del frontend (tamaño del paquete, componentes grandes, estilos, accesibilidad) y dos ajustes de operación que solo importan con varias instancias del servidor. Cada uno conserva su criterio de cierre para quien continúe el proyecto.

## Detalle

| Id | Hallazgo | Severidad | Cuadrante | Incidencia | Criterio de cierre | Estado |
|---|---|---|---|---|---|---|
| B-01 | Conciliación sin relación con la guía de envío | Alta | Inadvertida · prudente | TE-173 | `test_cartera_guias.py`: pagar exige guía ENTREGADA | Cerrado |
| B-02 | Remisión parcial pierde prendas | Alta | Inadvertida · prudente | TE-172 | `test_remisiones.py`: el lote viaja completo | Cerrado |
| B-03 | Recepción con 0 conformes → 500 y `Lote.cantidad` sobrescrita | Alta | Inadvertida · prudente | TE-172 | `test_recepcion_lavanderia.py`: 400 y cantidad original intacta | Cerrado |
| B-04 | `observaciones` desbordable al conciliar (PostgreSQL) | Media | Inadvertida · prudente | TE-173 | La nota va al movimiento de cartera; prueba de longitud | Cerrado |
| B-05 | Caja (`SaldoFinanciero`) duplicable | Media | Inadvertida · prudente | TE-173 | Migración `sales/0004_una_sola_caja` con restricción única | Cerrado |
| B-06 | Reporte con fecha inválida → 500 | Media | Inadvertida · prudente | TE-181 | `?desde=abc` responde 400 (`apps/core/tests.py`) | Cerrado |
| B-07 | Candado de «último administrador» bloquea una sola fila | Baja | Inadvertida · prudente | TE-179 | Prueba de dos degradaciones simultáneas | Cerrado |
| B-08 | `archive_product` sin transacción ni bloqueo | Baja | Inadvertida · prudente | TE-179 | Servicio atómico con `select_for_update` | Cerrado |
| B-09 | Dos rastreos simultáneos gastan cuota dos veces | Baja | Inadvertida · prudente | TE-181 | `test_rastreo.py`: una sola llamada a Track123 | Cerrado |
| B-10 | Evidencia perdida en redespliegue → 500 | Media | Inadvertida · prudente | TE-181 | Descarga sin archivo responde 404 con mensaje | Cerrado |
| B-11 | Conciliar con el permiso del Vendedor | Alta | Inadvertida · imprudente | TE-173 | Permiso `ventas.conciliar` (migración `users/0018`) | Cerrado |
| B-12 | Aprobar compra sin aprobador distinto del creador | Media | Inadvertida · imprudente | TE-178 | `test_ordenes_compra.py`: el creador no aprueba | Cerrado |
| B-13 | Refrescar reportes con permiso de consulta; Vendedor ve el saldo | Media | Inadvertida · imprudente | TE-179 | `reportes.gestionar` y saldo oculto sin `ventas.conciliar` | Cerrado |
| B-14 | `/api/health/db/` expone el error y la versión | Media | Inadvertida · imprudente | TE-179 | Responde «ok» o «no disponible», sin detalle | Cerrado |
| B-15 | Documentación de la API pública por defecto | Baja | Deliberada · prudente | TE-179 | `API_DOCS_ENABLED` apagado en producción | Cerrado |
| B-16 | Límite de intentos por proceso; sin bloqueo por cuenta | Media | Inadvertida · prudente | TE-175 | Bloqueo por cuenta probado (`test_bloqueo.py`); el límite por IP sigue en la caché de cada proceso | Parcial |
| B-17 | `client_ip` confía siempre en `CF-Connecting-IP` | Baja | Inadvertida · prudente | — | Un solo criterio de IP con `NUM_PROXIES` y su prueba | Abierto (aceptado) |
| B-18 | Dependencias sin fijar ni auditoría | Media | Deliberada · prudente | TE-180 | `constraints.txt` y `pip-audit` en el CI | Cerrado |
| B-19 | `makemigrations --check` fallaba por `reports` | Baja | Inadvertida · prudente | TE-180 | Paso del CI en verde | Cerrado |
| B-20 | Vista materializada refrescada en cada consulta | Media | Inadvertida · prudente | TE-181 | Refresco al cambiar datos o a demanda; prueba de un solo refresco | Cerrado |
| B-21 | Sin pruebas propias de PostgreSQL | Alta | Deliberada · prudente | TE-180, TE-187 | Job de PostgreSQL del CI (`test_postgres.py`, E2E, concurrencia) | Cerrado |
| B-22 | Utilidades de prueba acopladas a `inventory` | Baja | Inadvertida · prudente | TE-180 | `apps/core/testing.py` compartido | Cerrado |
| B-23 | Constantes de costo duplicadas (35.000 / 3.500) | Baja | Deliberada · imprudente | TE-172 | Sin literales de costo en `apps/` (búsqueda en el código) | Cerrado |
| B-24 | Flujo provisional «Salida a lavandería» en Inventario | Media | Deliberada · prudente | TE-171 | Sin órdenes LV nuevas; prueba de rechazo | Cerrado |
| B-25 | Categoría PT duplica Producto Terminado | Media | Deliberada · prudente | TE-170 | `test_unificacion_pt.py` | Cerrado |
| B-26 | N+1 en recepciones de lavandería | Media | Inadvertida · prudente | TE-181 | Prueba de número de consultas fijo | Cerrado |
| B-27 | Sin paginación en las vistas | Media | Deliberada · prudente | TE-177 | Paginación en 6 listados operativos; los catálogos pequeños siguen con `limit` | Parcial |
| B-28 | Advertencias del esquema OpenAPI | Baja | Inadvertida · prudente | TE-181 | `spectacular --validate --fail-on-warn` en el CI | Cerrado |
| B-29 | `.env.example` incompleto | Baja | Inadvertida · prudente | TE-181 | Prueba que compara `settings.py` con `.env.example` | Cerrado |
| B-30 | `migrate` y siembra en cada arranque compiten con varias instancias | Baja | Deliberada · prudente | — | Separar `migrate` como paso previo si se escala a más de una instancia (hoy hay una) | Abierto (aceptado) |
| B-31 | `seed_demo_lavanderia` sin guarda ni encadenado | Baja | Inadvertida · imprudente | TE-183 | `test_reinicio_demo.py`: se niega con `DEBUG=false` | Cerrado |
| B-32 | Sin configuración de linter | Baja | Deliberada · prudente | TE-180 | `ruff` en el CI | Cerrado |
| F-01 | `mock_dev_token` abre la app sin servidor | Alta | Deliberada · imprudente | TE-179 | Prueba del cliente: con el token simulado pide iniciar sesión | Cerrado |
| F-02 | Lavandería cae a datos simulados | Alta | Deliberada · imprudente | TE-172 | `mockLaundryData.js` eliminado; error visible | Cerrado |
| F-03 | Valores inventados enviados al backend | Alta | Deliberada · imprudente | TE-172 | Campos obligatorios; prueba de `laundryReception.js` | Cerrado |
| F-04 | `mockSettlementData.js` sin uso | Baja | Deliberada · imprudente | TE-172 | Archivo eliminado | Cerrado |
| F-05 | Sin `VITE_API_URL` apunta a localhost | Media | Inadvertida · imprudente | TE-179 | El build de producción falla sin la variable | Cerrado |
| F-06 | Renovación de token concurrente | Alta | Inadvertida · prudente | TE-179 | Prueba: una sola renovación con varias peticiones | Cerrado |
| F-07 | KPIs de ventas con 200 facturas como máximo | Alta | Inadvertida · prudente | TE-177 | El panel usa `/api/ventas/panel/` calculado en el servidor | Cerrado |
| F-08 | Fechas en UTC (adelantadas después de las 19:00) | Media | Inadvertida · prudente | TE-177 | Hora de Colombia en reportes; queda un `toISOString` en cada pantalla de lavandería | Parcial |
| F-09 | Bundle único sin `React.lazy` | Media | Deliberada · prudente | — | Carga diferida por ruta y `xlsx` con `import()` dinámico | Abierto (aceptado) |
| F-10 | `xlsx` 0.18.5 con avisos de seguridad | Media | Deliberada · prudente | — | Exportar con otra librería o desde el backend; `npm audit` sin avisos altos | Abierto (aceptado) |
| F-11 | Sin pruebas del cliente HTTP, rutas y menú | Alta | Deliberada · prudente | TE-180, TE-187 | `client.test.js`, `modules.test.js`, `uiErrorHandling.test.js` | Cerrado |
| F-12 | Sin CI del frontend | Alta | Deliberada · prudente | TE-180 | Workflow de lint, pruebas, build y auditoría | Cerrado |
| F-13 | Avisos `set-state-in-effect` | Baja | Inadvertida · prudente | — | `npm run lint` sin avisos (hoy 10) | Abierto (aceptado) |
| F-14 | Componentes de más de 500 líneas | Media | Deliberada · prudente | — | Ningún `.jsx` sobre 500 líneas (hoy 6) | Abierto (aceptado) |
| F-15 | Formato de dinero en 9 implementaciones | Media | Inadvertida · prudente | TE-182 | Una sola utilidad (hoy quedan 3) | Parcial |
| F-16 | Colores escritos a mano en el CSS | Media | Deliberada · prudente | — | Tokens compartidos en `src/styles/` | Abierto (aceptado) |
| F-17 | Accesibilidad: placeholders, `window.confirm`, foco del modal | Media | Inadvertida · prudente | — | Etiquetas visibles y diálogo propio (hoy 19 `window.confirm`) | Abierto (aceptado) |
| F-18 | Monitor sin motivo al soltar en columna inválida | Baja | Inadvertida · prudente | TE-180 | La tarjeta se revierte y muestra el motivo (H03); la recarga periódica sigue | Parcial |
| F-19 | Errores tragados con `.catch(() => {})` | Baja | Inadvertida · imprudente | TE-187 | Pantallas críticas muestran el error; quedan 19 en datos opcionales | Parcial |
| F-20 | Residuos: `console.error`, menú «Próximamente» | Baja | Inadvertida · imprudente | TE-179 | Queda 1 `console.error` | Parcial |
| D-1 | Documentar lavandería | Media | Deliberada · prudente | TE-182 | Sección en módulos, API y manual | Cerrado |
| D-2 | Documentar reportes | Media | Deliberada · prudente | TE-182 | Sección en módulos, API y manual | Cerrado |
| D-3 | Documentar cartera | Media | Deliberada · prudente | TE-182 | Sección en módulos, API y manual | Cerrado |
| D-4 | READMEs desactualizados | Media | Deliberada · prudente | TE-182 | Cifras verificadas con comandos | Cerrado |
| D-5 | Arreglos rápidos de textos y siembras | Baja | Deliberada · prudente | TE-182, TE-183 | `mkdocs build --strict` y textos corregidos | Cerrado |
| D-6 | Docstrings y JSDoc faltantes | Baja | Deliberada · prudente | TE-182 | Docstrings en servicios y serializers listados | Cerrado |
| D-7 | Planes con encabezado «sin código» | Baja | Deliberada · prudente | TE-182 | Encabezados al día (los planes viven fuera del repositorio) | Parcial |

**Cuadrante:** *deliberada · prudente* = se decidió así sabiendo el costo (p. ej. un flujo provisional); *deliberada · imprudente* = atajo que no debía llegar a producción (datos simulados); *inadvertida · prudente* = se descubrió después al conocer mejor el problema; *inadvertida · imprudente* = descuido evitable (permisos o validaciones que faltaban).
