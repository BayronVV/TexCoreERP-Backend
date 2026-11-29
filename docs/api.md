# API REST

La API es JSON sobre HTTPS y se documenta sola con **OpenAPI** (drf-spectacular). La fuente de verdad
es siempre la documentación interactiva, que se genera desde el código:

| Qué | Ruta |
|---|---|
| Swagger UI (probar endpoints) | `/api/docs/` |
| ReDoc (lectura) | `/api/redoc/` |
| Esquema OpenAPI (YAML) | `/api/schema/` |

En local: <http://localhost:8000/api/docs/>. En producción: <https://texcore-api.onrender.com/api/docs/> (también `/api/redoc/` y
`/api/schema/`), publicadas con `API_DOCS_ENABLED=true` en Render. Por defecto esas rutas solo existen en desarrollo
(`DJANGO_DEBUG=true`); describen la API pero no exponen datos, porque cada ruta sigue exigiendo su permiso.

## Autenticación

1. Inicia sesión con `POST /api/token/` y copia el valor `access`.
2. Envíalo en cada petición: `Authorization: Bearer <access>`.
3. Cuando venza (15 min) pide uno nuevo con `POST /api/token/refresh/`; la respuesta trae también un `refresh` nuevo.

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "usuario@empresa.com", "password": "TuContraseña#1"}'
```

En Swagger UI pulsa **Authorize** y pega el `access`: queda guardado entre recargas.

## Permisos y códigos de respuesta

Cada ruta exige un permiso por rol (RNF01), por ejemplo `inventario.ver` para consultar y
`inventario.gestionar` para registrar. Qué permiso exige cada operación y qué rol lo tiene por defecto está en [roles y permisos](roles-y-permisos.md).

| Código | Significa |
|---|---|
| 200 / 201 | Correcto / creado |
| 400 | Dato inválido o regla de negocio incumplida. Cuerpo `{campo: [mensaje]}`; si falta stock trae además `faltantes` |
| 401 | Sin sesión, token vencido o credenciales inválidas |
| 403 | El rol no tiene el permiso que la ruta exige |
| 404 | No existe |
| 409 | Conflicto con el estado actual; por ejemplo, el lote ya fue inspeccionado, la inspección ya fue ingresada al inventario final o la relación de despacho ya se creó con ese `token` |
| 401 con `code: account_locked` | En el login, la cuenta está bloqueada temporalmente por intentos fallidos (15 min); también al renovar la sesión |
| 429 | Demasiados intentos (límite de frecuencia) o, en el rastreo de una guía, consulta demasiado seguida (enfriamiento de 10 min por guía; el cuerpo trae `segundos`) |
| 503 | El servicio de rastreo (Track123) está apagado, sin clave o no respondió. La guía conserva su último estado y nada más se bloquea |

## Módulos

La API tiene **134 rutas** y **179 operaciones**, todas descritas en Swagger con su etiqueta. Aquí solo el mapa; los detalles
de cada endpoint (parámetros, cuerpos y respuestas) están en Swagger. El permiso que exige cada operación está en
[roles y permisos](roles-y-permisos.md), y las reglas de negocio de cada módulo en [módulos y reglas](modulos.md).

| Módulo (etiqueta) | Rutas base | Historia |
|---|---|---|
| `auth` | `/api/register/`, `/api/token/`, `/api/token/refresh/`, `/api/auth/me/`, `/api/auth/password-reset/…` (`validate/` y `confirm/`) | TE-78, TE-42, TE-43 |
| `users` | `/api/users/`, `/api/users/<id>/`, `/api/users/<id>/invite/`, `/api/users/<id>/unlock/`, `/api/seguridad/accesos/`, `/api/seguridad/auditoria/` (y `catalogo/`), `/api/roles/`, `/api/roles/<id>/`, `/api/permissions/` | TE-44 |
| `proveedores` | `/api/inventario/proveedores/…` (listar, crear, editar, archivar) y `/api/inventario/proveedores/<id>/restaurar/` | TE-45 |
| `catalogo` | `/api/inventario/catalogo/…`, `/api/inventario/catalogo/<id>/imagen/`, `/api/inventario/metadatos/` (incluye `creable_manualmente`, `referencia` y filtro opcional `heredados=true`) | TE-46, TE-170 |
| `inventario` | `/api/inventario/productos/` (para `TERMINADO` enlazado calcula existencias en vivo desde `terminado_stock`; filtro `incluir_heredados=true`), `/api/inventario/alertas/` (evalúa alertas con saldo en vivo de Producto Terminado, omitiendo heredados y referencias no activas) | TE-47, TE-48, TE-170 |
| `movimientos` | `/api/inventario/movimientos/` (kardex con filtros combinables `tipo`, `producto`, `referencia`, `orden`, `orden_compra`, `lote`, `estado`, `responsable`, `desde`, `hasta`, `q` y paginación `?page=&page_size=`), `/api/inventario/ingresos/` (compras con `costo_unitario` o ingreso de pantalón genérico desde una orden `OP`. Ingresar producto terminado o cerrar órdenes `LV` responde `400` desde TE-171) | TE-47, TE-56, TE-171, TE-177 |
| `ordenes` | `/api/inventario/ordenes/…` (crear `PRODUCCION`, consultar historial `OP` y `LV` histórico en solo lectura, anular `OP`). Crear órdenes `LAVANDERIA` (`LV`) responde `400` redirigiendo a `/api/lavanderia/remisiones/` (HU 5.3 / TE-171) | TE-47, TE-171 |
| `evidencias` | `/api/inventario/movimientos/<id>/evidencias/`, `/api/inventario/ordenes/<id>/evidencias/`, `/api/inventario/evidencias/<id>/archivo/` | TE-47 |
| `referencias` | `/api/referencias/` y `/api/referencias/<id>/` (catálogo de jeans con variantes), `…/<id>/estado/` (borrador, activa, descontinuada), `…/<id>/imagenes/`, `/api/referencias/imagenes/<id>/archivo/` y `…/principal/`, `/api/referencias/metadatos/` | TE-49 |
| `fichas` | `/api/referencias/<id>/ficha/` (consumo por unidad: consultar, guardar, quitar), `/api/referencias/<id>/ficha/documento/` (PDF extenso), `/api/inventario/fichas-tecnicas/` (referencias activas para elegir en una orden) y `…/<id>/consumo/?cantidad=N` (consumo contra el stock) | TE-50 |
| `produccion` | `/api/produccion/simulacion/` (simula la producción contra el stock: viable, faltantes, máximo producible y cobertura por lote) | TE-51, TE-110 |
| `produccion` | `/api/produccion/ordenes/` (crear y listar órdenes con filtros combinables `estado`, `referencia`, `lote`, `etapa`, `responsable`, `desde`, `hasta`, `q` y paginación), `/api/produccion/lotes/` (listado paginado de lotes con filtros combinables), `/api/produccion/ordenes/<id>/`, `/api/produccion/ordenes/<id>/anular/` | TE-52, TE-177 |
| `produccion` | `/api/produccion/lotes/<id>/<accion>/` (`iniciar`, `pausar`, `reanudar`, `completar`: el tiempo por etapa de cada lote) y `/api/produccion/lotes/<id>/historial/` | TE-53 |
| `produccion` | `/api/produccion/monitor/` (los lotes agrupados por columna: Planeada, En proceso, En pausa y Terminada, con totales, límite por columna, filtros `orden`, `referencia`, `etapa`, `responsable`, `desde`, `hasta`, `q`, `canceladas`, alertas de lotes detenidos y ventana de días de la columna Terminada) | TE-55, TE-126, TE-177 |
| `produccion` | `/api/produccion/tarifas/` (historial de tarifas de mano de obra por minuto por etapa y registro de nuevas vigencias) | TE-56, TE-129 |
| `produccion` | `/api/produccion/ordenes/<id>/costos/` (liquidación financiera: costo real de materiales vs mano de obra por lote y etapa, distribución y costo por prenda) | TE-56, TE-130 |
| `recursos` | `/api/produccion/operarios/` y `/api/produccion/operarios/<id>/` (catálogo de operarios: crear, editar, activar o desactivar), `/api/produccion/maquinas/` y `/api/produccion/maquinas/<id>/` (catálogo de máquinas con su estado físico). Las listas traen `ocupado_en` / `ocupada_en`, que se calcula con las etapas en curso | TE-54, TE-121 |
| `recursos` | `/api/produccion/lotes/<id>/asignar/` (asigna, reasigna o quita el operario y la máquina de una etapa), `/api/produccion/lotes/<id>/desvincular/` y `/api/produccion/lotes/<id>/asignaciones/` (historial). Las etapas del lote y las tarjetas del monitor traen la asignación vigente | TE-54, TE-122 |
| `lavanderia` | `/api/lavanderia/lotes-disponibles/` (lotes en la planta interna, listos para remitir), `/api/lavanderia/proveedores/` (lavanderías del catálogo de proveedores) y `/api/lavanderia/recetas/` (recetas de lavado con su tarifa sugerida). Solo lectura: exigen `lavanderia.ver` | TE-57 |
| `lavanderia` | `/api/lavanderia/remisiones/` (`GET`: historial, exige `lavanderia.ver`; `POST`: crear y despachar la remisión de salida `REM-LAV-AAAA-0001`, exige `lavanderia.gestionar`). Los lotes remitidos pasan de la planta a «en tránsito» | TE-57 |
| `lavanderia` | `/api/lavanderia/remisiones-pendientes/` (remisiones en tránsito o en lavandería por recibir, con los días en proceso; `lavanderia.ver`), `/api/lavanderia/recepciones/` (`GET`: historial; `POST`: asentar la recepción `REC-LAV-AAAA-0001`, exige `lavanderia.gestionar`) y `/api/lavanderia/recepciones/<id>/` (acta con el detalle por lote; `lavanderia.ver`). Las recepciones no se editan ni se borran: no hay `PUT`, `PATCH` ni `DELETE` | TE-58 |
| `calidad` | `/api/calidad/defectos/` y `/api/calidad/defectos/<id>/` (catálogo de defectos corregibles e incorregibles: listar con filtros `activo` y `q`, crear, editar y desactivar), `/api/calidad/pendientes/` (lotes devueltos de lavandería por inspeccionar) | TE-59 |
| `calidad` | `/api/calidad/inspecciones/` (listar con filtros combinables `lote`, `lote_codigo`, `orden`, `orden_codigo`, `referencia`, `responsable`, `estado`, `desde`, `hasta`, `q` y paginación, y registrar la inspección de un lote) y `/api/calidad/inspecciones/<id>/` (consultar con su desglose de marras). No hay `PUT` ni `DELETE`: una inspección no se edita | TE-59, TE-177 |
| `producto-terminado` | `/api/terminado/pendientes/` (inspecciones con aptas por ingresar, con las variantes de su referencia y lo planificado), `/api/terminado/ingresos/` (listar con filtros `referencia`, `lote`, `desde`, `hasta` y `q`, y registrar el ingreso de una inspección) y `/api/terminado/ingresos/<id>/` (consultar con su reparto por talla). No hay `PUT` ni `DELETE`: un ingreso no se edita | TE-60 |
| `marras` | `/api/calidad/inspecciones/<id>/anular/`, `/api/terminado/liquidacion/{pendientes,ingresos,existencias,movimientos}/` y `/api/terminado/reprocesos/` (con `reprocesables/` y `<id>/cerrar/`): valoración, liquidación, reproceso y remate de marras; la línea de factura acepta `es_marra` | TE-169 |
| `producto-terminado` | `/api/terminado/existencias/` (matriz referencia × color × talla, con las celdas en cero, filtro `referencia`) y `/api/terminado/movimientos/` (libro de solo lectura con saldo antes y después; filtros combinables `referencia`, `variante`, `tipo`, `lote`, `cliente`, `vendedor`, `responsable`, `desde`, `hasta`, `q` y paginación) | TE-60, TE-177 |
| `producto-terminado` | `/api/terminado/ajustes/` (listar con filtros `referencia`, `motivo`, `desde`, `hasta`, `q` y `limit`, y ajustar el stock contra el conteo físico), `/api/terminado/ajustes/<id>/` (consultar el comprobante con sus líneas) y `/api/terminado/metadatos/` (motivos con su signo, umbral de unidades y mínimos de la observación). Ajustar exige `producto_terminado.ajustar`. No hay `PUT` ni `DELETE`: un ajuste no se edita | TE-61 |
| `ventas` | `/api/ventas/clientes/` (listar con filtros `tipo`, `activo`, `q` y `limit`, y registrar) y `/api/ventas/clientes/<id>/` (consultar y modificar o desactivar: un cliente no se borra) | TE-62 |
| `ventas` | `/api/ventas/precios/` (referencias activas con costo, precios y, para `ventas.precios`, cálculo sugerido desde producción y alertas; filtro `q`), `/api/ventas/precios/<referencia>/` (`PUT`: actualizar manualmente), `/api/ventas/precios/<referencia>/aplicar-costo/` (`POST`: aplicar costo calculado de producción) y `/api/ventas/precios/<referencia>/historial/` (`GET`: historial de cambios). Modificar o consultar cálculo/historial exige `ventas.precios` | TE-62, TE-174 |
| `ventas` | `/api/ventas/facturas/` (listar con filtros combinables `cliente`, `vendedor`, `referencia`, `transportadora`, `estado`, `estado_cobro`, `desde`, `hasta`, `q` y paginación `?page=&page_size=`, y emitir la factura POS interna descontando el inventario) y `/api/ventas/facturas/<id>/` (consultar con sus líneas). No hay `PUT` ni `DELETE`: una factura no se edita | TE-62, TE-177 |
| `ventas` | `/api/ventas/facturas/<id>/pdf/` (descarga el PDF), `/api/ventas/facturas/<id>/anular/` (anula con motivo y reingresa las unidades; exige `ventas.anular`) y `/api/ventas/metadatos/` (tipos de cliente con su lista de precios y descuento máximo, transportadoras, IVA y la leyenda «Factura POS interna. No es factura electrónica.») | TE-62 |
| `ventas` | `/api/ventas/facturas/<id>/conciliar/` (`POST`: confirma el recaudo; exige `ventas.conciliar`, la guía vigente ENTREGADA o, sin guía, una nota), `/api/ventas/cartera/resumen/` (`GET`: totales por cobrar, recaudados y devueltos; `saldo_financiero` solo con `ventas.conciliar`) y `/api/ventas/panel/` (`GET`: cifras del día calculadas en el servidor). La devolución se registra desde la guía (`envios`). Una factura se concilia una sola vez | TE-64, TE-173 |
| `ventas` | Las facturas (`/api/ventas/facturas/` y `…/<id>/`) traen el campo `guia`: la guía vigente de la factura (`id`, `estado`, `estado_nombre`, `color` del semáforo, `rastreo_estado`, `consultada_en` y `novedad`) o `null` si todavía no tiene. `transportadora` y `numero_guia` de la factura son el espejo de esa guía y solo los escribe el servicio de guías | TE-63 |
| `envios` | `/api/envios/metadatos/` (estados con su color de semáforo, transiciones permitidas, transportadoras y cuál se rastrea, plazos para anotar la guía y si el rastreo está habilitado), `/api/envios/resumen/` (conteos por estado, facturas sin guía, novedades abiertas y devoluciones por vendedor con su flete) y `/api/envios/pendientes/` (facturas emitidas sin guía, con `horas_sin_guia` y `urgencia`: `normal`, `atencion` desde 4 h o `vencida` desde 24 h) | TE-63 |
| `envios` | `/api/envios/guias/` (listar con filtros combinables `estado`, `transportadora`, `factura`, `cliente`, `vendedor`, `referencia`, `desde`, `hasta`, `q`, `todas` y paginación `?page=&page_size=`) y `/api/envios/guias/<id>/` (detalle con el historial propio y la línea de tiempo guardada de la transportadora, sin llamar a la API). Una guía no se borra ni se crea suelta: nace al anotarla en una factura | TE-63, TE-177 |
| `envios` | `/api/envios/facturas/<id>/guia/` (`POST`: anotar o reemplazar la guía de una factura emitida), `/api/envios/guias/<id>/estado/` (`POST`: cambiar el estado a mano), `/api/envios/guias/<id>/flete/` (`PATCH`: registrar el flete) y `/api/envios/guias/<id>/devolucion/` (`POST`: registrar en cartera la devolución física; reingresa las prendas una sola vez) | TE-63 |
| `envios` | `/api/envios/guias/<id>/rastrear/` (`POST`: consultar el estado real en Track123 y aplicarlo) y `/api/envios/rastreo/estado/` (`GET`: si el rastreo está habilitado y cuánta cuota de registros queda; leerla no gasta) | TE-63 |
| `envios` | `/api/envios/relaciones/` (`GET` con filtro `transportadora`; `POST` crea la relación de despacho `RD-0001` y pasa sus guías a en tránsito), `/api/envios/relaciones/<id>/` y `/api/envios/relaciones/<id>/pdf/` (descarga `RD-0001.pdf`) | TE-63 |
| `compras` | `/api/compras/ordenes/` y `/api/compras/ordenes/<id>/` (órdenes de compra de materiales: crear, listar con filtros `estado`, `proveedor` y `q`, y editar mientras son borrador), `/api/compras/ordenes/<id>/aprobar/`, `cancelar/` y `cerrar/` (aprobación del Gerente, cancelación y cierre con motivo) | — |
| `compras` | `/api/compras/recepciones/` (recibir mercancía con varios productos a la vez, contra una orden aprobada o suelta; cada fila entra al almacén con la misma regla del ingreso: stock, costo promedio y kardex) y `/api/compras/metadatos/` (estados y tolerancia de exceso) | — |
| `reportes` | `/api/reportes/metadatos/` (opciones de los filtros: tipos de jean, estados de orden y de cobro, tipos de cliente, `vendedores`, `transportadoras` y `referencias`) y `/api/reportes/gerencial/` (`GET`: indicadores de producción, calidad, ventas y `devoluciones_por_vendedor`, con filtros `desde`, `hasta`, `tipo_jean`, `referencia`, `estado_orden`, `estado_cobro`, `tipo_cliente`, `vendedor` y `transportadora`). Ambas exigen `reportes.ver` | TE-65, TE-177 |
| `trazabilidad` | `/api/trazabilidad/buscar/?codigo=` (búsqueda única por código exacto), `/api/trazabilidad/lotes/<codigo>/` y `/api/trazabilidad/facturas/<numero>/` (`GET`, solo lectura). Se abren con cualquier permiso de consulta de los módulos involucrados; cada bloque sin su permiso llega como `{"acceso": false}` sin datos | TE-176 |
| `reportes` | `/api/reportes/refrescar/` (`POST`: refresca a la fuerza las dos vistas SQL materializadas en PostgreSQL; en SQLite responde `refreshed: false` porque son vistas normales). Exige `reportes.gestionar` (la consulta, `reportes.ver`) | TE-65, TE-179 |
| `salud` | `/api/health/`, `/api/health/db/` (público; `db` solo responde `ok` con la latencia, o `no disponible` con 503, sin motor, versión ni texto del error) | — |

Los listados operativos (`facturas`, `guias`, `produccion/ordenes`, `produccion/lotes`, `calidad/inspecciones`, `inventario/movimientos` y `terminado/movimientos`) soportan paginación enviando `?page=1&page_size=50` (hasta 200 por página): devuelven `{count, page, page_size, total_pages, next, previous, results}`. Sin `page`/`page_size`, mantienen el arreglo JSON tradicional acotado por `?limit=` para preservar retrocompatibilidad. Las fechas inválidas (`desde`/`hasta`) o enteros mal formados responden siempre **`400`**. Los listados de lavandería devuelven la lista completa sin `limit`. Las rutas de producción que reciben una acción sobre un lote usan el id del **lote**, no el de la orden.

## Ejemplo: registrar un ingreso

```bash
curl -X POST http://localhost:8000/api/inventario/ingresos/ \
  -H "Authorization: Bearer <access>" -H "Content-Type: application/json" \
  -d '{"producto": 6, "cantidad": "100", "fecha": "2026-10-01", "proveedor": 2, "lote": "L-2026-01"}'
```

Respuesta `201` con el movimiento del kardex (saldo antes y después). Si la cantidad es cero o negativa
responde `400` con `{"cantidad": ["La cantidad debe ser mayor que cero."]}`.

## Ejemplo: simular y crear una orden de producción

Primero se simula (solo lectura) para saber si alcanza el material, y después se crea la orden, que descuenta el stock.

```bash
curl -X POST http://localhost:8000/api/produccion/simulacion/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"referencia": 1, "cantidad": 80, "lotes": [30, 30, 20]}'
```

La respuesta trae `viable`, `lineas` (por material: requerido, disponible y faltante), `faltantes`, `maximo_producible`,
`cuello_de_botella` y, por cada lote, si el stock lo cubre (`lotes` y `lotes_cubiertos`). Si hay material, la orden se crea con
`POST /api/produccion/ordenes/` enviando `referencia`, `cantidad`, `producto_resultado` (el pantalón genérico que resulta) y,
opcionalmente, `lotes` con la forma `[{"cantidad": 30, "tallas": [{"variante": 5, "cantidad": 30}]}]`. Si falta material responde
`400` con `faltantes` y no crea nada.

## Ejemplo: registrar la inspección de un lote

Primero se consultan los lotes por inspeccionar (`GET /api/calidad/pendientes/`), que traen `cantidad_recibida`: lo recibido conforme
de lavandería. Después se envía la inspección con las aptas y el desglose de las marras por defecto (los ids salen de
`GET /api/calidad/defectos/?activo=true`). Aquí el lote trae 40 prendas: 36 aptas y 4 marras.

```bash
curl -X POST http://localhost:8000/api/calidad/inspecciones/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"lote": 12, "aptas": 36, "defectos": [{"defecto": 1, "cantidad": 3, "nota": "Bolsillo trasero"}, {"defecto": 5, "cantidad": 1}], "observaciones": "Revisado al terminar el turno"}'
```

Respuesta `201` con la inspección (`INS-0001`), el lote y la orden, `cantidad_recibida`, `aptas`, `marras` y el `detalle` por defecto, que
conserva el nombre y el tipo (corregible o no) que el defecto tenía al inspeccionar. Errores: `400` si la suma no cuadra
(`{"aptas": ["Las aptas y las marras suman 39 y el lote trae 40: falta 1."]}`), si un defecto está desactivado o repetido, si el lote no
tiene recepción de lavandería o si su orden está anulada; `409` si el lote ya fue inspeccionado.

## Ejemplo: ingresar al inventario final las aptas de una inspección

Primero se consultan las inspecciones por ingresar (`GET /api/terminado/pendientes/`), que traen `aptas`, las `variantes` de la referencia
(talla y color, con su id) y lo `planificado` por variante en el lote. Después se envía el reparto de las aptas: la suma de las cantidades
debe ser exactamente las aptas de la inspección. Aquí la inspección trae 36 aptas.

```bash
curl -X POST http://localhost:8000/api/terminado/ingresos/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"inspeccion": 3, "lineas": [{"variante": 11, "cantidad": 20}, {"variante": 12, "cantidad": 16}], "ubicacion": "Estante A2", "observaciones": "Entregado por Terminación"}'
```

Respuesta `201` con el ingreso (`IPT-0001`), la inspección, el lote y la orden, y sus `lineas` (talla, color, `cantidad`, `planificada` y `diferencia`).
Cada línea suma al saldo de su variante y deja un movimiento `ENTRADA_PRODUCCION` en `GET /api/terminado/movimientos/`. Errores: `400` si la
suma no cuadra (`{"lineas": ["Las tallas suman 35 y la inspección trae 36 aptas: falta 1."]}`), si una variante no es de la referencia del lote
o se repite, o si la orden está anulada; `409` si la inspección ya fue ingresada
(`{"inspeccion": ["La inspección INS-0001 ya fue ingresada al inventario."]}`).

## Ejemplo: ajustar el stock contra el conteo físico

Primero se leen los saldos con `GET /api/terminado/existencias/` (cada celda trae `variante` y `cantidad`) y las reglas con
`GET /api/terminado/metadatos/`. Después se envía **solo lo que cambia**: por cada variante, el saldo que vio la persona (`esperado`) y lo
que contó (`contado`). `token` es un UUID que genera el formulario y evita ajustar dos veces con un doble clic. Aquí faltan 2 prendas en la
variante 11 y 1 en la 12.

```bash
curl -X POST http://localhost:8000/api/terminado/ajustes/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"motivo": "PERDIDA", "observacion": "Dos prendas no aparecieron en el conteo del viernes", "token": "7b0e6c2a-5d1f-4c8e-9a43-2f6b8d1e0c55", "lineas": [{"variante": 11, "esperado": 12, "contado": 10}, {"variante": 12, "esperado": 8, "contado": 7}]}'
```

Respuesta `201` con el comprobante (`AJT-0001`): `motivo_nombre`, `observacion`, `unidades_faltantes` y `unidades_sobrantes` (se suman por
separado, sin netear), quién lo hizo y sus `lineas` (talla, color, `stock_antes`, `stock_contado` y `diferencia`). Cada línea con diferencia
deja un movimiento `AJUSTE` en `GET /api/terminado/movimientos/`. Errores:

- `400` si el motivo no es del catálogo, la observación tiene menos de 10 caracteres
  (`{"observacion": ["Explica el ajuste en la observación (mínimo 10 caracteres)."]}`), no hay diferencias que ajustar, un motivo que solo
  resta recibe un sobrante (o al revés), hay variantes repetidas o inexistentes, o falta el `token`. Si una línea cambia más de 20 unidades,
  «Otro» no se acepta y la observación pide al menos 30 caracteres.
- `409` si el saldo de alguna variante cambió desde que se leyó
  (`{"detail": ["El stock cambió en: 30 Azul. Recarga la matriz y vuelve a contar."], "variantes": ["30 Azul"]}`): no se guarda nada.
- `409` si ese `token` ya generó un comprobante (`{"detail": ["Este ajuste ya se registró como AJT-0001."], "ajuste": 1, "codigo": "AJT-0001"}`).
- `403` si el rol no tiene `producto_terminado.ajustar`.

## Ejemplo: emitir una factura POS interna

Es una factura **interna** de TexCore (comprobante propio): **no es factura electrónica ante la DIAN**, y la respuesta lo recuerda en `aviso`.
Antes se leen el cliente (`GET /api/ventas/clientes/`), las variantes y su disponibilidad (`GET /api/terminado/existencias/`) y las reglas
(`GET /api/ventas/metadatos/`). Cada línea es una variante (talla y color) con su `cantidad` y el `descuento_pct` que decide el vendedor.
`token` es un UUID que genera el formulario y evita facturar dos veces con un doble clic. `transportadora` (`INTERRAPIDISIMO`, `ENVIA` u
`OTRA`), `numero_guia` y `observaciones` son opcionales. Aquí se venden 4 prendas a un cliente mayorista (tope de descuento: 15 %).

```bash
curl -X POST http://localhost:8000/api/ventas/facturas/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"cliente": 2, "lineas": [{"variante": 11, "cantidad": 3, "descuento_pct": 10}, {"variante": 12, "cantidad": 1}], "transportadora": "ENVIA", "numero_guia": "", "observaciones": "Entrega en la sede principal", "token": "3c9f6a52-8d1e-4b7a-a0c4-5e2d7b91f6a8"}'
```

Respuesta `201` con la factura (`FV-0001`): los datos del cliente, el `vendedor_nombre`, `modalidad_pago` (`CONTRAENTREGA`), `estado_cobro`
(`POR_COBRAR`), los montos en pesos enteros (`subtotal`, `descuento_total`, `base_gravable`, `iva_tarifa`, `iva_total`, `total` y
`valor_a_recaudar`), `aviso` y sus `lineas` (precio unitario, descuento, base, IVA y total de cada una). Cada línea baja el saldo de su
variante y deja un movimiento `SALIDA_VENTA` en `GET /api/terminado/movimientos/`. Con `GET /api/ventas/facturas/<id>/pdf/` se descarga el PDF.
Errores:

- `400` si falta stock: no se guarda nada y se listan **todas** las faltantes
  (`{"lineas": ["Stock insuficiente. REF-0001 30 Azul: hay 2 y pides 3."], "faltantes": [{"variante": 11, "nombre": "REF-0001 30 Azul", "disponible": 2, "pedido": 3}]}`).
- `400` si el descuento pasa del tope del tipo de cliente (`«…: el descuento máximo para un cliente mayorista es 15 %.»`) o deja el precio por
  debajo del costo de fábrica (`«…: con 15 % el precio queda por debajo del costo de fábrica ($50.000).»`).
- `400` si no hay líneas, una variante se repite o no existe, una cantidad no es un entero mayor que cero, el cliente no existe o está inactivo,
  una referencia no tiene precio registrado, la transportadora no es de la lista o falta el `token`.
- `409` si ese `token` ya generó una factura (`{"detail": ["Esta venta ya se facturó como FV-0001."], "factura": 1, "numero": "FV-0001"}`).
- `403` si el rol no tiene `ventas.gestionar`.

Para anular se envía `POST /api/ventas/facturas/<id>/anular/` con `{"motivo": "El cliente canceló el pedido antes del despacho"}` (de 10 a 255
caracteres). Responde `200` con la factura en estado `ANULADA` y deja un movimiento `DEVOLUCION_VENTA` por línea. Errores: `400` si el motivo
es muy corto, `409` si la factura ya estaba anulada (`{"detail": ["La factura FV-0001 ya está anulada."]}`) y `403` si el rol no tiene
`ventas.anular`.

## Ejemplo: anotar la guía, despachar y consultar el estado

La guía **se genera en el portal de la transportadora antes de facturar** y se anota en la venta: `POST /api/ventas/facturas/` acepta
`transportadora` y `numero_guia` (opcionales; con número, la transportadora es obligatoria) y la guía nace en la misma transacción que la factura,
en estado `POR_DESPACHAR`. Si no se anotó, la factura aparece en `GET /api/envios/pendientes/` y se anota después:

```bash
curl -X POST http://localhost:8000/api/envios/facturas/1/guia/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"transportadora": "INTERRAPIDISIMO", "numero_guia": "700187211301"}'
```

Responde `201` con la guía. Los espacios del número se quitan; un número de Interrapidísimo que no tenga 12 dígitos se acepta, pero la guía trae
`aviso_formato`. Si la factura ya tenía una guía **por despachar**, esa se anula y la nueva la reemplaza; si ya salió, no se puede reemplazar.
Errores: `400` si el número ya está asignado a otra factura de esa transportadora, la factura está anulada o ya se gestionó como devolución;
`403` si el rol no tiene `envios.anotar`.

Para despachar se arma la **relación de despacho** con las guías `POR_DESPACHAR` de **una misma transportadora** (hasta 100). `token` es un UUID que
genera el formulario y evita crear la relación dos veces:

```bash
curl -X POST http://localhost:8000/api/envios/relaciones/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"transportadora": "INTERRAPIDISIMO", "guias": [1, 2, 3], "responsable": "Bodega", "token": "9d2f4b6e-1c3a-4e58-b7d0-6a8c2e41f357"}'
```

Responde `201` con la relación (`RD-0001`) y sus guías, ya `EN_TRANSITO`; el PDF para firmar está en `GET /api/envios/relaciones/<id>/pdf/`. Es
atómica: si **una** guía no sirve (no existe, no está por despachar, es de otra transportadora o su factura está anulada) responde `400` con todos
los problemas y no cambia ninguna ni gasta el consecutivo. `409` si ese `token` ya generó una relación
(`{"detail": ["Esta relación ya se creó como RD-0001."], "relacion": 1, "codigo": "RD-0001"}`). Exige `envios.gestionar`.

El estado se cambia a mano con `POST /api/envios/guias/<id>/estado/` (`{"estado": "EN_NOVEDAD", "nota": "Dirección errada"}`). Las transiciones son
`POR_DESPACHAR → EN_TRANSITO | ANULADA`, `EN_TRANSITO → ENTREGADA | EN_NOVEDAD | DEVUELTA` y `EN_NOVEDAD → EN_TRANSITO | ENTREGADA | DEVUELTA`; las
guías entregadas, devueltas y anuladas ya no se mueven. **Novedad y devolución exigen una `nota` de al menos 5 caracteres.** Un salto no permitido o
una nota corta responden `400`.

Con `POST /api/envios/guias/<id>/rastrear/` (cuerpo opcional `{"forzar": true}`) el sistema le pregunta a Track123 por el estado real y lo aplica por
las mismas transiciones. **Nunca se llama solo**, y solo para Interrapidísimo. La respuesta es el detalle de la guía más `aviso` (qué se ignoró
o por qué no hubo cambio; vacío si todo fue bien). Errores:

- `429` si la guía se consultó hace menos de 10 minutos (`{"detail": ["Esta guía se consultó hace poco: intenta de nuevo en 7 min."], "segundos": 420}`).
- `503` si el rastreo está apagado o sin clave, si Track123 no respondió o si rechazó la clave: la guía no cambia.
- `400` si la guía es de otra transportadora, está anulada o reemplazada, ya terminó (entregada o devuelta, con su respuesta guardada), la cuota de
  registros está en la reserva o Track123 rechazó la guía.
- `403` si el rol no tiene `envios.gestionar`.

Cuando la guía llega devuelta, `POST /api/envios/guias/<id>/devolucion/` (`envios.devolucion`) registra la devolución en cartera con la misma regla
de la HU 7.3: las prendas vuelven al inventario **una sola vez** y la factura queda en `DEVOLUCION`. `400` si la guía no está devuelta o la
factura ya se gestionó. El flete (`PATCH /api/envios/guias/<id>/flete/` con `{"valor_flete": 12000}`, un entero de 0 a 10.000.000) se guarda en la
guía; si la guía está devuelta, es además el `flete_vendedor`: se registra y se reporta en el resumen, pero no se descuenta de nada.

Anular una factura (`POST /api/ventas/facturas/<id>/anular/`) con la guía ya despachada se rechaza con `400`; con la guía por despachar, se anula
también la guía.

## Ejemplo: remitir lotes a lavandería y asentar la recepción

Primero se consultan los lotes que están en la planta (`GET /api/lavanderia/lotes-disponibles/`), la lavandería (`GET /api/lavanderia/proveedores/`) y
las recetas de lavado (`GET /api/lavanderia/recetas/`, cuyo `codigo` se envía como `receta_id`). La remisión saca de la planta los lotes
indicados (pasan a `EN_TRANSITO`) y calcula el `costo_estimado` con la tarifa de la receta de cada lote.

```bash
curl -X POST http://localhost:8000/api/lavanderia/remisiones/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"lavanderia_id": 4, "fecha_emision": "2026-11-02", "fecha_entrega_estimada": "2026-11-06", "transportador_nombre": "Transportes Andina", "vehiculo_placa": "ABC123", "tulas_bultos": 2, "peso_kg": "38.5", "lotes": [{"lote_id": 12, "cantidad": 40, "receta_id": "REC-SW-01", "instrucciones_especiales": "Bigotes suaves"}]}'
```

Respuesta `201` con la remisión (`REM-LAV-2026-0001`, estado `EN_TRANSITO`), la lavandería, el detalle de lotes, `total_prendas` y `costo_estimado` (tarifa real de la receta elegida o `0` si no lleva receta).
Errores: `400` si no hay lotes, un lote se repite, el proveedor no pertenece a la categoría `LAVANDERIA` o está inactivo, un lote ya no está en la planta o ya fue recibido, o la cantidad difiere del tamaño completo del lote (no se permiten remisiones parciales); `403` si el rol no tiene `lavanderia.gestionar`.

Cuando la lavandería devuelve la mercancía se asienta la recepción contra la remisión, con el cotejo de **cada** lote de ella y la factura o remisión externa obligatoria. Por lote,
`cantidad_recibida_conforme` + `cantidad_merma` + `cantidad_danada` debe sumar exactamente lo enviado (se acepta `0` conformes cuando el lote se pierde por completo):

```bash
curl -X POST http://localhost:8000/api/lavanderia/recepciones/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"remision_id": 1, "fecha_recepcion": "2026-11-06", "factura_remision_externa": "FV-8841", "lotes": [{"lote_id": 12, "cantidad_recibida_conforme": 36, "cantidad_merma": 2, "motivo_merma": "Faltaron dos prendas en la entrega", "cantidad_danada": 2, "tipo_dano": "Quemadura de permanganato"}]}'
```

Respuesta `201` con el acta (`REC-LAV-2026-0001`): totales enviado, conforme, merma y dañadas, `costo_total_perdida` (merma más dañadas por el
`costo_unitario_prenda` real tomado de la orden de producción o enviado en el cuerpo) y `costo_servicio_lavado`. La remisión pasa a `RETORNADA` y cada lote vuelve a la planta **conservando intacta su cantidad original** (`Lote.cantidad`), mientras que las conformes quedan registradas en el acta para `GET /api/calidad/pendientes/` (un lote con `0` conformes no entra a inspección). Errores: `400` si falta `factura_remision_externa`, la suma no cuadra (`«… deben sumar exactamente las 40 und enviadas»`), hay merma sin `motivo_merma` o dañadas sin `tipo_dano`, hay pérdidas sin costo calculado en la orden ni `costo_unitario_prenda`, faltan lotes de la remisión por cotejar o uno no es de ella, o la remisión ya fue retornada o está anulada.

## Ejemplo: conciliar un pago contraentrega

Cuando la transportadora gira el recaudo de una factura emitida (`estado_cobro` `POR_COBRAR`) cuya guía vigente está `ENTREGADA`, se confirma el pago (HU 7.3 y 7.5).
Exige `ventas.conciliar` (Gerente y Secretaria): el Vendedor factura pero no confirma su propio pago.

```bash
curl -X POST http://localhost:8000/api/ventas/facturas/1/conciliar/   -H "Authorization: Bearer <access>" -H "Content-Type: application/json"   -d '{"nota": "Giro de la transportadora del 12 de noviembre"}'
```

Responde `200` con la factura en `estado_cobro` `PAGADO`, la fecha de cobro y quién la cobró. El `valor_a_recaudar` se suma a la única caja de la empresa y la `nota`
queda en el movimiento de cartera (la factura no cambia sus observaciones). Si la factura no tiene guía, la `nota` es obligatoria (mínimo 10 caracteres).
Errores: `400` si la guía no está entregada (el mensaje dice su estado), falta la nota sin guía, la factura está anulada o ya fue gestionada, o se envía
`estado_cobro` `DEVOLUCION`; `404` si no existe; `403` sin `ventas.conciliar`. Cada factura trae `accion_cartera`: `CONFIRMAR_PAGO`, `CONFIRMAR_SIN_GUIA`,
`REGISTRAR_DEVOLUCION`, `ESPERAR_GUIA` o `NINGUNA`.

La devolución tiene un solo camino: `POST /api/envios/guias/<id>/devolucion/` (`envios.devolucion`) sobre una guía `DEVUELTA`; reingresa las prendas una sola vez.

El resumen está en `GET /api/ventas/cartera/resumen/` (`total_por_cobrar`, `conteo_por_cobrar`, `total_recaudado`, `conteo_pagadas`, `total_devoluciones`,
`conteo_devoluciones` y `saldo_financiero`, que llega en `null` sin `ventas.conciliar`). Las cifras del día del panel de ventas están en `GET /api/ventas/panel/`
(`facturas_hoy`, `vendido_hoy`, `anuladas_hoy`, `por_cobrar`, `facturas_por_cobrar`), calculadas en la base de datos.

## Ejemplo: seguir la trazabilidad de un lote

```bash
curl "http://localhost:8000/api/trazabilidad/buscar/?codigo=op-0007-l01" -H "Authorization: Bearer <access>"
# {"tipo": "lote", "codigo": "OP-0007-L01"}
curl http://localhost:8000/api/trazabilidad/lotes/OP-0007-L01/ -H "Authorization: Bearer <access>"
```

La ficha trae `referencia`, `orden`, `materiales`, `etapas`, `lavanderia`, `calidad` e `ingreso`; cada uno es `{"acceso": false}` si el
rol no consulta ese módulo. `conciliacion` lista los pasos con `cantidad`, `pendiente` y, frente al paso anterior, `diferencia`,
`porcentaje`, `justificada` y `sin_justificar`. Una búsqueda sin resultado responde `200` con `{"tipo": null}`; una ficha inexistente,
`404`. La de una factura (`/api/trazabilidad/facturas/FV-0009/`) trae `venta`, `existencias` (movimientos y `lotes_de_origen`),
`envio` (guías con `eventos`) y `cobro`.

## Ejemplo: consultar el reporte gerencial

Es solo lectura y exige `reportes.ver`. Los filtros son opcionales, se combinan y van en la URL; las opciones válidas de cada uno salen de
`GET /api/reportes/metadatos/`. Aquí, las ventas ya recaudadas de un tipo de jean en el período de la entrega:

```bash
curl "http://localhost:8000/api/reportes/gerencial/?desde=2026-10-19&hasta=2026-11-09&tipo_jean=SLIM&estado_cobro=PAGADO"   -H "Authorization: Bearer <access>"
```

Responde `200` con `filtros_aplicados` y cuatro bloques de datos:

- `kpis`: órdenes, prendas planificadas, aptas y marras, `tasa_calidad_pct`, facturas emitidas, unidades vendidas, `ingresos_totales`, `utilidad_bruta`
  (la base gravable menos el costo de fábrica estimado), `recaudado_periodo`, `pendiente_recaudo_periodo`, `saldo_financiero_empresa`, `devoluciones_guias` y `flete_devoluciones_total`.
- `consolidado_tipo_jean`: producción y ventas agrupadas por tipo de jean.
- `ordenes_produccion`: una fila por orden con su calidad (`tasa_calidad_pct`) y el avance de los lotes (`avance_lotes_pct`).
- `ventas_por_referencia` (con `margen_pct`), `ventas_detalle` (las 250 líneas más recientes) y `devoluciones_por_vendedor` (`vendedor_id`, `vendedor_nombre`, `guias_devueltas`, `flete_vendedor` — solo informativo, sin descuento).

Solo cuentan las facturas emitidas (las anuladas no). Los datos salen de dos vistas SQL materializadas; en PostgreSQL cada consulta las refresca antes de leer.

## Mantener la documentación al día

La referencia se actualiza sola al cambiar el código. Para que un endpoint nuevo quede bien documentado:

1. Dale un `serializer_class`, o usa `@extend_schema` con `request` y `responses` si la vista es un `APIView`.
2. Añade `summary`, `description` y `tags` (ver `apps/inventory/views.py` como modelo).
3. Valida el esquema: `python manage.py spectacular --validate --file schema.yml` debe terminar sin errores (borra después `schema.yml`).
