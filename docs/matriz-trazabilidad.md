# Matriz de trazabilidad (H07)

Trazabilidad completa de **requerimiento (RF / RNF) → caso de uso (CU) → historia de usuario (HU / Jira) → criterio de aceptación (CA) → implementación (Backend / Frontend) → Pull Request → prueba automatizada** para el 100 % de las historias entregadas en TexCore ERP.

---

## 0. Línea base de requerimientos

Fuente: documento «Historias de Usuario y Requerimientos TEXCORE» (HU01 a HU10). Las tablas de esta matriz usan esta numeración, y `apps/core/test_matriz_rf.py` comprueba que cada RF aparezca en la sección 1 y que no se citen RF inexistentes.

| RF | Módulo | Requerimiento |
|---|---|---|
| RF01 | Seguridad y Usuarios | Identificar y autenticar a los usuarios mediante credenciales. |
| RF02 | Seguridad y Usuarios | Recuperar contraseñas en caso de olvido. |
| RF03 | Seguridad y Usuarios | Gestionar usuarios, definir roles y asignar permisos de acceso. |
| RF04 | Inventario de Materias Primas | Registrar, actualizar y clasificar a los proveedores. |
| RF05 | Inventario de Materias Primas | Registrar materias primas, referencias y existencias actuales. |
| RF06 | Inventario de Materias Primas | Registrar entradas formales al almacén y salidas hacia producción. |
| RF07 | Inventario de Materias Primas | Establecer niveles mínimos de inventario y generar alertas automáticas. |
| RF08 | Fichas Técnicas | Registrar referencias de jean (diseño, talla, color, tipo de tela). |
| RF09 | Fichas Técnicas | Definir una ficha técnica con los estándares de materia prima por unidad. |
| RF10 | Producción y Trazabilidad | Verificar disponibilidad de materiales en inventario antes de iniciar órdenes. |
| RF11 | Producción y Trazabilidad | Generar órdenes de producción con un código único y cantidad solicitada. |
| RF12 | Producción y Trazabilidad | Dividir órdenes por lotes asignando un identificador único. |
| RF13 | Producción y Trazabilidad | Registrar el inicio, la finalización y el tiempo utilizado por etapa. |
| RF14 | Producción y Trazabilidad | Asociar el operario y la maquinaria encargada a cada operación y lote. |
| RF15 | Producción y Trazabilidad | Consultar el estado de cada orden (planeada, en proceso, pausa, terminada). |
| RF16 | Producción y Trazabilidad | Calcular los costos asociados al proceso productivo y actividades de reproceso. |
| RF17 | Procesos Externos | Emitir factura de salida para documentar cantidades enviadas a lavandería. |
| RF18 | Procesos Externos | Asentar factura de entrada para registrar prendas devueltas de lavandería. |
| RF19 | Control de Calidad | Definir criterios de calidad por etapa o por referencia de prenda. |
| RF20 | Control de Calidad | Registrar las cantidades exactas recibidas, procesadas y defectuosas (marras). |
| RF21 | Producto Terminado | Ingresar el inventario final organizado estrictamente por referencia y por talla. |
| RF22 | Producto Terminado | Permitir edición manual del inventario para ajustar discrepancias físicas. |
| RF23 | Ventas y Despachos | Descontar automáticamente prendas del inventario al generar una factura. |
| RF24 | Ventas y Despachos | Gestionar despachos, generar guías y monitorear el estado de los paquetes. |
| RF25 | Ventas y Despachos | Rastrear financieramente la modalidad contraentrega para asentar desembolsos. |
| RF26 | Reportes | Generar reportes exportables de inventario, producción, calidad y costos. |
| RF27 | Reportes | Filtrar información por fechas, órdenes, referencias, lotes y responsables. |

| RNF | Atributo | Requerimiento | Meta medible | Prueba / evidencia | Resultado |
|---|---|---|---|---|---|
| RNF01 | Seguridad y Auditoría | Regular el acceso a las funcionalidades estrictamente según el rol y permisos. | El 100 % de las rutas de la API exige sesión y permiso | `test_permisos_rutas` (134 rutas: 401 sin token y 403 sin permiso); en producción, las rutas protegidas responden 401 sin token | Cumple |
| RNF02 | Seguridad y Auditoría | Conservar un registro (log) de operaciones para trazabilidad y auditoría interna. | Toda operación crítica queda registrada y no se puede borrar | 36 operaciones auditadas (`apps/users/audit.py`), accesos y bloqueo (TE-175); libros de movimientos de solo inserción con triggers (TE-188) | Cumple |
| RNF03 | Rendimiento | Responder a cada operación preferiblemente en un tiempo menor a 3 segundos. | < 3 s por operación | Producción, 29/11/2026: `/api/health/db/` mediana 0,23 s y p95 0,25 s (n = 20). Excepción: el primer acceso tras 15 min sin uso tarda unos 50 s por el plan gratuito de Render | Cumple (salvo el arranque en frío) |
| RNF04 | Rendimiento | Generar reportes complejos de forma paralela sin afectar el rendimiento operativo. | Los reportes no bloquean la operación | Vistas SQL materializadas que se refrescan aparte (`reportes_mv_*`, `ReporteRefrescarVistasView`); paginación y número de consultas constante (`test_reportes`) | Cumple |
| RNF05 | Usabilidad | Contar con interfaces intuitivas, texto legible y navegación consistente. | Navegación y estilo iguales en todos los módulos | Componentes y estilos compartidos, mensajes de error en español sin datos simulados (`uiErrorHandling.test.js`), manual de usuario. Sin prueba con usuarios finales (SUS) | Parcial: no se midió con usuarios |
| RNF06 | Usabilidad | Disponer las operaciones en menús y flujos lógicos fácilmente identificables. | El menú muestra solo lo que el rol puede usar | Menú armado con los permisos del rol (`modules.js`, `modules.test.js`) | Cumple |
| RNF07 | Portabilidad | Adaptarse de forma responsiva a dispositivos móviles, tablets y computadores. | Sin desborde horizontal a 390 px | Capturas a 390 px del inicio de sesión y de pantallas con datos en producción | Cumple |
| RNF08 | Portabilidad | Funcionar en navegadores web y desplegarse en infraestructura local o en la nube. | Navegador moderno; nube y local | Desplegado en Render y Supabase; instalación local documentada (README y manual del sistema) | Cumple |
| RNF09 | Mantenibilidad | Estar desarrollado bajo arquitectura modular y con el código debidamente documentado. | Módulos separados, linter y cobertura ≥ 85 % | 11 apps de Django, Ruff y ESLint en el CI, docstrings, cobertura del 95 % | Cumple |
| RNF10 | Mantenibilidad | Entregar manual técnico, manual de usuario, manual del sistema y ficha técnica. | Los cuatro publicados | GitHub Pages: manual técnico, manual del sistema, manual de usuario y ficha técnica | Cumple |

---

## 1. Historias de producto entregadas (Sprint 1 a Sprint 4)

| RF / RNF | CU | HU / Jira | Criterios de aceptación (resumen verificable) | Código (Backend y Frontend) | PRs (`TexCoreERP-Backend` / `TexCoreERP-Frontend`) | Pruebas automatizadas |
|---|---|---|---|---|---|---|
| **RF01, RNF01** | CU-01 | **HU 1.1–1.2** (`TE-78`, `TE-42`) | Registro en rol `PENDING`, login JWT sin distinción de mayúsculas, rotación de refresh, sesión de 30 min sin uso | `apps/users/views.py`, `serializers.py`, `src/api/client.js`, `src/auth/AuthContext.jsx` | Base Sprint 0/1 · Backend PR #41 | `apps/users/tests.py`, `client.test.js` |
| **RF02** | CU-02 | **HU 1.3** (`TE-43`) | Enlace temporal de 15 min (SHA-256), uso único, invalida anteriores y cierra sesiones abiertas; límite 5/hora IP | `apps/users/password_reset.py`, `src/components/Auth/` | Backend PR #4 / Frontend | `apps/users/tests.py` |
| **RF03, RNF01** | CU-03 | **HU 1.4** (`TE-44`) | Matriz RBAC por módulo (`ver`/`gestionar`), roles base protegidos, delegación sin escalar privilegios ni autoedición | `apps/core/permissions.py`, `apps/users/models.py`, `src/components/Security/` | Backend PR #4 / Frontend | `apps/users/tests.py`, `modules.test.js`, `permissions.test.js` |
| **RF04, RF05** | CU-04 | **HU 2.1–2.2** (`TE-45`, `TE-46`) | Proveedores con NIT único y archivo/restauración lógica; catálogo de telas/insumos por categoría con imagen | `apps/inventory/` (`views.py`, `catalog`), `CatalogPage.jsx`, `SuppliersPage.jsx` | Backend PR #10 / Frontend | `apps/inventory/test_catalogo.py`, `tests.py` |
| **RF05–RF07** | CU-05 | **HU 2.3–2.4** (`TE-47`, `TE-48`) | Ingresos y órdenes de salida con kardex inmutable (`saldo_antes`/`saldo_despues`), evidencias, alertas mínimo y CPP | `apps/inventory/services.py`, `InventoryPage.jsx` | Backend PR #6 / Frontend | `apps/inventory/tests.py`, `test_costos.py`, `test_ordenes_referencia.py`, `orderLines.test.js` |
| **RF06, RNF01** | CU-05b | **HU 2.5** (`TE-178`) | Flujo completo de compras: creación (Producción) → aprobación independiente (Gerente) → recepción con tolerancia (Almacenista) | `apps/purchasing/` (`services.py`, `views.py`), `Purchasing/OrdersPage.jsx` | Backend PR #62 / Frontend PR #57 | `apps/purchasing/test_ordenes_compra.py`, `test_recepciones.py`, `purchasing.test.js` |
| **RF08, RF09** | CU-06 | **HU 3.1–3.2** (`TE-49`, `TE-50`) | Referencias de jean con variantes talla×color e imágenes; ficha técnica de consumo por prenda con merma y PDF | `apps/references/` (`models.py`, `fichas.py`), `ReferencesPage.jsx`, `FichaModal.jsx` | Backend PR #16, #18 / Frontend | `apps/references/tests.py`, `test_ficha.py`, `variants.test.js`, `fichaRows.test.js` |
| **RF10** | CU-07 | **HU 4.1** (`TE-51`) | Simulación de producción contra existencias reales: máximo producible, cuello de botella y cobertura por lote | `apps/production/services.py` (`simulate`), `LotsMasterPage.jsx` | Backend PR #20 / Frontend | `apps/production/tests.py` |
| **RF11, RF12** | CU-08 | **HU 4.2** (`TE-52`) | Orden de producción con lotes/tallas, bloqueo `select_for_update` ante carreras (H01), anulación reversible e historial | `apps/production/services.py`, `models.py`, `LotsMasterPage.jsx`, `lotSplit.js` | Backend PR #23, #25 / Frontend | `apps/production/test_ordenes.py` (`ConcurrencyOrderTests`), `lotSplit.test.js`, `lotSizes.test.js` |
| **RF13** | CU-09 | **HU 4.3** (`TE-53`) | Control de tiempos por etapa (Corte, Confección, Terminación): inicio, pausa, reanudación, fin y duración neta | `apps/production/tracking.py`, `LotTrackingModal.jsx` | Backend PR #27 / Frontend | `apps/production/test_tiempos.py`, `lotTracking.test.js` |
| **RF14** | CU-10 | **HU 4.4** (`TE-54`) | Operarios y máquinas asignables por etapa con detección de ocupación viva e historial de asignaciones | `apps/production/resources.py`, `ResourcesPage.jsx` | Backend PR #33 / Frontend | `apps/production/test_recursos.py`, `resources.test.js` |
| **RF15** | CU-11 | **HU 4.5** (`TE-55`) | Tablero Kanban por estado derivado, alertas de lotes detenidos y rechazo API 400 si se intenta salto inválido (H03) | `apps/production/monitor.py`, `MonitorPage.jsx` | Backend PR #29 / Frontend | `apps/production/test_monitor.py`, `monitorBoard.test.js` |
| **RF16** | CU-12 | **HU 4.6** (`TE-56`) | Tarifas de mano de obra por fecha de ejecución, costo real/provisional de materiales + MO y advertencias | `apps/production/costing.py`, `OrderSettlementPage.jsx` | Backend PR #31 / Frontend | `apps/production/test_costos.py`, `costSettlement.test.js` |
| **RF16, RF23** | CU-12b | **HU 4.7** (`TE-174`) | Costo de fábrica sugerido promedio ponderado 90 días (materiales + MO + lavandería ÷ aptas), alerta, historial y permiso Gerente | `apps/sales/pricing.py`, `PricesPage.jsx` | Backend PR #73 / Frontend PR #66 | `apps/sales/test_costo_fabrica.py`, `sales.test.js` |
| **RF17** | CU-13 | **HU 5.1** (`TE-57`) | Remisión `REM-LAV-AAAA-0001` con lote completo a proveedor de lavandería, cálculo estimado y lote «en tránsito» | `apps/production/remisiones_services.py`, `LaundryRemissionPage.jsx` | Backend PR #42 / Frontend | `apps/production/test_remisiones.py` |
| **RF18** | CU-14 | **HU 5.2–5.4** (`TE-58`, `TE-171`, `TE-172`) | Acta `REC-LAV`, cotejo exacto (conforme+merma+dañada), retiro salida LV de Inventario, lote conserva `cantidad` original (HU 5.4) | `apps/production/recepcion_services.py`, `apps/inventory/`, `LaundryReceptionPage.jsx` | Backend PR #42, #66, #71 / Frontend PR #59, #64 | `apps/production/test_recepcion_lavanderia.py`, `apps/core/test_postgres.py`, `laundryReception.test.js` |
| **RF19, RF20** | CU-15 | **HU 6.1** (`TE-59`) | Defectos corregibles/incorregibles e inspección única por lote (`aptas + marras == recibidas`) con desglose | `apps/quality/services.py`, `InspectionsPage.jsx`, `DefectsPage.jsx` | Backend PR #43 / Frontend PR #44 | `apps/quality/test_calidad.py`, `quality.test.js` |
| **RF19, RF20, RF23** | CU-15b | **HU 6.4** (`TE-169`) | Valoración al costo de fábrica (aptas absorben el lote, marra a remate con valor 0), costo incompleto sin inventar valores, anulación con motivo, liquidación por talla, reproceso de un intento y venta de remate sin piso | `apps/quality/valuation.py`, `apps/finished/liquidation.py`, `apps/sales/invoicing.py`, `Finished/LiquidationPage.jsx`, `Production/ReworkPage.jsx` | Backend PR #89, #90, #91, #94 / Frontend PR #80, #81, #82, #84 | `apps/finished/test_marras.py`, `marras.test.js`, `sales.test.js` |
| **RF21, RF22** | CU-16 | **HU 6.2–6.3, 6.5** (`TE-60`, `TE-61`, `TE-170`) | Ingreso único por inspección (`aptas` por talla×color), ajuste físico con umbral e idempotencia, unificación PT viva en Inventario | `apps/finished/` (`services.py`, `adjustments.py`), `apps/inventory/`, `Finished/` | Backend PR #45, #47, #75 / Frontend PR #46, #48, #68 | `apps/finished/test_terminado.py`, `test_ajustes.py`, `apps/inventory/test_unificacion_pt.py`, `finished.test.js` |
| **RF23** | CU-17 | **HU 7.1** (`TE-62`) | Factura POS interna (no DIAN), tope de descuento y piso costo de fábrica, IVA, PDF, anulación reversible y token único | `apps/sales/invoicing.py`, `pdf.py`, `SalePage.jsx`, `InvoicesPage.jsx` | Backend PR #49 / Frontend PR #50 | `apps/sales/test_ventas.py`, `sales.test.js` |
| **RF24** | CU-18 | **HU 7.2** (`TE-63`) | Guías de envío con semáforo, pendientes por despachar (`urgencia`), relaciones `RD` con PDF y rastreo Track123 aislado | `apps/shipping/` (`services.py`, `tracking.py`, `track123.py`), `Shipping/` | Backend PR #53, #55 / Frontend PR #52 | `apps/shipping/test_envios.py`, `test_rastreo.py`, `shipping.test.js` |
| **RF25** | CU-19 | **HU 7.3–7.5** (`TE-64`, `TE-173`) | Permiso `ventas.conciliar`, pago exige guía `ENTREGADA` (o nota sin guía), devolución única vía guía `DEVUELTA`, `Caja General` única | `apps/sales/invoicing.py`, `apps/shipping/services.py`, `CarteraPage.jsx` | Backend PR #77, #81 / Frontend PR #70, #74 | `apps/shipping/test_cartera_guias.py`, `apps/sales/test_ventas.py`, `sales.test.js` |
| **RF26, RF27** | CU-20 | **HU 7.4–7.7** (`TE-65`, `TE-177`) | Vistas SQL materializadas, filtros combinables con persistencia, paginación >200, zona horaria Colombia, devoluciones por vendedor y Excel/CSV | `apps/reports/services.py`, `apps/core/listing.py`, `ReportsPage.jsx`, `ListPager.jsx` | Backend PR #79, #81 / Frontend PR #72, #74 | `apps/reports/test_reportes.py`, `test_filtros_y_devoluciones.py`, `reports.test.js`, `usePersistedFilters.test.js` |
| **RF15, RF25** | CU-21 | **HU 7.6** (`TE-176`) | Trazabilidad de solo lectura de un lote (orden, materiales y compras previas, etapas, lavandería, calidad, ingreso y conciliación) y de una factura (existencias, lotes de origen, guías y cobro); búsqueda única y permisos por bloque | `apps/reports/trazabilidad.py`, `Traceability/` | Backend PR #85, #86, #91, #94 / Frontend PR #78, #79, #82, #84 | `apps/reports/test_trazabilidad.py`, `trace.test.js`, `modules.test.js` |

---

## 2. Incidencias transversales de calidad, seguridad y documentación

| Eje | Jira | Qué resuelve y evidencia | Código y docs | PRs (`TexCoreERP-Backend` / `TexCoreERP-Frontend`) | Pruebas automatizadas |
|---|---|---|---|---|---|
| **Seguridad y acceso** | `TE-175`, `TE-179` | Bloqueo temporal por intentos fallidos, log de accesos y auditoría crítica, permiso `reportes.gestionar` y ocultación de caja sin `ventas.conciliar` | `apps/users/` (`models.py`, `views.py`), `apps/reports/views.py`, `Security/` | Backend PR #68, #69 / Frontend PR #61, #62 | `apps/users/test_accesos.py`, `test_auditoria.py`, `test_bloqueo.py` |
| **CI y PostgreSQL** | `TE-180` | Pipeline GitHub Actions (`ruff`, `makemigrations --check`, `spectacular --validate`, `coverage >= 85 %`, `mkdocs build --strict`, `pip-audit`, PostgreSQL 16) | `.github/workflows/ci.yml`, `apps/core/test_postgres.py` | Backend PR #60 / Frontend PR #55 | `apps/core/test_postgres.py`, `apps/core/tests.py` |
| **Observabilidad** | `TE-181` | Manejador global de excepciones (`500` controlado sin filtrar trazas), consultas sin N+1, esquema OpenAPI sin advertencias (`0` errores/avisos) | `apps/core/exceptions.py`, `config/settings.py` | Backend PR #64 | `apps/core/tests.py` (`LoggingAndExceptionHandlerTests`, `OpenApiAndEnvExampleTests`) |
| **Documentación** | `TE-182` | Manual de usuario completo, mapa API 100 %, diagramas ERD/MER/BPMN, diagrama de clases de análisis (H07), método de costeo (H02), docstrings y READMEs | `docs/`, `README.md` (Backend y Frontend) | En curso (`TE-187-TE-182`) | `mkdocs build --strict` |
| **Pruebas E2E sustentación** | `TE-187` | Escenario `120 → 115 → 8 → 107`, controles PT, concurrencia facturación PostgreSQL, reportes pago/devolución, 4 fallos Track123, 100 % rutas RNF01, errores UI y guion | `apps/core/test_e2e_sustentacion.py`, `test_permisos_rutas.py`, `apps/sales/test_concurrencia_facturacion.py`, `uiErrorHandling.test.js` | En curso (`TE-187-TE-182`) | Ejecutable en <2 min ver [guion de sustentación](guion-sustentacion.md) |
| **Datos de demostración** | `TE-183` | Reinicio de los datos de negocio en una transacción (conserva usuarios, roles, permisos y auditoría), siembra sin duplicar y comprobación de coherencia (libros, huérfanos, trazabilidad lote y factura) | `apps/core/demo_integrity.py`, `reiniciar_datos_demo.py`, `verificar_coherencia_demo.py` | Backend PR #87, #88 | `apps/core/test_reinicio_demo.py` (también en PostgreSQL), `test_seed_demo_completo.py` |
| **Modelos verificables** | `TE-188` | BPMN con participantes externos, flujos de mensaje, compuertas condicionadas y excepciones (`bpmnlint` sin errores); tabla actividad → CU → endpoint → prueba; MER contra el esquema real; libros de solo inserción con triggers | `tools/bpmn/generar_bpmn.py`, `apps/core/mer_check.py`, `verificar_mer.py`, `apps/core/models.py` (`AppendOnlyModel`), `apps/sales/migrations/0005_libros_solo_insercion.py` | Backend PR #87, #88 | `apps/core/test_bpmn_trazabilidad.py`, `test_verificar_mer.py`, `test_libros.py` (también en PostgreSQL) |

> **Historias del Sprint 4 asignadas a otros integrantes en seguimiento:** `TE-185` (separación de ambientes).
