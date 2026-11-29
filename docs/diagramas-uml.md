# Diagramas UML: casos de uso, secuencia y despliegue

Completan el [diagrama de clases de análisis](diagrama-clases.md), el [modelo de datos](modelo-de-datos.md) y los
[procesos BPMN](procesos-bpmn.md). Los tres se generan con `python tools/uml/generar_uml.py` a partir de datos escritos en ese script, y
`apps/core/test_uml.py` los comprueba contra el código en cada integración continua:

- los casos de uso son exactamente los de la [matriz de trazabilidad](matriz-trazabilidad.md) y cada línea actor–caso de uso está
  respaldada por un permiso que ese rol tiene de verdad ([roles y permisos](roles-y-permisos.md));
- la ruta, el permiso, las funciones, el bloqueo de filas y la auditoría de la secuencia existen y son los que se ejecutan;
- las tecnologías y los puertos del despliegue coinciden con `requirements.txt` y la configuración;
- los SVG publicados son idénticos a los que genera el script (si alguien cambia los datos y no regenera, la prueba falla).

## Casos de uso

![Diagrama de casos de uso de TexCore ERP](img/uml-casos-de-uso.svg)

| Actor | Casos de uso | Permiso que lo habilita |
|---|---|---|
| Usuario registrado | CU-01 Registrarse e iniciar sesión, CU-02 Recuperar la contraseña | Público / sesión |
| Administrador | CU-03 Gestionar usuarios, roles y permisos (además tiene todos los permisos) | `seguridad.*` |
| Almacenista | CU-04 Proveedores y catálogo, CU-05 Movimientos y alertas, CU-05b Recibir compras, CU-18 Despachos | `inventario.gestionar`, `envios.gestionar` |
| Jefe de Producción | CU-05b Solicitar compras, CU-06 a CU-14 (referencias, ficha, validación, órdenes, tiempos, recursos, monitor, costeo y lavandería), CU-15b Reproceso | `compras.gestionar`, `referencias.gestionar`, `produccion.gestionar`, `lavanderia.gestionar` |
| Personal de Terminación | CU-15 Inspeccionar la calidad, CU-15b Anular una inspección mal digitada | `calidad.gestionar` |
| Secretaria | CU-15b Liquidar marras, CU-16 Producto terminado, CU-18 Guías y despachos, CU-19 Conciliar contraentrega | `producto_terminado.gestionar`, `envios.gestionar`, `ventas.conciliar` |
| Vendedor | CU-17 Facturar, CU-18 Anotar la guía | `ventas.gestionar`, `envios.anotar` |
| Gerente | CU-05b Aprobar compras, CU-11 Monitor, CU-12b Precios, CU-17 Anular facturas, CU-19, CU-20 Reportes, CU-21 Trazabilidad | `compras.aprobar`, `ventas.precios`, `ventas.anular`, `ventas.conciliar`, `reportes.ver` |
| Servicio de correo (Brevo) | CU-02 (envía el enlace de recuperación) | Sistema externo |
| Track123 | CU-18 (estado real de las guías de Interrapidísimo) | Sistema externo |

## Secuencia del flujo crítico: facturar una venta (CU-17)

Se eligió la facturación porque concentra las reglas más delicadas del sistema: descuenta el inventario de producto terminado con
bloqueo de filas (`select_for_update`, en orden de id para no provocar interbloqueos), aplica el tope de descuento por tipo de cliente y
el piso del costo de fábrica, no acepta un doble envío (token único, `409`) y deja el movimiento en un libro de solo inserción. Todo pasa
en una sola transacción: si una regla falla, no queda nada a medias.

![Diagrama de secuencia de la facturación](img/uml-secuencia-facturar.svg)

| Elemento del diagrama | Código |
|---|---|
| `SalePage.jsx` y el cálculo de totales | `frontend/src/components/Sales/SalePage.jsx`, `sales.js` |
| `POST /api/ventas/facturas/` con `ventas.gestionar` | `apps/sales/urls.py` (`ventas_facturas`), `FacturaListCreateView` en `apps/sales/views.py` |
| JWT y permisos | `JWTAuthentication` y `apps.core.permissions.HasPermission` (`REST_FRAMEWORK` en `config/settings.py`) |
| Validación de la entrada | `FacturaInputSerializer` (`apps/sales/serializers.py`) |
| Servicio, idempotencia y transacción | `issue_invoice` y `_issue` (`@transaction.atomic`) en `apps/sales/invoicing.py` |
| Bloqueo del stock | `lock_stock` (`apps/finished/services.py`) y `lock_marra_stock` (`apps/finished/liquidation.py`) |
| Guía anotada al facturar | `assign_guide_to` (`apps/shipping/services.py`) |
| Libro de movimientos | `MovimientoTerminado` (trigger de solo inserción, TE-188) |
| Auditoría | `AuditMiddleware` y la acción `factura.emitir` (`apps/users/audit.py`) |
| Prueba de concurrencia real | `ConcurrencyInvoicingTests` (PostgreSQL, dos hilos contra la misma existencia) |

## Despliegue

![Diagrama de despliegue de TexCore ERP](img/uml-despliegue.svg)

| Nodo | Qué corre | Detalle |
|---|---|---|
| Navegador | SPA en React 19 | Se descarga de `texcore-web` y llama a la API con JWT |
| Render · `texcore-web` | Sitio estático (build de Vite) | Se despliega solo al fusionar en `main` del frontend |
| Render · `texcore-api` | Django 5.2 + DRF con gunicorn | Aplica las migraciones al arrancar; se despliega solo al fusionar en `main` del backend ([despliegue](despliegue-render.md)) |
| Supabase · `texcore-prod` | PostgreSQL | *Session pooler* 5432 con TLS; triggers de los libros y vistas materializadas. `texcore-dev` es la base de desarrollo (TE-185) |
| Brevo | SMTP | Puerto 2525 (Render bloquea 25, 465 y 587 en el plan gratuito) |
| Track123 | API REST | Rastreo de guías; aislado tras `apps/shipping/track123.py` |
| GitHub | Repositorios y Actions | CI con PostgreSQL 16, protección de ramas, GitHub Pages con esta documentación y despliegues visibles en Jira |

## Ajustes frente a los sprints anteriores

- Hasta el Sprint 3 el modelo de análisis era solo el [diagrama de clases](diagrama-clases.md) y el MER. En el Sprint 4 se agregaron
  estos tres diagramas para cubrir los cuatro modelos que pide la entrega final (casos de uso, clases, secuencia y despliegue).
- Los casos de uso reflejan el alcance final: compras con aprobación independiente (CU-05b, TE-178), costo de fábrica desde la
  producción (CU-12b, TE-174), marras con liquidación y reproceso (CU-15b, TE-169) y trazabilidad de punta a punta (CU-21, TE-176).
- El despliegue refleja la separación de ambientes (`texcore-dev` y `texcore-prod`, TE-185) y el correo por el puerto 2525.
