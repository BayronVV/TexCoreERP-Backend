# TexCore — Backend

API REST del ERP TexCore (gestión y trazabilidad de producción de jeans).

**Stack:** Python 3.12+ · Django 5.2 LTS · Django REST Framework · PostgreSQL en Supabase

## Estructura

```
backend/
├── config/            # Configuración del proyecto (settings, urls, wsgi/asgi)
├── apps/              # Un módulo de Django por área de negocio
│   ├── core/          # Transversal: endpoints de salud, modelo base (borrado lógico), permisos
│   ├── users/         # Usuarios, roles y permisos, recuperación de contraseña
│   ├── inventory/     # Proveedores, catálogo, órdenes de salida, kardex, evidencias, alertas y costo promedio
│   ├── purchasing/    # Órdenes de compra (crear, aprobar) y recepción de mercancía
│   ├── references/    # Referencias de jean (variantes, imágenes) y ficha técnica de consumo por unidad
│   ├── production/    # Simulación de material, órdenes y lotes, tiempos, recursos, monitor, costeo y lavandería (remisión y recepción)
│   ├── quality/       # Control de calidad: catálogo de defectos, inspecciones y marras de los lotes
│   ├── finished/      # Producto terminado: ingreso de las aptas, existencias por talla, libro de movimientos y ajuste manual
│   ├── sales/         # Ventas: clientes, precios, factura POS interna (PDF, anulación) y cartera contraentrega
│   ├── shipping/      # Envíos: guías, relaciones de despacho (PDF), devolución física y rastreo con Track123
│   └── reports/       # Reportes gerenciales sobre vistas SQL materializadas (sin tablas propias)
├── docs/              # Documentación (sitio MkDocs): manuales, arquitectura, modelo de datos
├── mkdocs.yml         # Configuración del sitio de documentación
├── manage.py
├── requirements.txt
└── .env.example       # Plantilla de variables de entorno (sin secretos)
```

Son 9 apps con modelos (61 tablas) más `reports`, que solo lee dos vistas SQL materializadas. Los módulos nuevos
se agregan como `apps/<modulo>/` y se registran en `INSTALLED_APPS`.

**Estado: proyecto cerrado con el Sprint 4.** Sprints 1–4 cerrados, con las 20 historias de los Sprints 3 y 4 con la Definición de Hecho
completa ([registro de aceptación](docs/gestion/registro-de-aceptacion.md)). Entregas del Sprint 4: compras `TE-178`,
inventario/lavandería `TE-170`/`TE-171`/`TE-172`, seguridad/observabilidad/CI `TE-175`/`TE-179`/`TE-180`/`TE-181`, costo de fábrica
`TE-174`, cartera-guías `TE-173`, reportes/filtros `TE-177`, marras (liquidación y reproceso) `TE-169`, trazabilidad `TE-176`,
deuda técnica `TE-184` (reinicio de la demo `TE-183`, ambientes separados `TE-185`, BPMN/MER verificables y libros inmutables
`TE-188`), gestión del proyecto `TE-186`/`TE-189`, sustentación `TE-187` y documentación `TE-182`.
Cifras: 1158 pruebas del backend, 278 del frontend, 134 rutas, 179 operaciones en OpenAPI y 61 tablas.
En producción: API <https://texcore-api.onrender.com> y sistema <https://texcore-web.onrender.com>; los datos de esos servidores son simulados.

## Documentación

- **API interactiva (Swagger):** con el servidor en marcha, <http://localhost:8000/api/docs/> (también `/api/redoc/` y `/api/schema/`).
  Se genera desde el código con drf-spectacular. En producción está publicada en <https://texcore-api.onrender.com/api/docs/>
  (`API_DOCS_ENABLED=true` en Render); solo describe la API: cada ruta sigue exigiendo sesión y permiso.
- **Sitio publicado:** <https://bayronvv.github.io/TexCoreERP-Backend/> (se actualiza solo al fusionar cambios de `docs/` en `main`).
- **Manuales y arquitectura:** `pip install -r requirements-dev.txt` y luego `mkdocs serve`
  (usa `mkdocs serve -a 127.0.0.1:8001` si el backend ya ocupa el puerto 8000).
  Incluye manual técnico (arquitectura, módulos y reglas, roles y permisos, API, modelo de datos y convenciones), manual del sistema,
  manual de usuario y ficha técnica. `mkdocs build --strict` falla si hay un enlace roto.
- **Modelo de datos:** `python manage.py generar_erd --salida docs/modelo-de-datos.md` regenera el diagrama
  entidad-relación (Mermaid) desde los modelos.

## Levantar en local

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env                 # Linux/macOS: cp .env.example .env
# Edita .env: DJANGO_SECRET_KEY y DATABASE_URL (ver abajo)
python manage.py migrate
python manage.py seed_admin
python manage.py runserver
```

La API queda en http://localhost:8000. Con `DATABASE_URL` vacío se usa SQLite local, así no se toca Supabase.

## Variables de entorno

| Variable               | Obligatoria | Descripción |
|------------------------|-------------|-------------|
| `DJANGO_SECRET_KEY`    | Sí en producción | Clave criptográfica de Django. |
| `DJANGO_DEBUG`         | No (`false`) | `true` solo en desarrollo. |
| `DJANGO_ALLOWED_HOSTS` | No | Hosts permitidos, separados por coma. |
| `APP_ENV`              | No (`local`) | Nombre del entorno que muestra `/api/health/`. |
| `DATABASE_URL`         | Recomendada | Cadena de Supabase (*Session pooler*). Vacía = SQLite local. |
| `DB_SSL_REQUIRE`       | No (`true`) | Supabase exige SSL. |
| `DB_CONN_MAX_AGE`      | No (`0`) | Segundos que se reutiliza la conexión (0 con runserver). |
| `DB_PROD_REF`          | Recomendada | Referencia pública del proyecto de producción (`texcore-prod`): con `DJANGO_DEBUG=true` la app no arranca contra esa base. Tu `DATABASE_URL` local va a `texcore-dev`. |
| `NUM_PROXIES`          | No (`0`) | Proxies delante del backend; 0 ignora `X-Forwarded-For`. |
| `CORS_ALLOWED_ORIGINS` | No | Orígenes del frontend autorizados. |
| `FRONTEND_URL`         | No | URL del frontend para armar el enlace del correo de recuperación. |
| `EMAIL_*`, `DEFAULT_FROM_EMAIL` | No | Envío de correo (por defecto se imprime en la consola). Ver `.env.example`. |
| `API_DOCS_ENABLED`     | No (igual que `DJANGO_DEBUG`) | `true` publica `/api/docs/`, `/api/redoc/` y `/api/schema/` en producción; por defecto están apagadas. |
| `MEDIA_ROOT`           | No | Carpeta de las evidencias de inventario (por defecto `backend/media/`). |
| `TRACK123_API_KEY`     | No | Clave de la API de Track123 para consultar el estado de las guías (HU 7.2). Secreto: solo en el `.env` local y en Render, nunca en el repositorio. Vacía = rastreo apagado. |
| `TRACK123_ENABLED`     | No (`false`) | `true` enciende el rastreo. Se apaga solo al correr `manage.py test`. |
| `TRACK123_BASE_URL`, `TRACK123_TIMEOUT`, `TRACK123_COOLDOWN_MINUTES`, `TRACK123_QUOTA_RESERVE` | No | Ruta de la API (`…/tk/v2.1`), segundos de espera (10), minutos de enfriamiento por guía (10) y cuota de reserva de registros (10). |
| `SEED_DEMO_ON_DEPLOY`  | No (`false`) | `true` corre `seed_demo_completo --permitir-produccion` al final del `migrate` del arranque (datos simulados, idempotente; un fallo no impide el arranque). |

Base de datos por entorno: **texcore-dev** (desarrollo diario, rama
`pruebas`) y **texcore-prod** (rama `main`). Solo cambia `DATABASE_URL`.

## Seed de datos

Para entrar por primera vez al ERP hace falta una cuenta con rol
`ADMIN` (los registros nuevos quedan en `PENDING` hasta que un admin
les asigna rol). Créala con:

```powershell
python manage.py seed_admin
```

Es idempotente (se puede correr varias veces sin duplicar la cuenta) y
usa valores de ejemplo **solo válidos con `DJANGO_DEBUG=true`** si no defines
`ADMIN_EMAIL` / `ADMIN_PASSWORD` en `.env` (ver `python manage.py seed_admin --help`).
Fuera de desarrollo el comando se niega a usarlos. En texcore-prod pasa una contraseña propia:

```powershell
python manage.py seed_admin --email tu-correo@empresa.com --password "Otra#Clave1"
```

`--reset-password` fuerza la contraseña también si la cuenta ya existía.

## Endpoints

Salvo los marcados como públicos, todos exigen `Authorization: Bearer <access>`.

| Método | Ruta | Permiso | Descripción |
|--------|------|---------|-------------|
| GET | `/api/health/`, `/api/health/db/` | público | Estado del servidor y de la base. |
| POST | `/api/register/` | público | Solicitud de cuenta; queda en rol `PENDING` con el área pedida. |
| POST | `/api/token/`, `/api/token/refresh/` | público | Login JWT. El correo no distingue mayúsculas; cada refresh entrega un refresh nuevo. |
| GET | `/api/auth/me/` | sesión | Usuario activo con su rol y permisos efectivos. |
| POST | `/api/auth/password-reset/` | público | Pide el correo de recuperación. Responde igual exista o no la cuenta. |
| POST | `/api/auth/password-reset/validate/` | público | `{token}`: ¿el enlace sigue vigente? Devuelve `purpose` y el correo. |
| POST | `/api/auth/password-reset/confirm/` | público | `{token, password, password_confirm}`: guarda la nueva contraseña. |
| GET, POST | `/api/users/` | `seguridad.ver` / `seguridad.gestionar` | Lista usuarios / crea uno y le envía la invitación. |
| GET, PATCH, DELETE | `/api/users/<id>/` | `seguridad.ver` / `seguridad.gestionar` | Ver, cambiar rol, activar/desactivar, borrado lógico. |
| POST | `/api/users/<id>/invite/` | `seguridad.gestionar` | Reenvía el enlace para definir contraseña. |
| GET, POST | `/api/roles/` | `seguridad.ver` / `seguridad.roles` | Roles con sus permisos y cantidad de usuarios / crear rol. |
| GET, PATCH, DELETE | `/api/roles/<id>/` | `seguridad.ver` / `seguridad.roles` | Ver, editar permisos, eliminar (solo roles no base y sin usuarios). |
| GET | `/api/permissions/` | `seguridad.ver` | Catálogo de permisos por módulo. |

Las rutas de cada módulo de negocio se describen más abajo (inventario, compras, referencias, producción, lavandería, calidad, producto terminado, ventas, envíos y reportes). El mapa completo
está en [`docs/api.md`](docs/api.md) y la referencia exacta en Swagger.

## Roles y permisos (HU 1.4)

Tablas `seguridad_rol`, `seguridad_permiso` y `seguridad_rol_permiso`
(modelos `Role`, `ModulePermission`, `RolePermission` en `apps/users`).
`CustomUser.role` es una llave foránea a `seguridad_rol.code`: la columna
sigue guardando el código (`ADMIN`, `VENDEDOR`...), así el JWT y el
frontend no cambian.

- Cada módulo tiene los permisos `<modulo>.ver` y `<modulo>.gestionar`;
  Seguridad además tiene `seguridad.roles`, `seguridad.accesos` y `seguridad.auditoria`, Compras `compras.aprobar`, Producto terminado `producto_terminado.ajustar`, Ventas
  `ventas.precios`, `ventas.anular` y `ventas.conciliar`, y Envíos `envios.anotar` y `envios.devolucion`. En total son 34 permisos; la matriz rol → permiso está
  en [`docs/roles-y-permisos.md`](docs/roles-y-permisos.md).
- `ADMIN` tiene todos los permisos de forma implícita y no se puede
  restringir. `PENDING` no puede tener permisos.
- Reglas de RF03: nadie cambia su propio rol ni se desactiva o elimina a
  sí mismo, y siempre debe quedar al menos un administrador activo que
  pueda entrar (una cuenta invitada sin contraseña no cuenta).
- Delegación: alguien con `seguridad.gestionar` o `seguridad.roles` que no
  es ADMIN puede administrar roles y usuarios operativos, pero no puede
  crear ni tocar administradores, asignar roles con permisos de Seguridad,
  dar o quitar permisos de Seguridad, ni editar los permisos de su propio
  rol. Así nadie puede fabricarse un administrador.
- "Registrar y modificar" en un módulo exige también "Ver" ese módulo.
- Los datos iniciales salen del diagrama de casos de uso
  (migración `0003_roles_y_permisos`); después se administran desde la
  pantalla "Roles y permisos".

**Validación en cada ruta (TE-77):** las vistas declaran
`permission_classes = [HasPermission]` y `required_permissions`
(`apps/core/permissions.py`). DRF lo ejecuta antes del handler en cada
petición, con el usuario del JWT ya resuelto (un middleware clásico de
Django no lo tendría todavía). Si una vista no declara el permiso, se
niega el acceso.

```python
class MiVista(generics.ListCreateAPIView):
    permission_classes = [HasPermission]
    required_permissions = {"GET": "inventario.ver", "POST": "inventario.gestionar"}
```

## Sesión (RF01)

El access token dura 15 minutos y el refresh 30, y cada refresh entrega uno
nuevo: la sesión vence tras 30 minutos sin uso. El login tiene un límite de
10 intentos por minuto por IP.

## Recuperación de contraseña (HU 1.3)

1. `POST /api/auth/password-reset/` con el correo. Si la cuenta existe y
   está activa se envía un enlace `FRONTEND_URL/restablecer-contrasena?token=...`.
2. El token es aleatorio (`secrets.token_urlsafe`), se guarda solo su
   SHA-256 en `seguridad_token_recuperacion`, vence en 15 minutos (RF02),
   sirve una sola vez y pedir uno nuevo invalida los anteriores.
3. Límites: 5 solicitudes por hora por IP (la IP de la conexión; ver
   `NUM_PROXIES` si hay un proxy delante) y 3 correos por hora por usuario.
   Si el correo no se puede enviar la respuesta es la misma, para no
   revelar qué cuentas existen.
5. Al cambiar la contraseña se cierran las sesiones abiertas: los tokens
   emitidos antes dejan de servir.
4. Las cuentas creadas por un administrador reciben el mismo tipo de
   enlace (`purpose=invite`, vigencia 48 h) para definir su contraseña.

En desarrollo el correo se imprime en la consola del `runserver`; ver
`.env.example` para guardarlo como archivo o enviarlo por SMTP.

## Despliegue

Render (Web Service Python) con gunicorn. Pasos, variables de entorno, CORS y
limitaciones en [`docs/despliegue-render.md`](docs/despliegue-render.md).

## Pruebas

```powershell
python manage.py check
python manage.py test        # 1158 pruebas; usa SQLite temporal, nunca la base en la nube
python manage.py test apps.production   # solo un módulo
python manage.py spectacular --validate --fail-on-warn --file schema.yml   # valida el esquema OpenAPI (borra después schema.yml)
```

## Convenciones

- Borrado lógico, nombres y migraciones: [docs/convenciones-base-de-datos.md](docs/convenciones-base-de-datos.md)
- Ramas: trabajo diario en `pruebas` (ramas `feature/*` salen de ella); `main`
  solo recibe merges aprobados por Pull Request.

## Inventario (HU 2.1 a 2.4)

App `apps/inventory`. Todo bajo `/api/inventario/`; ver requiere `inventario.ver` y registrar `inventario.gestionar`.

| Endpoint | Qué hace |
|----------|----------|
| `GET metadatos/` | Categorías, unidades compatibles y reglas del catálogo (las pantallas las leen de aquí). |
| `GET productos/` | Productos **con existencias**, para Inventario. Solo lectura. |
| `GET/POST catalogo/`, `GET/PATCH/DELETE catalogo/<id>/` | Catálogo de telas e insumos (HU 2.2). **No expone existencias**: el saldo solo cambia con movimientos. Filtros `?categoria=` y `?q=`. |
| `GET/POST/DELETE catalogo/<id>/imagen/` | Imagen de referencia (JPG/PNG/WEBP, máx. 2 MB). Se guarda en la base y se sirve con sesión. |
| `GET/POST proveedores/`, `GET/PATCH/DELETE proveedores/<id>/` | Proveedores (HU 2.1, RF04). NIT único entre activos; `?q=`, `?categoria=`, `?archivados=1`. |
| `POST proveedores/<id>/restaurar/` | Reactiva un proveedor archivado (si su NIT sigue libre). |
| `POST ingresos/` | Ingreso. Compras: proveedor (id de la lista) y lote obligatorios. Pantalones: solo cerrando la orden OP/LV que los fabricó. |
| `GET/POST ordenes/` | Salidas con varias líneas ("cesta"). Numeran `OP-0001` (producción) y `LV-0001` (lavandería). |
| `POST ordenes/<id>/anular/` | Anula una orden en proceso y devuelve el stock. |
| `GET movimientos/` | Kardex: cada cambio de saldo con saldo antes y después. |
| `POST movimientos/<id>/evidencias/`, `POST ordenes/<id>/evidencias/` | Fotos JPG/PNG/WEBP o PDF (5 MB, hasta 10). Se validan por contenido. |
| `GET evidencias/<id>/archivo/` | Descarga con sesión; los archivos no son públicos. |
| `GET alertas/` | Productos cuyo saldo llegó al mínimo. |

**Catálogo (RF05).** Cada producto tiene una categoría (telas, hilos, cierres, botones y remaches,
etiquetas y empaque, químicos, otros insumos, pantalón genérico, producto terminado) que fija su tipo,
las unidades compatibles y los datos obligatorios: las **telas** exigen ancho útil (0 a 5 m, lo usa el
corte computarizado) y las telas y los hilos exigen composición con porcentajes que sumen 100
(`80% algodón / 20% nylon`). El código se asigna solo por categoría (`TEL-0001`, `HIL-0001`...). La
categoría y la unidad no cambian cuando el producto ya tiene movimientos.

**Proveedores (RF04).** NIT con 6 a 10 dígitos y dígito de verificación opcional (se guarda normalizado;
`890.900.001-4` y `890900001-4` son el mismo). Se clasifican por el tipo de insumo que suministran. Los
ingresos de compra eligen un proveedor activo y el kardex guarda también su nombre de ese momento. Los
"insumos vinculados" son los distintos productos que se han recibido de él.

Flujo: `OP` saca tela e insumos y al terminar entra el pantalón genérico; `LV` saca genéricos
más botones e insumos y al volver entra el producto terminado del modelo. Una salida con stock
insuficiente se rechaza completa y devuelve `faltantes`. Los saldos se bloquean por fila, así
que dos salidas simultáneas no pueden dejar el stock en negativo.

Las imágenes del catálogo viven en la base (columna `imagen`), por eso sobreviven a los redespliegues. Las evidencias se guardan en `MEDIA_ROOT` (por defecto `backend/media/`, ignorado por git).
En producción hay que moverlas a Supabase Storage.

`python manage.py seed_inventario` crea proveedores y un catálogo de ejemplo (solo con `DJANGO_DEBUG=true`).

**Costo promedio.** Una compra puede traer `costo_unitario`; el producto guarda su costo promedio ponderado móvil
(`(existencias × promedio + compra × costo) / (existencias + compra)`) y cada línea de una orden de salida guarda una foto del costo
con que salió el material (migración `0005_costo_de_compras`). Es la base del costeo de producción.

**Migraciones 0002 y 0003.** La 0002 convierte el texto libre `proveedor` de los movimientos en
`proveedor_nombre` (no se pierde el historial) y agrega la llave `proveedor`; la 0003 clasifica los
productos anteriores por su nombre. Si la base la comparte un backend desplegado con la versión anterior,
esa versión falla en el historial de movimientos hasta que se despliegue la nueva.

## Compras (órdenes de compra y recepción)

App `apps/purchasing`. Todo bajo `/api/compras/`. Producción crea la orden, el Gerente la aprueba y el Almacenista recibe la mercancía.

| Endpoint | Permiso | Qué hace |
|----------|---------|----------|
| `GET/POST ordenes/` | `compras.ver` / `compras.gestionar` | Lista (filtros `estado`, `proveedor`, `q`) y crea una orden en borrador (`OC-0001`). |
| `GET/PATCH ordenes/<id>/` | `compras.ver` / `compras.gestionar` | Consulta y edita mientras es borrador. |
| `POST ordenes/<id>/aprobar/` | `compras.aprobar` | El Gerente la aprueba; desde entonces se puede recibir. |
| `POST ordenes/<id>/cancelar/`, `cerrar/` | `compras.gestionar` | Cancelar (sin recepciones) o cerrar (con recepciones parciales); exigen el motivo. |
| `GET/POST recepciones/` | `compras.ver` / `inventario.gestionar` | Recibe varios productos en una sola transacción (`RC-0001`), contra una orden aprobada o suelta. |
| `GET metadatos/` | `compras.ver` | Estados y tolerancia de exceso (5 %). |

Cada fila recibida entra al almacén con la misma regla que un ingreso (stock, costo promedio y kardex). Quien creó la orden no puede recibirla.
Estados: borrador, aprobada, recibida parcial, recibida, cerrada y cancelada. Permisos y datos iniciales: migración `users/0008_permisos_compras`.

## Referencias de jean y ficha técnica (HU 3.1 y 3.2)

App `apps/references`. Permisos `referencias.ver` / `referencias.gestionar` y `fichas_tecnicas.ver` / `fichas_tecnicas.gestionar`.

| Endpoint | Qué hace |
|----------|----------|
| `GET/POST referencias/`, `GET/PATCH/DELETE referencias/<id>/` | Catálogo de modelos de jean (`REF-0001`) con tallas y colores (hasta 60 variantes). Filtros por texto, estado, ajuste, talla y color. |
| `POST referencias/<id>/estado/` | Borrador → activa → descontinuada. Activar exige una variante y una imagen. Solo se archiva una referencia no activa. |
| `POST referencias/<id>/imagenes/`, `GET/DELETE referencias/imagenes/<id>/archivo/`, `POST referencias/imagenes/<id>/principal/` | Hasta 5 fotos del prototipo (2 MB, JPG/PNG/WEBP) guardadas en la base. |
| `GET/PUT/DELETE referencias/<id>/ficha/` | Ficha técnica de consumo por unidad: materiales con cantidad por prenda y merma. |
| `GET/POST/DELETE referencias/<id>/ficha/documento/` | PDF de la ficha extensa (5 MB). |
| `GET inventario/fichas-tecnicas/`, `GET inventario/fichas-tecnicas/<id>/consumo/?cantidad=N` | Referencias activas para elegir en una orden y consumo contra el stock. |
| `GET referencias/metadatos/` | Estados, ajustes y tipos de lavado. |

`python manage.py seed_demo_referencias` crea referencias en sus tres estados con fotos y fichas (solo con `DJANGO_DEBUG=true`).

## Producción y trazabilidad (HU 4.1 a 4.6)

App `apps/production`. Todo bajo `/api/produccion/`. Ver requiere `produccion.ver`; crear, anular, controlar tiempos, asignar recursos y registrar tarifas requiere `produccion.gestionar`.

| Endpoint | Qué hace |
|----------|----------|
| `POST simulacion/` | Simula producir N prendas (con lotes): viable, faltantes, máximo producible, cuello de botella y cobertura por lote. Solo lectura (HU 4.1). |
| `GET/POST ordenes/`, `GET ordenes/<id>/`, `POST ordenes/<id>/anular/` | Órdenes `OP-0001` con lotes `OP-0001-L01` y tallas; crear descuenta el material de la ficha, anular lo devuelve (HU 4.2). |
| `POST lotes/<id>/<accion>/`, `GET lotes/<id>/historial/` | `iniciar`, `pausar`, `reanudar`, `completar` sobre la etapa en curso (corte → confección → terminación) e historial de eventos (HU 4.3). |
| `GET/POST operarios/`, `GET/PATCH operarios/<id>/`, `GET/POST maquinas/`, `GET/PATCH maquinas/<id>/` | Catálogos de operarios (`OPE-0001`) y máquinas (`MAQ-0001`) (HU 4.4). |
| `POST lotes/<id>/asignar/`, `POST lotes/<id>/desvincular/`, `GET lotes/<id>/asignaciones/` | Asigna, reasigna o quita operario y máquina de una etapa; historial (HU 4.4). |
| `GET monitor/` | Tablero de lotes en cuatro columnas con alertas por tiempo detenido (HU 4.5). |
| `GET/POST tarifas/`, `GET ordenes/<id>/costos/` | Tarifas de mano de obra por minuto (historial) y liquidación de la orden: materiales + mano de obra, costo por prenda (HU 4.6). |

Reglas clave: el estado de lotes y órdenes se calcula (no se guarda), el tiempo neto no cuenta las pausas, y la liquidación usa la foto del
costo del material y la tarifa vigente a la fecha de fin de cada etapa. Detalle en [`docs/modulos.md`](docs/modulos.md).

## Control de calidad (HU 6.1)

App `apps/quality`. Todo bajo `/api/calidad/`. Ver requiere `calidad.ver`; crear defectos e inspeccionar requiere `calidad.gestionar` (Terminación y Jefe de Producción; el Gerente solo consulta).

| Endpoint | Qué hace |
|----------|----------|
| `GET/POST defectos/`, `GET/PATCH defectos/<id>/` | Catálogo de defectos `DEF-0001`, corregibles o incorregibles; nombre único sin importar mayúsculas; se desactivan, no se borran (RF19). |
| `GET pendientes/` | Lotes devueltos de lavandería por inspeccionar, con lo recibido conforme. |
| `GET/POST inspecciones/`, `GET inspecciones/<id>/` | Inspección `INS-0001` de un lote: aptas + marras desglosadas por defecto = recibidas conformes. Una por lote (doble inspección: 409) y sin `PUT`/`DELETE` (RF20). |

Desde la HU 6.4 (TE-169) la inspección queda **valorada** (costo por apta y precio de remate de las marras), se puede **anular con motivo** si se digitó mal y las marras van a **liquidación** y, si son corregibles, a **reproceso** (un intento). Limitación: sin muestreo AQL. Detalle en [`docs/modulos.md`](docs/modulos.md).

## Producto terminado (HU 6.2 y 6.3)

App `apps/finished`. Todo bajo `/api/terminado/`. Ver requiere `producto_terminado.ver` (Vendedor, Gerente, Secretaria y Admin); ingresar requiere `producto_terminado.gestionar` (Secretaria y Admin) y ajustar el inventario `producto_terminado.ajustar` (Secretaria y Admin; migración `users/0011`).

| Endpoint | Qué hace |
|----------|----------|
| `GET pendientes/` | Inspecciones con aptas por ingresar, con las variantes de su referencia y lo planificado en el lote. |
| `GET/POST ingresos/`, `GET ingresos/<id>/` | Ingreso `IPT-0001` de las aptas de una inspección, repartidas por talla y color: la suma debe ser exactamente las aptas. Una sola vez por inspección (doble ingreso: 409) y sin `PUT`/`DELETE` (RF21). |
| `GET existencias/` | Matriz referencia × color × talla de las prendas de primera calidad, con las celdas en cero. |
| `GET movimientos/` | Libro de solo inserción (`ENTRADA_PRODUCCION`, `AJUSTE`, `SALIDA_VENTA` y `DEVOLUCION_VENTA`) con saldo antes y después. |
| `GET/POST ajustes/`, `GET ajustes/<id>/`, `GET metadatos/` | Ajuste manual `AJT-0001` contra el conteo físico (HU 6.3): solo lo que cambia, con motivo, observación, comprobante y token anti doble clic; si el saldo cambió desde que se leyó responde `409`. Sin `PUT`/`DELETE`: un ajuste equivocado se corrige con otro. |

Todo es una transacción con la inspección bloqueada; el saldo nunca es negativo. Las marras no entran a este saldo. Limitaciones: sin reversa de ingresos (se corrige con un ajuste manual), sin ubicaciones controladas (solo texto libre), sin reservas ni valorización, sin recepción parcial, y sin notificación por correo. Las marras tienen su propio inventario de liquidación (HU 6.4): ver «Marras» en [`docs/modulos.md`](docs/modulos.md). Detalle en [`docs/modulos.md`](docs/modulos.md).

## Lavandería: remisión de salida y recepción (HU 5.1 y 5.2)

Dentro de `apps/production`. Todo bajo `/api/lavanderia/`. Ver requiere `lavanderia.ver` (Gerente y Jefe de Producción); despachar y recibir requiere `lavanderia.gestionar` (Jefe de Producción).

| Endpoint | Qué hace |
|----------|----------|
| `GET lotes-disponibles/`, `proveedores/`, `recetas/` | Lotes en la planta interna, lavanderías y recetas de lavado con su tarifa sugerida. |
| `GET/POST remisiones/` | Historial y remisión de salida `REM-LAV-AAAA-0001`: saca los lotes de la planta (pasan a `EN_TRANSITO`) y calcula el costo estimado. |
| `GET remisiones-pendientes/` | Remisiones por recibir, con los días en proceso. |
| `GET/POST recepciones/`, `GET recepciones/<id>/` | Recepción `REC-LAV-AAAA-0001`: coteja por lote conformes + mermas + dañadas = enviadas (motivo obligatorio si hay mermas o daños), liquida la pérdida, devuelve el lote a la planta con las conformes y marca la remisión `RETORNADA`. |

Las conformes de la recepción son las que luego se inspeccionan en Control de calidad. Una remisión o recepción registrada no se edita ni se borra.

## Ventas, cartera y envíos (HU 7.1 a 7.3)

Apps `apps/sales` (`/api/ventas/`) y `apps/shipping` (`/api/envios/`). Detalle de cada ruta y de sus permisos en [`docs/api.md`](docs/api.md) y [`docs/roles-y-permisos.md`](docs/roles-y-permisos.md).

| Endpoint | Qué hace |
|----------|----------|
| `GET/POST ventas/clientes/`, `GET/PATCH ventas/clientes/<id>/`, `GET ventas/precios/`, `PUT ventas/precios/<referencia>/`, `POST …/aplicar-costo/`, `GET …/historial/` | Clientes, precios y costo calculado desde producción (HU 4.7 / TE-174). Exigen `ventas.precios`. |
| `GET/POST ventas/facturas/`, `GET ventas/facturas/<id>/`, `GET …/<id>/pdf/`, `POST …/<id>/anular/` | Factura POS interna (**no es factura electrónica**) `FV-0001`: descuenta el producto terminado por talla y color, descuento del vendedor con tope por tipo de cliente, IVA del 19 %, token anti doble clic y anulación con reingreso. Solo contraentrega. |
| `POST ventas/facturas/<id>/conciliar/`, `GET ventas/cartera/resumen/`, `GET ventas/panel/` | Conciliación del cobro (`ventas.conciliar`, guía `ENTREGADA` o nota sin guía); la devolución se registra desde la guía (`DEVUELTA`) en Envíos (HU 7.5 / TE-173). |
| `GET envios/guias/`, `…/<id>/`, `POST envios/facturas/<id>/guia/`, `POST envios/guias/<id>/estado/`, `PATCH …/flete/`, `POST …/devolucion/` | Guías de envío con semáforo de estados, historial de solo inserción, flete y devolución física en cartera. |
| `GET/POST envios/relaciones/`, `…/<id>/`, `…/<id>/pdf/` | Relaciones de despacho `RD-0001` con PDF; todas las guías pasan a `EN_TRANSITO` en una sola transacción. |
| `POST envios/guias/<id>/rastrear/`, `GET envios/rastreo/estado/` | Estado real de las guías de Interrapidísimo con Track123 (HU 7.2). Opcional, solo por botón, con enfriamiento y reserva de cuota; si falla responde `503` y la guía no cambia. |

## Reportes gerenciales (HU 7.4 y 7.7)

App `apps/reports`. Todo bajo `/api/reportes/`: consultar exige `reportes.ver` y refrescar exige `reportes.gestionar` (Gerente). Lee dos vistas SQL (`reportes_mv_produccion_ordenes` y `reportes_mv_ventas_referencias`), materializadas en PostgreSQL y normales en SQLite.

| Endpoint | Qué hace |
|----------|----------|
| `GET metadatos/` | Opciones de los filtros: tipos de jean, estados de orden y de cobro, tipos de cliente, `vendedores`, `transportadoras` y `referencias`. |
| `GET gerencial/` | Indicadores de producción, calidad, ventas y `devoluciones_por_vendedor` (`saldo_financiero_empresa` solo con `ventas.conciliar`). Filtros combinables `desde`, `hasta`, `tipo_jean`, `referencia`, `estado_orden`, `estado_cobro`, `tipo_cliente`, `vendedor` y `transportadora`. |
| `POST refrescar/` | Fuerza el refresco de las vistas materializadas (`reportes.gestionar`). |

## Datos de demostración

Solo con `DJANGO_DEBUG=true` (salvo `seed_demo_completo --permitir-produccion`), idempotentes y por las mismas reglas de la aplicación:

```powershell
python manage.py seed_admin
python manage.py seed_demo_inventario    # incluye seed_inventario y seed_demo_referencias
python manage.py seed_demo_produccion    # órdenes con lotes, tallas y tiempos
python manage.py seed_demo_recursos      # operarios y máquinas asignados
python manage.py seed_demo_compras       # órdenes de compra en borrador, aprobada y parcial
python manage.py seed_demo_calidad       # defectos típicos y dos lotes devueltos de lavandería (uno inspeccionado)
python manage.py seed_demo_terminado     # ingresa al inventario final las aptas de la inspección de demostración
python manage.py seed_demo_ventas        # clientes, precios y hasta 3 facturas de demostración
python manage.py seed_demo_envios        # guías de demostración (no llama a Track123 ni gasta cuota)
python manage.py seed_demo_lavanderia    # lavanderías y recetas de lavado (también va dentro de seed_demo_completo)

# o todo de una vez, en su orden y sin duplicar:
python manage.py seed_demo_completo
python manage.py seed_demo_completo --permitir-produccion   # contra la base desplegada (datos simulados)

# empezar de cero: vacía los datos de negocio (conserva usuarios, roles, permisos y auditoría), siembra y comprueba en una transacción
python manage.py reiniciar_datos_demo --confirmar
python manage.py verificar_coherencia_demo                    # solo lee; falla si un libro, un huérfano o la trazabilidad no cuadra
```

En Render se puede sembrar sola en cada despliegue con `SEED_DEMO_ON_DEPLOY=true`. Los datos de los servidores desplegados son simulados.

Los comandos de producción, recursos y compras necesitan `seed_demo_inventario`; `seed_demo_calidad` necesita además `seed_demo_produccion`, `seed_demo_terminado` necesita `seed_demo_calidad`, y `seed_demo_ventas` y `seed_demo_envios` necesitan el stock de producto terminado. Las tarifas de mano de obra y el stock por talla y color los siembran `seed_demo_tarifas` y `seed_demo_stock`, que ya van dentro de `seed_demo_completo`.
