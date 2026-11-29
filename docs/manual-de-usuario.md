# Manual de usuario

Guía para usar TexCore desde el navegador: <https://texcore-web.onrender.com>.
Lo que ves en el menú depende de tu rol: solo aparecen los módulos que tienes permitidos.

| Rol | Qué suele hacer en el sistema | Sección |
|---|---|---|
| Administrador | Aprobar solicitudes de cuenta, asignar roles y ajustar permisos; tiene acceso a todo | [4](#4-administrador-usuarios-y-roles) |
| Almacenista | Inventario, proveedores, ingresos (compras y retorno de órdenes `OP`) y recepción de mercancía; en envíos, relaciones de despacho, estados de las guías y devoluciones | [5](#5-almacenista-inventario) y [11](#11-envios-guias-y-despachos-vendedor-almacenista-secretaria-y-gerente) |
| Jefe de Producción | Referencias, fichas técnicas, órdenes y lotes, tiempos, recursos, costeo, **remisión y recepción de lavandería**, órdenes de compra y defectos de calidad | [6](#6-jefe-de-produccion-referencias-fichas-tecnicas-y-produccion) y [lavandería](#lavanderia-remision-y-recepcion) |
| Personal de Terminación | Definir los defectos e inspeccionar los lotes que vuelven de lavandería (aptas y marras) | [7](#7-personal-de-terminacion-control-de-calidad) |
| Secretaria | Ingresar al inventario final las prendas aptas de cada inspección, y consultar existencias y movimientos; en envíos, anotar guías y armar relaciones de despacho | [8](#8-secretaria-y-vendedor-producto-terminado) y [11](#11-envios-guias-y-despachos-vendedor-almacenista-secretaria-y-gerente) |
| Vendedor | Consultar el producto terminado disponible (existencias, movimientos e ingresos); registrar clientes y hacer ventas con factura POS interna; anotar la guía de la transportadora; **confirmar el pago o registrar la devolución en la gestión de cartera** | [8](#8-secretaria-y-vendedor-producto-terminado), [10](#10-vendedor-ventas-y-facturacion) (con la [gestión de cartera](#gestion-de-cartera-cobro-y-devoluciones)) y [11](#11-envios-guias-y-despachos-vendedor-almacenista-secretaria-y-gerente) |
| Gerente | Consultar toda la operación (producción, lavandería, inventario, costos, calidad, producto terminado, ventas y cartera), **ver el tablero gerencial y exportarlo a Excel o CSV**, aprobar órdenes de compra, fijar precios, anular facturas y registrar la devolución de paquetes | [9](#9-gerente-consulta-y-aprobacion) (con el [tablero gerencial](#tablero-gerencial-reportes)), [10](#10-vendedor-ventas-y-facturacion) y [11](#11-envios-guias-y-despachos-vendedor-almacenista-secretaria-y-gerente) |

Las tablas completas de permisos están en el [apartado técnico de roles y permisos](roles-y-permisos.md).

!!! info "Sesión"
    La sesión se cierra sola tras 30 minutos sin usar el sistema. Solo vuelve a iniciar sesión.

## 1. Entrar al sistema

1. Escribe tu **Usuario / Correo electrónico** y tu **Contraseña**.
2. Pulsa **Iniciar sesión**.

Si algún dato no coincide verás *«Credenciales inválidas. Por favor intenta de nuevo.»* No indica cuál dato falló.

**Cuenta bloqueada:** tras tres intentos fallidos seguidos la cuenta se bloquea 15 minutos y te llega un aviso por correo.
Mientras dure, ni la contraseña correcta te deja entrar (*«La cuenta está bloqueada temporalmente…»*). Puedes esperar,
restablecer tu contraseña con **¿Olvidaste tu contraseña?** (eso también levanta el bloqueo) o pedirle a un administrador que la desbloquee.

## 2. Pedir una cuenta

En el inicio de sesión pulsa **Regístrate** y completa:

- **Nombre(s)** y **Apellidos**
- **Correo electrónico corporativo**
- **Cédula** (opcional)
- **Cargo o área solicitada**: Almacenista, Producción, Gerencia, Secretaria, Terminación o Vendedor
- **Contraseña** y **Repite la contraseña**

La contraseña debe tener al menos 8 caracteres, una mayúscula, una minúscula, un número y un símbolo;
una lista de requisitos te muestra cuáles cumples. Al enviar verás *«Solicitud enviada. Un administrador
te asignará un rol.»* Hasta entonces tu cuenta está **Pendiente** y no entra a ningún módulo.

## 3. Olvidé mi contraseña

1. En el inicio de sesión pulsa **¿Olvidaste tu contraseña?**
2. Escribe tu **Correo electrónico** y pulsa **Enviar enlace**.
3. Abre el correo y entra al enlace para escribir la nueva contraseña.

El enlace sirve **una sola vez** y vence a los **15 minutos**. Si no llega, revisa la carpeta de spam o pide otro
(si pides uno nuevo, el anterior deja de servir). Por seguridad el sistema responde lo mismo exista o no el correo.

## 4. Administrador: usuarios y roles

Menú **Seguridad y Usuarios**.

### Usuarios

- En el **Inicio** aparece una tarjeta con el número de solicitudes pendientes y un enlace para revisarlas.
- Filtra por rol o estado (**Activo**, **Inactivo**, **Pendiente**, **Bloqueada**) o busca por nombre, correo o cédula.
- Una cuenta bloqueada por intentos fallidos aparece como **Bloqueada**; pulsa **Desbloquear** para que la persona pueda entrar de nuevo sin esperar.
- **Solicitudes pendientes**: arriba aparece la lista de quienes pidieron cuenta, con el área que solicitaron. Elige el
  rol en el selector y pulsa **Aprobar**. Si no corresponde, **Rechazar** (esa persona no podrá iniciar sesión; puedes reactivarla después).
- **+ Nuevo usuario** → **Crear y enviar invitación**: a la persona le llega un correo con un enlace para definir su contraseña.
- **Desactivar usuario** impide que entre; **Eliminar usuario** la oculta sin borrar su historial.
- Reglas: nadie cambia su propio rol ni se desactiva o elimina a sí mismo, y siempre debe quedar al menos un
  administrador activo. Solo un administrador crea administradores o asigna roles con permisos de Seguridad.

### Accesos y auditoría

- **Accesos** (solo el Administrador): quién inició sesión, quién falló, qué cuentas se bloquearon y desde qué IP. Filtra por correo, evento, resultado, IP y fechas; por ejemplo, **Fallidos** desde hace una semana.
- **Auditoría** (Administrador y Gerente): quién hizo cada operación crítica (órdenes de producción, tarifas y precios, lotes, ajustes de inventario y de producto terminado, facturas, cartera, roles y cuentas), sobre qué y con qué resultado.
  También aparecen los intentos que el sistema rechazó por falta de permiso. **Detalle** muestra los datos enviados (nunca contraseñas). Nada se edita ni se borra; ambos registros se conservan 12 meses.

### Roles y permisos

Define qué módulos puede ver y operar cada rol. Por cada módulo marca **Ver** y/o **Registrar y modificar**
(al marcar *Registrar y modificar* se marca también *Ver*). El Administrador tiene todos los permisos y no se puede restringir.
Con **Crear rol** puedes crear un rol propio; su código no se puede cambiar después.
La lista incluye todos los módulos del sistema, también **Fichas Técnicas**, que no aparece en el menú porque la ficha se abre desde el Catálogo de jeans. Los permisos extra aparecen en la columna **Otros**: *Administrar roles y permisos* (Seguridad) y *Aprobar órdenes de compra* (Compras),
que es el del Gerente. Los permisos que trae cada rol al empezar están en [roles y permisos](roles-y-permisos.md).

## 5. Almacenista: inventario

Menú **Inventario de Materias Primas**, con tres secciones: **Movimientos**, **Catálogo** y **Proveedores**.

### Inicio: alertas de stock

En el **Inicio** aparecen los productos con existencias en el mínimo o por debajo (*Bajo el mínimo*) o sin existencias
(*Agotado*). Si todo está bien verás *«Inventario en orden»*.

### Movimientos

Tres pestañas:

**Existencias**
: Consulta cuánto hay de cada producto y su **Costo promedio** (lo que cuesta cada unidad, calculado con el promedio ponderado de las compras). Un guion
  significa que todavía no se conoce el costo. En los **productos terminados** enlazados a una referencia (**HU 6.5 / TE-170**), la cantidad que ves es en tiempo real la suma de todas sus tallas y colores en **Producto Terminado** y muestra un enlace **Ver tallas y colores →** para abrir esa matriz; cualquier venta, anulación, ingreso desde calidad o ajuste actualiza ambas pantallas al instante. Filtra por tipo o busca por nombre o código. Es solo lectura: los productos se crean en el Catálogo (o automáticamente desde Referencias en el caso de producto terminado).

**Ingreso**
: Registra lo que entra al almacén.

    - *Telas, hilos e insumos (compra)*: elige el **Producto**, el **Proveedor** de la lista (los de la misma categoría aparecen primero), la **Cantidad**, la **Fecha**, el **Lote** y, si quieres, la referencia de la compra.
    - *Pantalones genéricos*: solo entran cerrando la **Orden de producción (OP)** que los fabricó; al recibirlos la orden pasa a completada. El ingreso de **producto terminado** ya no se hace desde Inventario (TE-171): ingresa desde **Producto Terminado → Ingreso** tras la inspección de calidad.
    - **Costo unitario (COP, opcional)**: lo que costó cada unidad en esa compra, mayor que cero y con hasta 4 decimales (punto para los decimales). El formulario
      muestra el costo promedio actual y el valor de la compra (cantidad × costo). Con él el sistema recalcula el **costo promedio ponderado** del producto:
      `(existencias × promedio + compra × costo) / (existencias + compra)`. Si lo que había no tenía costo, el de la compra manda. Una compra sin costo no cambia
      el promedio. Sirve para costear las órdenes de producción.
    - Puedes adjuntar **Evidencias (foto o PDF)**. Pulsa **Guardar ingreso**.
    - Una cantidad de cero o negativa se rechaza con *«La cantidad debe ser mayor que cero.»*

!!! note "¿Dónde se envían prendas a lavandería?"
    La antigua pestaña provisional *Salida a lavandería* fue retirada en la **HU 5.3 (TE-171)**. Todo envío a lavandería externa se registra desde
    **Procesos Externos (Lavandería) → Remisión a Lavado** y **Recepción de Lavandería**.

**Historial**
: El **Kardex de movimientos** (ingresos y salidas con el costo unitario de cada compra, saldo, quién registró y evidencias) y la lista de **Órdenes**
  (En proceso, Completadas, Anuladas). Las órdenes provisionales `LV` creadas antes del retiro permanecen visibles en solo lectura para trazabilidad histórica;
  las órdenes `OP` en proceso pueden anularse desde su detalle devolviendo el stock.

### Catálogo

Fichas de telas e insumos organizadas por **categoría**. Cada producto tiene su código (TEL-, HIL-, CIE-...), unidad,
**Stock mínimo** y, según la categoría, **Ancho útil** (telas) y **Composición** (telas e hilos, debe sumar 100 %).
Puedes buscar, filtrar por categoría, **Editar** y agregar una imagen de referencia. El catálogo no muestra existencias.
La categoría y la unidad no se pueden cambiar cuando el producto ya tiene movimientos. Los productos terminados (`PT-`) nacen vinculados de forma automática cuando creas o activas una referencia con variantes en **Referencias** (con mínimo inicial de 30 unidades); desde el Catálogo puedes ajustar su stock mínimo de alerta y su descripción, pero no crearlos ni eliminarlos manualmente.

### Proveedores

El **Directorio de proveedores** guarda NIT, razón social, contacto, ciudad y el tipo de insumo que suministran.
El NIT no puede repetirse entre proveedores activos. Un proveedor se puede **archivar** (deja de salir en los ingresos
pero conserva su historial) y **Restaurar**.

### Compras: órdenes de compra y recepción de mercancía

Menú **Compras**. Cubre el camino completo de un pedido de materia prima o insumos (**HU 2.5**): **la orden la crea Producción, la aprueba una persona distinta (el Gerente) y la recibe el Almacenista**. Así quien pide no es quien aprueba ni quien recibe.

1. **Crear la orden** (Jefe de Producción, en **Compras → Órdenes de compra → Nueva orden**, o directamente desde **Órdenes de producción** con el botón **Solicitar compra de los faltantes** cuando falta material): elige el proveedor, la fecha esperada y las condiciones de
   pago, y agrega los materiales con su cantidad y, si ya lo acordaron, el **precio pactado** por unidad (es opcional). Un producto no se repite en la
   misma orden. La orden nace en **borrador** con un código `OC-0001`; mientras es borrador se puede **editar**.
2. **Aprobar** (Gerente): revisa la orden y pulsa **Aprobar**. **Quien creó la orden no puede aprobarla** (aunque su rol tenga permiso de aprobar): el sistema exige que la apruebe otra persona. Desde ese momento ya no se edita y el almacén puede recibir contra ella. Si no procede,
   Producción puede **cancelarla** indicando el motivo (solo mientras no tenga recepciones).
3. **Detalle, historial e ingresos vinculados:** al pulsar **Ver** en una orden aparece su **Historial de la orden** (quién la creó, aprobó, recibió, cerró o canceló y en qué fecha) y la tabla de **Recepciones e ingresos de inventario**, con enlace directo al Kardex filtrado por esa orden.
4. **Recibir la mercancía** (Almacenista, en **Compras → Recepción de mercancía**): elige la orden aprobada y la pantalla lista sus productos con lo
   **pedido, lo ya recibido y lo pendiente**. Escribe cuánto llegó de cada uno, el **lote** y el **costo real** (se sugiere el precio pactado) y el número
   de la remisión o la factura del proveedor. Todo se guarda **de una sola vez**: si una fila tiene un error, no se registra ninguna.
   - Se puede recibir **hasta un 5 % más** de lo pendiente de cada línea, porque a veces el proveedor envía de más.
   - Si llega solo una parte, la orden queda **Recibida parcial** y se puede hacer otra recepción después. Al completarse todo, pasa a **Recibida**.
   - Si lo pendiente ya no va a llegar, Producción **cierra la orden** indicando el motivo.
   - **Quien creó la orden no puede recibirla**, aunque tenga permiso de inventario.
5. **Entrega sin orden de compra:** en la misma pantalla de recepción, la opción **Sin orden de compra** permite registrar de una vez varios productos
   de un proveedor (con su remisión o factura, lote y costo).
6. **Qué pasa en el inventario:** cada producto recibido entra como una compra normal: suma al stock, actualiza el **costo promedio ponderado** si se
   anotó el costo y deja su fila en el **Kardex**, enlazada directamente con la orden de compra y el número de recepción para abrirla con un clic. El ingreso suelto de **Movimientos → Ingreso** sigue funcionando igual para un producto a la vez.

**Quién puede qué:** el Jefe de Producción crea, edita, cancela y cierra órdenes; el Gerente las aprueba (sin poder aprobar sus propias órdenes); el Almacenista las consulta y las recibe (no las crea ni las aprueba); el Administrador puede todo salvo aprobar o recibir sus propias órdenes. Estos permisos se pueden ajustar en **Roles y permisos**.

## 6. Jefe de producción: referencias, fichas técnicas y producción

Menú **Referencias de Jean → Catálogo de jeans**.

### Referencias

Cada referencia es un modelo de jean: nombre, tipo de ajuste, descripción, **tallas y colores** (se crea una combinación por cada
talla y color que escribas) y hasta cinco **fotos del prototipo**, una principal. Nace como *Borrador* y se **Activa** cuando tiene
al menos una combinación y una foto. Una referencia activa se **Descontinúa** en lugar de borrarse (y una descontinuada se puede **Reactivar**); solo las que no están activas
se pueden **Archivar**. Para encontrarlas, busca por nombre, código o color y filtra por estado, ajuste, talla o color.

### Ficha técnica de consumo por unidad

Desde la tarjeta de la referencia, **Ficha técnica**. Define cuánto lleva **una prenda**:

1. Elige el **Tipo de lavado** (opcional) y las notas de la ficha.
2. Con **+ Agregar material** añade cada materia prima o insumo del catálogo de inventario, con la **Cantidad por prenda** y la
   **Merma %** (por ejemplo el desperdicio de corte de la tela). La columna *Con merma* muestra el consumo real por prenda.
   Un material no se puede repetir; las piezas enteras (botones, cierres, remaches) llevan cantidades enteras y no llevan merma.
3. **Guardar ficha**. La lista completa reemplaza a la anterior.

El botón **Ficha técnica** aparece según tu permiso: con solo consulta ves la ficha y el PDF; para guardarla hace falta el permiso de gestión de
fichas técnicas. La ficha **no tiene una entrada propia en el menú**: se abre siempre desde la tarjeta de la referencia.

Debajo hay un espacio para adjuntar el **PDF de la ficha técnica extensa** (geometral, secuencia de confección, tabla de medidas),
de hasta 5 MB. Se puede **Ver PDF**, **Reemplazar PDF** o **Quitar PDF**. Solo se adjunta cuando la ficha ya está guardada. **Quitar ficha** elimina la ficha completa
con su PDF y pide confirmación.

Con la ficha lista, el Jefe de Producción solo elige la referencia y las prendas al crear una orden de producción. Una ficha no se puede quitar
ni una referencia archivar mientras tenga órdenes en proceso.

### Órdenes de producción: planificar y crear

Menú **Producción y Trazabilidad → Órdenes de producción**. En una sola pantalla compruebas si hay material, divides las prendas en lotes con
identificador único (RF12) y creas la orden de producción (RF11). *(Antes eran dos pantallas, «Planificar producción» y «Órdenes y lotes»: la
dirección antigua `/produccion/planificar` te lleva a esta.)*

1. Elige la **Referencia de jean** (solo salen las activas con ficha técnica), escribe las **Prendas a producir** y elige el **pantalón genérico** que
   se producirá («Se producirá»). Responsable y observaciones son opcionales (por defecto, el responsable eres tú).
2. En **Lotes** divide el total **por cantidad de lotes** (*Repartir en partes iguales*) o **por prendas por lote** (*Crear lotes de ese tamaño*; el
   último lleva lo que sobre), o agrega lotes a mano con **+ Agregar lote**. **Sin dividir** deja un único lote. Los lotes deben sumar exactamente
   el total (máximo 50); la pantalla indica cuántas prendas faltan o sobran.
3. En **Tallas por lote** (opcional) agrega las tallas y colores de la referencia y cuántas prendas lleva cada uno; deben sumar las prendas del lote.
   El **Resumen por talla** suma todos los lotes. Si cambias el reparto de lotes, las tallas se reinician para evitar datos que ya no cuadran.
4. **Disponibilidad de material** aparece sola mientras escribes (con una breve espera): muestra, por material, lo que pide la ficha (con la merma),
   lo que hay y lo que falta, y dice cuántas prendas se pueden fabricar con el stock actual y qué material lo limita. **Usar N** lleva el total a
   ese máximo. Cuando falta material y tienes permiso de compras, el botón **Solicitar compra de los faltantes** abre **Órdenes de compra** con un borrador ya diligenciado con esos materiales y cantidades. Con lotes, **Cobertura por lote** indica hasta qué lote alcanza el material: los lotes comparten el mismo stock, así que un lote se
   cubre si alcanza para él y los anteriores juntos. La simulación no reserva ni descuenta stock.
5. **Crear orden** solo se habilita cuando hay material y los lotes están bien repartidos; al lado se lee el motivo cuando está bloqueado. Al crearla,
   el sistema vuelve a verificar el material, genera el código (`OP-0001`) y el de cada lote (`OP-0001-L01`, `-L02`…) y **descuenta del almacén** el
   material de la ficha técnica, con su merma. Si falta material no se crea nada y la pantalla dice cuál.
6. **Órdenes recientes** lista las últimas órdenes con sus lotes, su estado y su tiempo neto. **Anular** (solo mientras la orden está en proceso;
   exige el motivo) devuelve el material al almacén; los lotes quedan como historial. La orden también aparece en el historial de salidas de
   Inventario con el mismo código.

Quien solo tiene permiso de consulta ve la lista de órdenes y la disponibilidad de material, pero no puede crear ni anular.

### Control de tiempos por etapa

En **Órdenes de producción → Órdenes recientes**, el botón **Seguimiento** de una orden abre sus lotes (**Ocultar seguimiento** los cierra). Cada lote recorre tres etapas, siempre en
este orden: **Corte, Confección y Terminación**. Una etapa solo empieza cuando la anterior terminó, y cuando termina la última el lote queda
*Terminado*. La lavandería no es una etapa de este seguimiento: es un proceso externo (subcontratado) y se controla aparte, con
sus propias remisiones de salida y recepciones (ver [Lavandería: remisión y recepción](#lavanderia-remision-y-recepcion)). El control de calidad y el empaque también tienen sus propios módulos.

- **▶ Iniciar** arranca la siguiente etapa y empieza a contar el tiempo. Queda registrado quién lo hizo y a qué hora.
- **⏸ Pausar** detiene el reloj; **▶ Reanudar** lo vuelve a poner en marcha. El tiempo en pausa **no cuenta**: el tiempo neto es solo el que la etapa estuvo corriendo.
- **⏹ Terminar** cierra la etapa en curso (también si estaba en pausa) y deja listo el botón para iniciar la siguiente.
- Solo se habilitan los botones que tienen sentido en ese momento, y el estado del lote se actualiza al instante.
- El **estado del lote y de la orden** se calcula solo: *Planeada* (nada ha empezado), *En proceso*, *En pausa*, *Terminada* o *Cancelada* (si la orden se anuló).
- **Historial** muestra cada inicio, pausa, reanudación y fin, con quién lo hizo y cuándo. Solo se agregan registros; nunca se editan.

Quien tiene el rol de Gerente puede ver los tiempos pero no controlarlos. Una orden anulada no admite acciones.

### Monitor de estado

Menú **Producción y Trazabilidad → Monitor de estado**. Muestra **todos los lotes en producción** en cuatro columnas, sin tener que abrir orden por orden:

- **Planeada**: lotes que todavía no empiezan. **En proceso**: con una etapa corriendo o entre una etapa y la siguiente. **En pausa**: con la etapa
  en curso detenida. **Terminada**: con las tres etapas terminadas.
- Cada tarjeta muestra el código del lote, la referencia, las prendas, la **etapa en curso** (Corte, Confección o Terminación), el **tiempo neto** (sin
  pausas), cuánto hace que se movió y quién lo hizo. Dentro de cada columna, primero va lo que más tiempo lleva esperando; en Terminada, lo más reciente.
- Cada columna cuenta todos sus lotes aunque solo se vean los primeros 50; para ver el resto, filtra por **Orden** o por **Referencia**.
  La columna **Terminada** solo muestra lo de los **últimos 7 días**, para que no crezca sin fin.
- **Alertas por tiempo:** un lote *detenido* (en pausa, o entre una etapa y la siguiente sin iniciar la siguiente) se marca con **Atención** (amarillo) a
  partir de **2 horas** sin movimiento y con **Crítica** (rojo) a partir de **8 horas**, más o menos una jornada de trabajo. Arriba del tablero se resume
  cuántos lotes hay en cada nivel. Estos tiempos son orientativos y se pueden ajustar. Un lote con una etapa corriendo o que aún no empieza no genera alerta.
- **Ver canceladas:** por defecto los lotes de órdenes anuladas no aparecen; marca esta casilla para ver una columna **Cancelada** al final, solo de
  consulta (sin botones ni arrastre).
- **Mover un lote**: arrastra su tarjeta o pulsa sus botones (**Iniciar**, **Pausar**, **Reanudar**, **Terminar etapa**). El sistema aplica la acción
  de la etapa en curso y comprueba que sea posible: a *En proceso* se inicia o reanuda, a *En pausa* se pausa, y a *Terminada* solo se puede llevar un
  lote que esté en su última etapa (Terminación). Si el movimiento no es válido, la tarjeta no cambia y aparece el motivo.
- El tablero se **actualiza solo cada 20 segundos** mientras la pestaña esté a la vista, y también con el botón **Actualizar**.
- El **Gerente** ve el tablero pero no puede mover lotes. Los lotes de órdenes anuladas no aparecen.

### Operarios y máquinas (asignación de recursos)

Menú **Producción y Trazabilidad → Recursos**. Es el catálogo de las personas y las máquinas del taller, con dos pestañas: **Operarios** y **Máquinas**.
Los operarios **no necesitan una cuenta del sistema**: basta con registrarlos aquí.

- **Operarios:** se registran con nombre, documento (opcional), las **etapas en las que pueden trabajar** (Corte, Confección, Terminación) y cómo se les
  paga (por pieza, por tiempo o salario; solo informativo, la nómina no se maneja aquí). El código `OPE-0001` se genera solo. Por privacidad no se
  guardan teléfono, dirección, salud ni salario.
- **Máquinas:** se registran con su tipo (plana, fileteadora, collarín, presilladora, ojaladora, botonadora, remachadora, cortadora de tela u otra),
  marca y modelo, serial, ubicación o línea y las etapas en las que se usan. El código `MAQ-0001` se genera solo. Su **estado** es físico:
  *Disponible*, *En mantenimiento* o *Fuera de servicio*. Que una máquina esté **ocupada** no se anota a mano: se calcula con las etapas en curso.
- **Nada se borra:** un operario o una máquina se **desactiva** para que no se pueda asignar, y se conserva su historial.
- **Asignar:** en el **Seguimiento** de una orden, cada etapa de cada lote tiene un menú de **Operario** y otro de **Máquina**, que solo ofrecen los
  habilitados para esa etapa. La asignación se guarda sin recargar la pantalla. Se puede cambiar mientras la etapa no haya terminado; **quitar** deja la
  etapa sin responsable. Cada cambio cierra la asignación anterior y abre otra, así queda **quién trabajó cada etapa y cuándo**.
- **Qué se rechaza:** un operario o una máquina inactivos o que no sirven para esa etapa, una máquina en mantenimiento o fuera de servicio, una etapa que
  ya terminó y una orden anulada.
- **Qué solo se avisa:** si el operario o la máquina ya están en otra etapa que está en curso, el sistema lo indica en amarillo pero **deja asignar**, porque
  en un taller las máquinas se comparten por turnos. Lo mismo al pasar una máquina a mantenimiento mientras está en una etapa en curso: avisa y no cierra nada.
- **Se libera solo:** al terminar la etapa o anular la orden, el operario y la máquina quedan libres y la asignación pasa al historial.
- El **Monitor de estado** muestra, en cada tarjeta, el operario y la máquina de la etapa en curso.
- El **Gerente** puede ver el catálogo y las asignaciones, pero no cambiarlos.

### Liquidación de órdenes y costeo

Menú **Producción y Trazabilidad → Liquidación de Órdenes**. Permite consultar la conciliación financiera real de cada orden de producción (RF16),
calculando el costo de materiales y el costo de mano de obra invertido. Tiene cuatro pestañas: **Comparativa & Resumen**, **Costo de Materiales**,
**Costo de Mano de Obra** y **Tarifas por Minuto**.

1. **Selección de orden:** arriba a la derecha elige una orden de producción (se muestra su código, la referencia y su estado). La pantalla indica la
   referencia, las prendas a fabricar, el estado de producción y si la orden está anulada. **Imprimir Reporte** abre la impresión del navegador.
2. **Costo de materiales:** suma de las cantidades consumidas por la **foto del costo unitario** tomada al descontar el material (basada en el costo
   promedio ponderado de las compras).
    - *Prorrateo por lote:* como los materiales se descuentan para la orden completa, a cada lote se le asigna material en estricta proporción a sus
     prendas: `total_materiales × prendas_del_lote / prendas_de_la_orden`.
    - Si algún material no tiene costo registrado, se marca como *Sin costo* y se genera una advertencia.
3. **Costo de mano de obra:** para cada lote y etapa (Corte, Confección y Terminación), toma el tiempo neto (sin pausas), lo convierte a minutos y lo
   multiplica por la **tarifa por minuto** vigente a la fecha en que terminó la etapa (o a la fecha actual si la etapa sigue en curso).
    - Si una etapa está en curso, su costo se marca como *provisional* porque el tiempo neto sigue sumando minutos.
    - Si una etapa acumula tiempo pero no existe una tarifa vigente para ella, se marca como *Sin tarifa* y se genera una advertencia.
4. **Tarifas por Minuto:** quienes tienen permiso de gestión de producción pueden consultar el historial y registrar una nueva vigencia de costo por
   minuto por etapa (Corte, Confección o Terminación), indicando su fecha de inicio (por defecto hoy). El sistema no sobrescribe ni elimina tarifas
   pasadas: cada cambio agrega una vigencia y conserva el historial. **Al empezar no hay tarifas**: hasta que se registren, la mano de obra sale *Sin tarifa*.
5. **Comparativa & Resumen:** costo total liquidado, **costo por prenda**, costo de materiales y de mano de obra, la distribución porcentual
   (% Materiales vs % Mano de Obra) en una gráfica, la mano de obra por etapa y el costo de cada lote.
    - Si faltan tarifas o costos de materiales, el sistema advierte que el cálculo es *parcial*.
    - Si la orden fue anulada, los costos se muestran en cero, porque el material volvió al almacén.

### Lavandería: remisión y recepción

Menú **Procesos Externos (Lavandería)**, con dos pantallas: **Remisión a Lavado** y **Recepción de Lavandería**. Aquí se controla el lavado que hace un tercero:
primero se **envía** el lote con una remisión (la hoja que acompaña el paquete) y cuando vuelve se **recibe** contando prenda por prenda. El Jefe de Producción
opera las dos pantallas; el Gerente solo las consulta. El camino de cada lote es:

**lote en planta → Remisión a Lavado (queda «En Tránsito / Externo») → Recepción de Lavandería con cotejo (vuelve a planta) → Control de Calidad → Inspecciones**

#### Enviar lotes a lavar (Remisión a Lavado)

Menú **Procesos Externos (Lavandería) → Remisión a Lavado**. La pantalla se llama *Remisión de Lotes Ensamblados a Lavado* y tiene dos pestañas: **Nueva Remisión** (con
el número de lotes listos) e **Historial de Remisiones**.

1. En **1. Seleccionar Lotes Ensamblados a Lavar** aparecen los lotes que están en la planta interna y aún no se han recibido de lavandería. Marca los que vas a enviar;
   **cada lote se envía completo** (no se permite fraccionar prendas de un mismo lote). Puedes elegir un **Proceso de Lavado** opcional (cada opción muestra su tarifa por prenda)
   y escribir **instrucciones especiales** para la lavandería. Cada tarjeta muestra la curva de tallas del lote.
2. En **2. Destino de Lavandería y Datos Logísticos** elige el **Proveedor de Lavandería** (solo aparecen proveedores activos de la categoría *Lavandería*, con su dirección,
   teléfono y contacto reales), la **Fecha de Salida / Despacho** y opcionalmente la **Fecha Estimada de Retorno**. También puedes anotar el **Conductor / Transportador
   Responsable**, la **Placa del Vehículo**, los **Bultos / Tulas de Envío**, el **Peso Total Aprox. (Kg)** y las **Observaciones Generales de la Remisión** (todos los campos
   logísticos arrancan en blanco para evitar datos inventados).
3. A la derecha, el **Resumen de Despacho** muestra los lotes escogidos, la lavandería, el **Total Prendas a Remitir** y el costo estimado del servicio calculado desde la tarifa real de las recetas seleccionadas (`$ 0` si no se eligió receta). **Limpiar Selección** desmarca todo.
4. Pulsa **Generar Remisión de Lavado**. El sistema crea la remisión (código `REM-LAV-AAAA-0001`), saca los lotes de la planta (pasan a *En Tránsito / Externo* y dejan de
   salir en la lista) y abre la **guía de la remisión**, lista para **imprimir**. Verás *«Remisión … generada con éxito (N prendas despachadas a …).»*
5. La guía impresa trae la lavandería, el transporte, el detalle de lotes con su proceso de lavado y el total de prendas, con tres firmas: **Entrega Planta (TexCore)**,
   **Transportador** y **Recibe Lavandería**. Hazla firmar al entregar los paquetes.

El **Historial de Remisiones** lista cada remisión con su fecha de salida, retorno estimado, lavandería, lotes, prendas, proceso, transporte y estado
(*En Tránsito / Externo*, *En Lavandería* o *Retornada a Planta*). **Ver Guía** vuelve a abrir la hoja para reimprimirla. Si el servidor falla al cargar, verás una alerta con botón **Reintentar** y ningún dato simulado.

**Mensajes que puedes ver:**

- *Debes seleccionar al menos un lote ensamblado para remitir.* No marcaste ningún lote.
- *El lote … ya no está en la planta interna (estado actual: …).* Otra persona lo remitió primero; recarga la pantalla.
- *El lote … se envía completo (N prendas); no se permiten remisiones parciales.* Debes despachar la cantidad completa del lote.
- *El proveedor seleccionado no existe, está inactivo o no corresponde a una lavandería.*

#### Recibir lo que vuelve de lavandería (Recepción de Lavandería)

Menú **Procesos Externos (Lavandería) → Recepción de Lavandería**. La pantalla se llama *Recepción y Cotejo de Lavandería*. Tiene los botones **Ir a Remisiones de Salida** y
**Actualizar**, y dos pestañas: **Nueva Recepción & Cotejo** (con el número de remisiones pendientes) e **Historial de Reingresos**.

1. En **1. Selecciona la Remisión de Salida a Cotejar** pulsa la remisión que acaba de llegar (cada tarjeta indica los días que lleva en lavado, la lavandería, la fecha de
   despacho y las prendas). Debajo se ven la lavandería, el vehículo y la fecha estimada de retorno. Si no hay ninguna, la pantalla dice *«No hay remisiones pendientes por
   recibir»* y ofrece **+ Crear Nueva Remisión de Salida**.
2. En **2. Cotejo de Cantidades: Enviadas vs Devueltas**, por cada lote, cuenta las prendas físicas y escribe:
    - **Conformes (1ª)**: las que volvieron en buen estado (puede ser `0` si el lote se perdió o dañó completo).
    - **Merma (Extravío)**: las que no volvieron.
    - **Dañadas (Segundas)**: las que volvieron con un defecto de lavado.

    El campo **Balance Cotejo** te dice si cuadra (*Cuadrado*), cuántas *Faltan* o cuántas *Sobran*. **Conformes + merma + dañadas deben sumar exactamente lo enviado.** Al abrir
    la remisión todo viene como conforme; solo cambia lo que de verdad no coincida.
3. Si hay **merma**, aparece el campo obligatorio **Motivo de la Merma**: elige uno de la lista (por ejemplo *Extravío en tinas o centrifugado industrial* o *Faltante en transporte
   / bultos entregados*) o escribe el detalle. Si hay **dañadas**, es obligatorio el **Tipo de Daño / Defecto** (por ejemplo *Decoloración irregular o veteado químico* o
   *Quemado térmico en tambor de secado*), también de la lista o escrito a mano.
4. **Costo real de la prenda para pérdidas:** el sistema carga automáticamente el **costo por prenda calculado en la orden de producción**. Si la orden aún no tiene costos y reportas merma o daño, aparecerá el campo obligatorio **Costo unitario real de la prenda (COP)** para ingresarlo manualmente.
5. En **Datos del Documento de Reingreso** escribe obligatoriamente la **Factura / Remisión Externa del Proveedor** (arranca vacía; digita el número del comprobante real entregado por la lavandería), la **Fecha de Recepción en Planta** y las **Observaciones de Recepción**.
6. En **Liquidación Financiera por Terceros** ves cuántas prendas son *Conformes* y cuántas *Afectadas*, la **Pérdida Financiera Liquidada** (prendas perdidas o dañadas por el
   costo real de cada prenda) y el **Servicio de lavado a liquidar** (prendas conformes por la tarifa real de la receta elegida, o `$ 0` si no lleva receta).
7. Pulsa **Asentar Reingreso a Planta & Liquidar**. Hasta que todos los lotes cuadren, los motivos/costos estén completos y la factura externa escrita, el botón queda desactivado y un recuadro explica qué falta
   (*No se puede asentar aún*). Al asentar verás *«Recepción … asentada. Se devolvieron N prendas conformes y se asentaron $ … en pérdidas.»* y se abre el **acta de recepción**,
   lista para imprimir, con tres firmas: **Recibe en Planta (TexCore)**, **Entrega Lavandería / Conductor** y **V°B° Gerencia de Producción**.

**Qué pasa al asentar.** La recepción (código `REC-LAV-AAAA-0001`) es definitiva: no se edita ni se borra. La remisión pasa a *Retornada a Planta*; cada lote **vuelve a la planta conservando su cantidad original**, mientras que las prendas conformes devueltas quedan registradas en el acta para **Control de Calidad → Inspecciones → Lotes por inspeccionar** (sección 7). Si se recibieron `0` conformes, el lote conserva su cantidad histórica pero **no entra a inspecciones pendientes**.

El **Historial de Reingresos** muestra cuatro indicadores (**Actas Asentadas**, **Prendas Retornadas (Conformes)**, **Mermas & Daños Acumulados** y **Pérdidas Totales Liquidadas**) y la tabla de
actas con su remisión, lavandería, fecha, conformes, mermas, daños y pérdida. Busca por código, remisión o lavandería, y **Ver Acta Oficial** abre el acta para reimprimirla.

**Mensajes que puedes ver:**

- *Lote …: faltan N prendas por conciliar (deben sumar M).* o *…: sobran N prendas…* El cotejo no cuadra con lo enviado.
- *Lote …: el motivo de merma es obligatorio…* y *Lote …: el tipo de daño es obligatorio…* Falta explicar la merma o el daño.
- *El número de factura o remisión externa de la lavandería es obligatorio.* No has escrito el número del comprobante externo.
- *Lote …: el costo unitario real de la prenda es obligatorio cuando hay mermas o daños.* La orden no tiene costo calculado y reportaste pérdida.
- *La remisión … ya fue retornada y recibida previamente.* Otra persona la recibió primero.
- *La remisión … está anulada y no puede recibir prendas.*
- *Faltan lotes de la remisión por cotejar: …* Hay que cotejar todos los lotes de la remisión en una sola recepción.

!!! note "Reglas operativas"
    - Una remisión generada o una recepción asentada no se editan ni se anulan desde la pantalla.
    - Si el servicio de lavandería no responde al cargar cualquiera de las dos pantallas, se muestra la alerta de error con el botón **Reintentar** y ningún dato simulado.

## 7. Personal de Terminación: control de calidad

Menú **Control de Calidad**, con dos pantallas: **Inspecciones** y **Defectos**. El Personal de Terminación y el Jefe de Producción pueden
definir defectos e inspeccionar; el Gerente solo consulta (no ve los botones de crear, editar ni inspeccionar).

### Defectos: el catálogo de criterios de calidad

Menú **Control de Calidad → Defectos**. Es la lista de problemas que se pueden encontrar en una prenda (costura floja, mancha, variación de tono, medida
fuera de tolerancia...).

1. Pulsa **+ Nuevo defecto** y escribe el **nombre** (de 3 a 80 caracteres; no se repite aunque cambien las mayúsculas, ni siquiera frente a un defecto
   desactivado), una **descripción** opcional y el **tipo**:
    - *Corregible*: la prenda se podría reprocesar (por ejemplo, un botón mal puesto).
    - *Incorregible*: la prenda es marra definitiva (por ejemplo, una mancha permanente).
2. El código `DEF-0001` se genera solo. **Editar** cambia el nombre, la descripción o el tipo.
3. Un defecto **no se borra**: se **desactiva**. Desactivado deja de ofrecerse en las inspecciones nuevas, pero las inspecciones ya registradas
   conservan el nombre y el tipo que tenía cuando se inspeccionó. Se puede volver a **activar**.

### Inspeccionar un lote

Menú **Control de Calidad → Inspecciones**. Arriba aparecen los **Lotes por inspeccionar**: los que ya volvieron de lavandería con prendas recibidas
conformes, siguen en planta, su orden no está anulada y todavía no tienen inspección. La columna **Recibidas** es la cantidad que se debe clasificar.

1. En la fila del lote pulsa **Inspeccionar**.
2. Escribe las **prendas aptas** (primera calidad; puede ser cero).
3. Para cada defecto encontrado elige el **defecto**, escribe la **cantidad** de prendas y, si quieres, una **nota** (dónde se vio) y pulsa **+ Agregar**. Un
   defecto va en una sola fila: si se repite en varias prendas, suma las cantidades. Las filas se pueden corregir o **Quitar** antes de registrar.
4. Mira la suma en vivo: **aptas + marras debe ser igual a lo recibido**. Escribe, si hace falta, las observaciones.
5. Registra la inspección y confirma. El sistema pide confirmación porque **la inspección no se puede editar ni borrar**.

**Qué significa que no cuadre la suma.** Si las aptas más las marras son menos que lo recibido, la pantalla dice cuántas prendas *faltan por clasificar*; si son
más, cuántas *sobran*. El botón de registrar queda desactivado hasta que la suma sea exacta, y el servidor vuelve a comprobarlo. Las prendas que faltaron o
llegaron dañadas de lavandería ya se descontaron en la recepción de lavandería: aquí solo se clasifican las que sí llegaron.

**Qué pasa con una inspección ya registrada.** Cada lote se inspecciona **una sola vez**. El lote sale de la lista de pendientes y su inspección aparece en
**Inspecciones registradas** (con su código `INS-0001`, fecha, aptas, marras, porcentaje de marras e inspector); **Ver** abre el desglose por defecto. Si dos
personas intentan inspeccionar el mismo lote a la vez, solo se guarda la primera y la otra recibe el aviso de que el lote ya fue inspeccionado.

!!! note "Qué pasa después y qué no hace"
    - **Después de inspeccionar:** las marras van a *Producto Terminado → Liquidación de marras* y las corregibles se pueden reparar una
      vez desde *Producción → Reproceso de marras* (HU 6.4).
    - **Corrección:** una inspección no se edita; si se digitó mal, se anula con motivo y se registra de nuevo (ver «Si la inspección se digitó mal»).
    - **Muestreo:** se clasifica el lote completo, no una muestra.

### Si la inspección se digitó mal

En **Inspecciones → Ver** aparece «Anular inspección» mientras nada haya salido de ella. Escribe el motivo: el lote vuelve a la lista de
lotes por inspeccionar y la registras de nuevo. El detalle muestra además la **valoración**: costo de fábrica por prenda, costo por apta y
precio de remate de las marras (o el aviso de «costo incompleto» si falta una tarifa).

## 8. Secretaria y Vendedor: producto terminado

Menú **Producto Terminado**, con cuatro pantallas: **Ingreso**, **Existencias**, **Ajuste manual** y **Movimientos**. La Secretaria (y el Administrador) ingresan las prendas
y ajustan el inventario; el Vendedor y el Gerente solo consultan (no ven el botón **Ingresar**; en su lugar aparece *Solo consulta*).

### Ingresar un lote al inventario final

Menú **Producto Terminado → Ingreso**. Arriba aparecen las **Inspecciones por ingresar**: las que Control de Calidad ya registró con prendas aptas, cuya
orden no está anulada y que todavía no se ingresaron. La columna **Aptas** es lo que se debe repartir; las **Marras** no entran a este inventario.

1. En la fila de la inspección pulsa **Ingresar**.
2. En la tabla **Reparto por talla y color** escribe cuántas prendas aptas entran de cada talla y color (las variantes son las de la referencia del lote). Si el lote
   tenía planificado un reparto que suma exactamente las aptas, la tabla ya viene llena; puedes cambiarla.
3. Mira la suma en vivo: **el reparto debe sumar exactamente las aptas**. Lo planificado se muestra solo como comparación: puedes ingresar distinto
   mientras la suma cuadre.
4. Si quieres, escribe la **ubicación** en la bodega (texto libre, por ejemplo *Estante A2*) y las observaciones.
5. Pulsa **Registrar ingreso** y confirma. El sistema pide confirmación porque **un ingreso no se puede editar ni borrar**.

**Qué significa que no cuadre el reparto.** Si lo escrito suma menos que las aptas, la pantalla dice cuántas prendas *faltan por ubicar en una talla*; si suma más,
cuántas *sobran*. El botón **Registrar ingreso** queda desactivado hasta que la suma sea exacta, y el servidor vuelve a comprobarlo. Las cantidades deben ser números enteros.

**Qué pasa con un ingreso registrado.** Cada inspección se ingresa **una sola vez**. Sale de la lista de pendientes y aparece en **Ingresos registrados** (código `IPT-0001`,
lote, referencia, fecha, aptas, ubicación y quién ingresó); **Ver** abre el reparto por talla con lo planificado y la diferencia. Si dos personas intentan ingresar la
misma inspección a la vez, solo se guarda la primera y la otra recibe el aviso de que ya fue ingresada.

### Liquidación de marras

En **Producto Terminado → Liquidación de marras** aparecen las inspecciones con marras por ingresar. Pulsa **Ingresar** y reparte las marras
por talla y color (la suma debe ser exactamente las marras). Quedan en un inventario aparte, a precio de remate y con valor en libros $0.
La misma pantalla muestra las existencias de liquidación y sus movimientos.

**Reproceso (Jefe de Producción):** en **Producción y Trazabilidad → Reproceso de marras** se mandan a reparar las marras corregibles (un
solo intento por prenda). Al cerrar el reproceso se indica cuántas quedaron bien: esas vuelven al inventario vendible a precio normal y
las demás se quedan como marra definitiva.

**Venta de remate (Vendedor):** en **Nueva venta**, abre «Marras en liquidación» y escribe la cantidad: la línea va al precio de remate y
sale del inventario de liquidación.

### Existencias

Menú **Producto Terminado → Existencias**. Muestra, por referencia, una matriz de **color × talla** con las prendas de primera calidad disponibles y los totales. Las
celdas en cero aparecen resaltadas. Puedes buscar una referencia, filtrar por una sola y pulsar **Actualizar**. Las marras no se cuentan aquí.
Si tu rol puede ajustar, cada referencia trae el enlace **Ajustar**, que abre el *Ajuste manual* con esa referencia ya elegida.

### Ajustar el inventario (conteo físico)

Menú **Producto Terminado → Ajuste manual**. Sirve para corregir un descuadre entre lo que hay en la bodega y lo que dice el sistema: prendas perdidas,
dañadas, entregadas como muestra, un sobrante que apareció o un ingreso mal digitado. Solo la Secretaria y el Administrador ven el formulario; los demás roles
ven únicamente el historial.

1. En **Nuevo ajuste**, elige la **referencia** (o llega con ella elegida desde el enlace **Ajustar** de *Existencias*).
2. Aparece la matriz de **color × talla**. Cada celda trae el saldo del sistema (se lee debajo como *sistema N*). **Cambia solo las tallas donde lo que
   contaste en la bodega sea distinto**; deja las demás como están. Las cantidades deben ser números enteros desde cero y puedes dejar una celda en cero.
3. Las celdas que cambian se resaltan con su diferencia (por ejemplo *−2*). Abajo ves el resumen: cuántas prendas **faltaban** y cuántas **sobraban**, y cuántas tallas cambian.
   Los faltantes y los sobrantes se cuentan por separado; no se compensan entre sí.
4. Elige el **motivo**: *Error de conteo*, *Muestra comercial*, *Pérdida*, *Prenda dañada*, *Sobrante o hallazgo* u *Otro*. Algunos solo restan
   (*Muestra comercial*, *Pérdida*, *Prenda dañada*), *Sobrante o hallazgo* solo suma, y *Error de conteo* y *Otro* admiten ambos.
5. Escribe la **observación**, que es obligatoria (mínimo 10 caracteres, máximo 500).
6. Pulsa **Registrar ajuste**. El sistema muestra cada talla con su cambio (por ejemplo *30 · Azul: 12 → 10 (−2)*) y pide confirmación, porque **un ajuste no se puede editar
   ni borrar**. Al confirmar queda el aviso *Ajuste AJT-0001 registrado.*

**Cuando el ajuste es grande.** Si en una sola talla cambias **más de 20 unidades**, el motivo *Otro* no se acepta y la observación debe tener al menos 30 caracteres; la pantalla lo avisa.

**El comprobante y el historial.** Cada ajuste genera un comprobante (`AJT-0001`) que aparece en **Ajustes registrados**, con su fecha, referencia, motivo, faltantes, sobrantes y quién lo hizo.
**Ver** abre el detalle por talla (sistema, contado y diferencia) y la observación. Puedes buscar por código u observación y filtrar por motivo. Cada talla ajustada también deja una fila *Ajuste manual* en **Movimientos**.

**Mensajes que puedes ver:**

- *Revisa los conteos: deben ser números enteros desde cero.* Hay una celda con texto, decimales o un número negativo.
- *No hay diferencias: cambia el conteo de alguna talla.* Lo contado coincide con el sistema; no hay nada que ajustar.
- *«Pérdida» solo puede restar prendas* (o *solo puede sumar*): el motivo no concuerda con el sentido de la diferencia. Para sobrantes usa *Sobrante o hallazgo* o *Error de conteo*.
- *Explica el ajuste en la observación (mínimo 10 caracteres).* Falta la observación o es muy corta.
- *Un ajuste de más de 20 unidades… necesita un motivo válido: «Otro» no se acepta*, o *pide una observación de al menos 30 caracteres.*
- *El stock cambió en: …* Mientras contabas entró o salió producto de esas tallas. No se guardó nada: la matriz se recarga con los saldos reales y debes volver a contar.
- *Este ajuste ya se registró como AJT-…* Lo enviaste dos veces (por ejemplo, con un doble clic); el primero ya quedó guardado.

### Movimientos

Menú **Producto Terminado → Movimientos**. Es el historial del inventario final, de solo lectura: cada fila trae la fecha, el tipo (*Entrada de producción*, *Ajuste manual*, *Salida por venta* o *Reingreso por anulación de venta*), la referencia, la talla y el color, la cantidad con su signo, el **saldo antes y después**, el origen (el ingreso y el lote) y el usuario.
Filtra por tipo y por fechas.

### Aviso en el inicio

Quien puede ver producto terminado (Secretaria, Vendedor, Gerente y Administrador) ve en el **Inicio** la tarjeta **Nuevo stock de producto terminado** cuando hubo ingresos en
los últimos 7 días; pulsa **Ver existencias →** para abrir la matriz.

!!! warning "Qué todavía no hace"
    - **Corrección:** un ingreso o un ajuste equivocado no se puede editar ni anular; se corrige registrando otro ajuste (ver *Ajustar el inventario*).
    - **Ajustes:** no hay aprobación de un segundo rol, conteo ciego ni fotos; el ajuste cuenta prendas (no calcula su valor) y lleva un solo motivo (si hay causas distintas, haz un ajuste por cada una).
    - **Ubicaciones:** la ubicación es un texto libre; el sistema no controla ni avisa sobre las ubicaciones de bodega.
    - **Reservas y costos:** no se reserva producto para pedidos ni se calcula su valor.
    - **Ingreso parcial:** se ingresan todas las aptas de la inspección de una vez.
    - **Correo:** no se envía una notificación por correo del nuevo stock.
    - **Marras:** no entran a estas existencias; tienen su propio inventario en *Producto Terminado → Liquidación de marras* (HU 6.4).

## 9. Gerente: consulta y aprobación

El Gerente ve toda la operación en modo consulta: existencias y kardex, referencias y fichas, órdenes de producción, **Monitor de estado**, **Recursos**,
tiempos, **Liquidación de Órdenes**, **Procesos Externos (Lavandería)** (remisiones y recepciones), **Control de Calidad** (defectos e inspecciones), **Producto Terminado** (ingresos, existencias, ajustes y movimientos),
**Ventas y Despachos** (incluida la **Gestión de cartera**) y **Envíos**. No crea ni modifica nada de producción, pero sí tiene tareas propias:

- **Aprobar órdenes de compra:** en **Compras → Órdenes de compra**, las órdenes en *Borrador* muestran el botón **Aprobar**. Antes de aprobar, el sistema
  pide confirmación, porque después la orden ya no se edita y el almacén puede recibir contra ella.
- **Fijar los precios y anular facturas:** en **Ventas y Despachos → Precios** registra el costo de fábrica y los precios de cada referencia, y en
  **Ventas y Despachos → Facturas** anula una factura con motivo (sección 10). El Gerente consulta las ventas, pero no emite facturas.
- **Seguir la operación en el tablero gerencial:** en **Reportes → Tablero gerencial** (ver abajo).

### Tablero gerencial (Reportes)

Menú **Reportes → Tablero gerencial** (la pantalla se titula *Tablero de Reportes Gerenciales*). Reúne en una sola página el desempeño de producción, calidad, ventas y cartera, con
filtros, y permite llevarse los datos a Excel o CSV. Lo ve el Gerente y el Administrador, que tienen el permiso de **Reportes**; los demás roles no ven el menú.

1. **Filtra el periodo y combina criterios.** En **Filtros avanzados** usa los botones rápidos **Últimos 7 días**, **Últimos 30 días**, **Este mes** o **Todo el historial** (calculados siempre con el calendario de **Colombia**, de modo que después de las 7:00 p. m. no se adelantan un día), o escribe las fechas **Desde** y **Hasta**.
   Además puedes combinar **Tipo de jean (Silueta)**, **Referencia de jean** (si eliges un tipo, solo salen las referencias de ese tipo), **Estado de orden (Producción)**,
   **Estado de cobro (Ventas)**, **Tipo de cliente**, **Vendedor** y **Transportadora**. Los filtros se conservan si cambias de pantalla y vuelves, una insignia indica cuántos filtros están activos y **Limpiar filtros** los quita todos en un clic.
2. **Lee los indicadores.** Cinco tarjetas resumen el periodo: **Ingresos por ventas**, **Utilidad bruta estimada** (con el *Saldo en caja empresa*), **Estado de cartera del periodo**, **Producción y calidad** y **Devoluciones por vendedor** (número de guías devueltas y total del flete a cargo del vendedor).
3. **Cambia de vista con las pestañas**, cada una con su número de registros:
    - **Consolidado por Tipo de Jean**: por silueta, órdenes, prendas planificadas, aptas, marras, unidades vendidas, ingresos y utilidad bruta.
    - **Órdenes de Producción**: cada orden con su estado, referencia, responsable, lotes, aptas, marras y calidad.
    - **Ventas por Referencia**: facturas, unidades, subtotal, descuentos, base gravable, IVA, total, utilidad bruta y margen.
    - **Detalle de Ventas**: cada línea vendida con su factura, cliente, vendedor, transportadora, estado de cobro, referencia, talla y color.
    - **Devoluciones por vendedor**: número de guías devueltas y flete acumulado a cargo de cada vendedor (es solo informativo: el sistema no descuenta dinero automáticamente).
4. **Actualiza los datos.** **Actualizar datos** vuelve a calcular los indicadores a partir de lo último registrado (útil si acabas de facturar o de inspeccionar y no lo ves). Al terminar
   verás *«Indicadores y vistas analíticas actualizados.»*
5. **Exporta.**
    - **Exportar Excel (.xlsx)** descarga un libro con **las cinco hojas** (incluyendo *Devoluciones Vendedor*, empezando por la pestaña abierta) respetando los filtros. Verás *«Archivo Excel (.xlsx) generado y descargado.»*
    - **Exportar CSV (.csv)** descarga solo la **pestaña que estás viendo**. Verás *«Archivo CSV (.csv) de la vista actual descargado.»* Está desactivado si la vista no tiene registros.

!!! tip "Filtros avanzados, persistencia y paginación en los listados"
    En **Facturas**, **Guías de envío**, **Órdenes de producción y Lotes**, **Inspecciones**, **Kardex de inventario** y **Movimientos de producto terminado** puedes combinar filtros (fechas, cliente, vendedor, referencia, transportadora, lote, etapa, responsable o estado), ver el **total exacto** encontrado, recorrer todos los registros **página por página** (sin el antiguo límite oculto de 200 filas), conservar los filtros al volver a la pantalla y limpiarlos en un clic con **Limpiar filtros**.

Si ningún registro cumple los filtros, la tabla dice *«No se encontraron registros para los filtros seleccionados»*: amplía el rango de fechas o quita algún filtro. El tablero es de
**solo consulta**: no cambia nada de la operación.

!!! note "Permisos del tablero"
    El módulo **Reportes** tiene dos permisos, **Ver** y **Registrar y modificar** (*reportes.ver* y *reportes.gestionar*), y el Gerente trae ambos. Con **Ver** se consulta, se filtra y se exporta; el botón **Actualizar datos** exige además **Registrar y modificar**
    y a los demás roles no se les muestra. Si un rol personalizado necesita el tablero, márcale **Ver** en *Roles y permisos* (y **Registrar y modificar** si también debe actualizar los datos).

## 10. Vendedor: ventas y facturación

Menú **Ventas y Despachos**, con seis pantallas: **Panel de ventas**, **Nueva venta**, **Gestión de cartera**, **Facturas**, **Clientes** y **Precios**. El Vendedor (y el Administrador)
registran clientes, facturan y gestionan la cartera; el Gerente consulta, fija los precios y anula facturas.

!!! warning "No es una factura electrónica"
    La factura que genera TexCore es una **factura POS interna**: un comprobante propio de la empresa, **no una factura electrónica ante la DIAN**.
    Lo verás escrito como *«Factura POS interna. No es factura electrónica.»* en el Panel de ventas, en la lista y el detalle de las facturas y en el PDF.
    Toda venta es **contraentrega**: la transportadora cobra al cliente y gira después, así que cada factura queda **por cobrar**.

### Hacer una venta

Menú **Ventas y Despachos → Nueva venta**.

1. **Cliente.** Elige el cliente de la lista, o pulsa **Nuevo cliente** para registrarlo sin salir de la pantalla. El tipo del cliente (*Detal*, *Mayorista* o *Distribuidor*)
   decide el **precio** que se le aplica (detal, o mayorista para los dos últimos) y el **descuento máximo** que puedes darle.
2. **Prendas.** Elige una **referencia**. Aparece la matriz de **color × talla** con cuántas prendas hay disponibles en cada celda; escribe la cantidad de cada talla y
   color que se vende (un número entero; las celdas sin existencias no se pueden llenar). Puedes cambiar de referencia y seguir agregando: todas quedan en la misma factura.
   Si una referencia no tiene precio verás *«Esta referencia no tiene precio de venta: pídele al Gerente que lo registre.»*
3. **Detalle de la factura.** Cada fila muestra el precio, y puedes escribir un **descuento (%)** por línea. El descuento lo decides tú, pero con tope según el tipo de cliente:
   **Detal 5 %, Mayorista 15 % y Distribuidor 20 %**, y el precio con descuento **nunca puede quedar por debajo del costo de fábrica**. Abajo ves los **totales en vivo**:
   subtotal, descuento, base gravable, **IVA del 19 %** y **total a pagar**. Los precios y el descuento son *antes de IVA*; el IVA se suma al final. Todo en pesos enteros.
4. **Despacho.** La guía se genera **antes** en el portal de la transportadora. Elige la **transportadora** (*Interrapidísimo*, *Envía* u *Otra*, o déjala *Por definir*) y escribe el **número de guía**:
   la factura y la guía nacen juntas. Es opcional, pero conviene anotarla lo antes posible; si falta, la factura queda en **Envíos → Por despachar** (sección 11).
   Puedes añadir observaciones.
5. **Facturar.** Pulsa **Facturar $total**. El sistema valida que haya stock de cada talla y color, descuenta el inventario y genera la factura (`FV-0001`). Si pulsas dos veces
   por error, la segunda no factura otra vez.
6. **PDF.** Aparece *Factura FV-0001 generada* con el botón **Descargar PDF**. El PDF también se descarga desde **Facturas → Ver**.

### Ver y descargar facturas

Menú **Ventas y Despachos → Facturas**. Lista con el número, cliente, fecha, estado (*Emitida* o *Anulada*) y total. Busca por número de factura, cliente o documento y filtra por
**estado** y por **fechas** (*Desde* y *Hasta*). **Ver** abre el detalle con cada línea (precio, descuento e IVA del momento de la venta), el despacho y los totales, y el botón
**Descargar PDF**. Una factura **no se edita ni se borra**: lo que se vendió queda como estaba aunque después cambien los precios o los datos del cliente.

### Anular una factura (Gerente)

Si una factura tiene un error o la venta se cae, el Gerente (o el Administrador) abre **Facturas → Ver → Anular**, escribe el **motivo** (mínimo 10 caracteres) y confirma. Al anular,
las prendas **vuelven al inventario** (aparecen en *Producto Terminado → Movimientos* como *Reingreso por anulación de venta*), la factura queda como *Anulada* con su motivo y quién la anuló,
y **su número no se reutiliza**: la nueva venta lleva el siguiente. Una factura anulada no se puede anular otra vez. Solo se anula la factura completa.

### Gestión de cartera: cobro y devoluciones

Menú **Ventas y Despachos → Gestión de cartera**. Como toda venta es contraentrega, cada factura nace **pendiente de recaudo**: la transportadora cobra al cliente y gira el dinero después.
Esta pantalla sigue ese cobro y muestra, en cada factura, **en qué va su guía**. El cobro y la devolución dependen del estado real del paquete.

**Quién hace qué:**

- **Confirmar un pago** lo hacen el **Gerente** y la **Secretaria** (permiso *Confirmar recaudos contraentrega*). El **Vendedor** factura y ve su cartera, pero **no confirma su propio pago**.
- **Registrar una devolución** lo hacen el **Almacenista** y el **Gerente**, desde **Envíos → Guías**, cuando el paquete devuelto llega a la bodega.
- El **Saldo Financiero de la Empresa** solo lo ven quienes confirman pagos; el Vendedor no lo ve.

**Indicadores (arriba):** *Saldo Financiero de la Empresa* (solo para quien concilia), *Pendiente de Recaudo*, *Total Recaudado* y *Devoluciones*. Los calcula el servidor con
todas las facturas, así que no dependen de cuántas se muestren en la tabla.

**Pestañas y filtros:** *Pendientes de recaudo* (la que se abre primero), *Todas las facturas*, *Pagadas* y *Devoluciones*; la búsqueda por factura, cliente, documento o guía,
la transportadora y las fechas **Desde** y **Hasta**.

**Qué ofrece cada factura pendiente (columna Conciliación):**

| Estado de la guía | Qué dice la pantalla | Acción |
|---|---|---|
| *Entregada* | *Guía entregada: ya puedes confirmar el pago* | **Confirmar pago** |
| *Por despachar*, *En tránsito* o *Con novedad* | *El pago se confirma cuando la guía esté entregada* | Ninguna: hay que esperar |
| *Devuelta* | *Paquete devuelto: registra la devolución en Envíos* | **Devolución en Envíos** (lleva a *Envíos → Guías*) |
| Sin guía (entrega en mano o recogida en bodega) | *Sin guía: se concilia con una nota* | **Confirmar pago** con una nota obligatoria |

**Confirmar un pago:**

1. Pulsa **Confirmar pago**. Se abre *Confirmar recaudo · FV-…* con el cliente, la guía y su estado, y el **total a ingresar**.
2. Escribe la **nota**: con guía es opcional (por ejemplo, el número del giro); **sin guía es obligatoria** (mínimo 10 caracteres) y debe decir cómo se entregó y cobró.
3. Pulsa **Confirmar recaudo**. Verás *«Recaudo de FV-… confirmado. Se sumaron $ … a la caja.»* El valor se suma a la caja y la nota queda en el **movimiento de cartera**;
   la factura conserva sus observaciones originales.

**Registrar una devolución:** en **Envíos → Guías**, abre la guía *Devuelta* y pulsa **Registrar devolución** cuando el paquete esté de vuelta en la bodega. Las prendas
**vuelven una sola vez** al inventario de producto terminado, la factura queda en *Devolución* y no entra dinero a la caja. Desde Cartera ya no se registran devoluciones.

**Reglas:**

- Una factura se gestiona **una sola vez**: queda *Pagado* o *Devolución* y no se mueve. Una factura anulada no se concilia.
- No se puede confirmar el pago de una guía que no esté *Entregada*, aunque escribas una nota.
- Solo se cobra o devuelve la factura completa: no hay pagos parciales ni abonos. El flete de una devolución se registra en **Envíos**.

**Mensajes que puedes ver:**

- *La guía … está en tránsito: solo se confirma el pago de una guía entregada.* (o *por despachar*, *con novedad*, *devuelta*)
- *La factura no tiene guía: explica en la nota cómo se entregó y cobró (mínimo 10 caracteres).*
- *La factura ya fue gestionada como …* y *No se puede conciliar una factura anulada.*
- *Tu rol no tiene permiso para realizar esta acción.* (el Vendedor que intenta confirmar un pago)

### Clientes

Menú **Ventas y Despachos → Clientes**. Busca por nombre, código o documento y filtra por tipo. Con **Nuevo cliente** registras el tipo y número de documento (de 5 a 15 dígitos, sin puntos ni guiones; el
dígito de verificación solo para NIT), el nombre, el tipo de cliente, la ciudad, la dirección, el teléfono y, si quieres, el correo. El código (`CLI-0001`) lo asigna el sistema. **Editar** corrige los datos y
**Desactivar** saca al cliente de la lista de ventas sin borrar su historial (**Activar** lo devuelve). No puede haber dos clientes con el mismo documento.

### Precios (Gerente)

Menú **Ventas y Despachos → Precios**. Lista las referencias activas con su **costo de fábrica** (el piso de toda venta), su **precio mayorista** y su **precio de detal**, en pesos y antes de IVA.

Para el **Gerente** (y el Administrador), la tabla muestra además:
- **Costo calculado:** promedio ponderado por prendas aptas de las órdenes terminadas en los últimos 90 días con costos completos (`(materiales + mano de obra + servicio de lavandería) ÷ prendas aptas`), con enlace **Ver órdenes** para ver el desglose de cada orden, o **Ver faltantes** cuando falta una tarifa o el costo de un material (en ese caso no se propone valor).
- **Diferencia y alertas:** diferencia frente al costo vigente, aviso **Costo desactualizado** si el calculado es mayor al vigente, y **Precio bajo costo** cuando el costo calculado supera al precio mayorista actual (en ese caso obliga a **Subir precio y aplicar** antes de cambiar el piso).
- **Aplicar costo** (un clic cuando el mayorista cubre el nuevo costo) y **Registrar / Editar** para ajustar manualmente. El costo nunca cambia solo; si el Gerente lo aplica, las facturas ya emitidas no cambian y solo las ventas nuevas usan el nuevo piso.
- **Historial:** muestra quién cambió costo o precios, cuándo, origen (*Manual* o *Calculado desde producción*), valores anteriores y órdenes de respaldo.

El **Vendedor** consulta únicamente los precios y el costo vigente, sin ver el cálculo sugerido ni los botones de modificación o historial.

### Mensajes que puedes ver

- *Stock insuficiente. …: hay N y pides M.* Alguna talla y color no alcanza; el mensaje lista **todas** las que faltan y no se factura nada. Baja la cantidad o espera nuevo stock.
- *…: el descuento máximo para un cliente … es N %.* El descuento supera el tope del tipo de cliente.
- *…: con N % el precio queda por debajo del costo de fábrica.* Baja el descuento de esa línea.
- *Falta el precio de venta de: …* Pídele al Gerente que lo registre en **Precios**.
- *El costo calculado ($…) supera el precio mayorista vigente ($…). Sube el precio mayorista antes de aplicar este costo.* Ajusta el precio mayorista primero con **Subir precio y aplicar**.
- *No se puede aplicar el costo porque las órdenes tienen costos incompletos: …* Falta el costo de algún material o una tarifa de mano de obra vigente.
- *Elige un cliente activo.* No hay cliente elegido, o está desactivado.
- *Esta venta ya se facturó como FV-….* Enviaste el formulario dos veces; la primera ya quedó facturada.
- *Explica por qué se anula (mínimo 10 caracteres).* El motivo de la anulación es muy corto.
- *La factura FV-… ya está anulada.*

!!! warning "Qué todavía no hace"
    - **Factura electrónica:** el comprobante es interno; no se envía a la DIAN ni hace contabilidad.
    - **Formas de pago:** solo contraentrega. No hay venta de contado, a crédito ni abonos; el cobro de cada factura se confirma en la **Gestión de cartera**.
    - **Despacho:** el seguimiento de la guía (semáforo, relaciones de despacho, devoluciones) está en el módulo **Envíos** (sección 11).
    - **Pedidos y reservas:** se vende lo que hay en ese momento; no se reserva producto.
    - **Devoluciones parciales:** solo se anula la factura completa. En una devolución el flete se descuenta al vendedor, según la política de la empresa; el módulo Envíos lo registra y lo reporta, pero no lo descuenta.
    - **Precios de venta:** aunque el costo de fábrica se calcula desde producción como sugerencia (TE-174), los precios mayorista y detal los fija el Gerente.
    - **Filtros avanzados e impresión directa:** la lista filtra por texto, estado y fechas, y la factura se entrega solo en PDF.

## 11. Envíos: guías y despachos (Vendedor, Almacenista, Secretaria y Gerente)

Menú **Envíos**. Aquí se sigue cada paquete desde que se factura hasta que llega (o regresa). Cada guía tiene un estado con su **color**, como un semáforo:

| Estado | Color | Qué quiere decir |
|---|---|---|
| Por despachar | Gris | Ya tiene guía, pero el paquete sigue en la bodega. |
| En tránsito | Azul | Ya salió con la transportadora. |
| Con novedad | Amarillo | Hay un problema con la entrega (por ejemplo, una dirección errada). |
| Entregada | Verde | El cliente ya recibió el paquete. |
| Devuelta | Rojo | El paquete regresa a la empresa. |

Quién hace qué:

| Rol | Qué puede hacer en Envíos |
|---|---|
| Vendedor | Anotar la guía al vender o después, y consultar guías y relaciones. |
| Secretaria | Anotar guías, armar relaciones de despacho, cambiar estados, registrar el flete y consultar el estado. |
| Almacenista | Todo lo de la Secretaria y, además, registrar la devolución física de un paquete. |
| Gerente | Consultar todo y registrar la devolución física de un paquete. |

### Anotar la guía al facturar

La guía **se genera primero en el portal de la transportadora** (por ejemplo, la de Interrapidísimo) y después se escribe en TexCore. En **Ventas y Despachos → Nueva venta**,
en el paso **Despacho**, elige la **transportadora** y escribe el **número de guía** antes de pulsar **Facturar**: la factura y la guía nacen juntas y la guía queda *Por despachar*.
Los espacios del número se quitan solos. Si una guía de Interrapidísimo no tiene 12 dígitos, el sistema te **avisa** (revisa el número) pero te deja seguir.

Anotar la guía es opcional, pero **hay que hacerlo lo antes posible**. No puedes repetir un número: si ya está en otra factura, el sistema te dice en cuál.

### Por despachar

Menú **Envíos → Por despachar**. Lista las facturas emitidas que todavía no tienen guía, de la más antigua a la más reciente, con las horas que llevan esperando:

- Desde **4 horas** sin guía, la factura pide **atención**.
- Desde **24 horas** sin guía, está **vencida**.

En esa pantalla escribe la transportadora y el número para anotar la guía. Si te equivocas de número y el paquete **todavía no salió**, anota el correcto: la guía anterior queda anulada y la nueva
la reemplaza. Si el paquete **ya salió**, la guía no se puede reemplazar.

### Armar una relación de despacho

Cuando la transportadora recoge los paquetes, se arma la **relación de despacho** (`RD-0001`): la lista de lo que se entrega ese día. Menú **Envíos → Relaciones de despacho**.

1. Elige la **transportadora**. Solo sirven las guías *Por despachar* de esa transportadora.
2. Marca las guías que se entregan (hasta 100) y escribe el responsable y las observaciones si las hay.
3. Despacha. **Todas** las guías pasan a *En tránsito* a la vez; si una no sirve (por ejemplo, su factura se anuló), no cambia ninguna y el sistema te dice cuál es el problema.
4. Descarga el **PDF** de la relación, imprímelo y haz que la transportadora lo firme al recibir los paquetes.

Si envías el formulario dos veces por error, la segunda no crea otra relación.

### Consultar el estado de una guía

En **Envíos → Guías** verás todas las guías con su color de semáforo y puedes filtrar por estado, transportadora y fechas, o buscar por número de guía, factura o cliente. El detalle de una guía muestra
el historial de cambios (quién, cuándo y de dónde vino: a mano, de la transportadora o del sistema) y, si la hay, la línea de tiempo que reportó la transportadora.

Para las guías de **Interrapidísimo** hay un botón **Consultar estado**, que le pregunta a la transportadora cómo va el paquete y actualiza la guía. Tenlo en cuenta:

- **Nunca es automático:** solo se consulta cuando pulsas el botón, y lo ven quienes gestionan los envíos (Secretaria y Almacenista).
- **Cuida una cuota limitada:** registrar una guía nueva en el servicio de rastreo gasta una de pocas disponibles; por eso conviene consultar cuando de verdad haga falta.
- **Hay que esperar entre consultas:** la misma guía no se puede consultar otra vez antes de 10 minutos; el sistema indica cuánto falta.
- **Se muestra la última respuesta:** lo que ya se consultó queda guardado y se ve sin volver a preguntar.
- **Si el servicio no responde**, no pasa nada grave: la guía queda como estaba y puedes seguir vendiendo y despachando; cambia el estado a mano si lo necesitas.
- Para **Envía** y **Otra** no hay consulta: sus estados se cambian a mano.

### Cambiar el estado a mano: novedad y devolución

En el detalle de la guía solo se ofrecen los estados a los que se puede pasar desde el actual:

- *En tránsito* → *Entregada*, *Con novedad* o *Devuelta*.
- *Con novedad* → *En tránsito*, *Entregada* o *Devuelta*.
- *Entregada*, *Devuelta* y *Anulada* son finales: ya no se mueven.

Marcar una **novedad** o una **devolución** exige escribir **qué pasó** (mínimo 5 caracteres), por ejemplo «Dirección errada» o «El cliente rechazó el paquete». Esa nota queda en el historial.

### Devolución en cartera y flete

Cuando un paquete *Devuelto* **ya llegó a la bodega**, el Almacenista o el Gerente registra la devolución en cartera desde el detalle de la guía. Las prendas **vuelven al inventario una sola vez** y la factura
queda como devolución en la cartera (ver **Ventas y Despachos → Gestión de cartera**). Si la factura ya se cobró o ya se gestionó, el sistema no lo permite.

El **flete** (el costo del envío) se registra en la guía, en pesos enteros. Cuando el paquete es una **devolución**, ese flete se le **descuenta al vendedor** según la política de la empresa:
TexCore lo **anota a nombre del vendedor y lo muestra en el Panel de envíos**, pero **no lo descuenta de ningún pago** (no hay nómina en el sistema).

### Panel de envíos

Menú **Envíos → Panel de envíos**: cuántas guías hay en cada color, cuántas facturas están sin guía (y cuántas piden atención o están vencidas), las últimas novedades abiertas y las devoluciones por vendedor con el flete que suman.

### Anular una factura con guía

- Si la guía **todavía está por despachar**, al anular la factura la guía se anula sola.
- Si la guía **ya salió** (en tránsito, con novedad, entregada o devuelta), el sistema **no deja anular** la factura.

### Mensajes que puedes ver

- *La guía … de … ya está asignada a la factura ….* El número ya se usó en otra factura.
- *Las guías de Interrapidísimo suelen tener 12 dígitos: revisa el número.* Es un aviso, no un error.
- *La guía vigente ya fue despachada … y no se puede reemplazar.*
- *Explica qué pasó (mínimo 5 caracteres).* Falta la nota de la novedad o la devolución.
- *Una guía «…» no puede pasar a «…».* La transición no está permitida desde el estado actual.
- *Esta relación ya se creó como RD-….* Enviaste el formulario dos veces; la primera ya quedó.
- *La guía … no está por despachar …* o *… es de …, no de ….* La relación solo admite guías por despachar de una misma transportadora.
- *Esta guía se consultó hace poco: intenta de nuevo en N min.* Espera el enfriamiento.
- *El servicio de rastreo no está disponible. La guía conserva su último estado.* No se pudo consultar; la guía no cambió.
- *No se puede anular la factura: su guía ya fue despachada ….*

!!! warning "Qué todavía no hace"
    - **Rastreo solo de Interrapidísimo y solo con el botón:** no hay consulta automática ni avisos; Envía y Otra se manejan a mano.
    - **El flete de una devolución no se descuenta:** se registra y se reporta por vendedor; no hay nómina.
    - **Devolución completa:** se devuelve la factura entera, no una parte.

## 12. Trazabilidad de punta a punta (todos los roles que consultan)

Menú **Trazabilidad**. Muestra en una sola pantalla el recorrido de un **lote** (de la orden hasta el producto terminado) o de una
**venta** (de la factura hasta el recaudo). Es **solo consulta**: nada se modifica desde aquí, y cada paso tiene **Ir a la pantalla**
para abrir el módulo donde se registró.

**Cómo llegar:**

- Escribe un código en la búsqueda y pulsa **Ver trazabilidad**: orden de producción (`OP-0007`), lote (`OP-0007-L01`), inspección
  (`INS-…`), ingreso a producto terminado, factura (`FV-0009`), relación de despacho (`RD-0001`) o número de guía. No distingue
  mayúsculas. Una orden muestra sus lotes y una relación sus facturas para que elijas; si el código no existe, la pantalla lo dice.
- O pulsa **Trazabilidad** / **Ver trazabilidad** en *Órdenes de producción* (órdenes y lotes), *Monitor de estado*, *Inspecciones*,
  *Ingreso* y *Movimientos* de producto terminado, *Facturas* y *Guías*.

**Ficha de un lote**, en orden: referencia y ficha técnica, orden de producción con sus tallas, materiales consumidos, etapas con sus
tiempos, responsables, operarios y máquinas, lavandería (remisión y recepción con merma y dañadas), inspección de calidad (aptas y
marras por defecto) e ingreso a producto terminado por talla y color. Cada paso aparece como *Cumplido*, *Pendiente* o *Sin acceso*.

**¿Cuadran las cantidades?** Arriba de la ficha se comparan *Planificadas → Enviadas a lavandería → Recibidas conformes → Aptas en
calidad → Ingresadas a producto terminado*. Una diferencia sale en verde si la explica un registro (merma o dañadas en la recepción,
marras en calidad) y en ámbar, **sin justificar**, si nada la explica o si hay más prendas que en el paso anterior.

**Ficha de una venta:** la factura con el cliente, el vendedor y las prendas; la salida de inventario que generó (y el reingreso si
hubo devolución); la guía con todo su historial, también las reemplazadas; y el cobro con su movimiento de cartera.

**Lo que la pantalla no puede decir (y lo avisa):**

- **De qué compra exacta salió un material.** La salida de una orden no registra el lote de compra; por eso se listan las **compras
  previas** del material (proveedor, orden de compra y lote del proveedor) recibidas antes de la salida.
- **De qué lote salió una prenda vendida.** El producto terminado se lleva por talla y color, no por lote. La venta muestra los
  **lotes que ingresaron esa talla y color** hasta la fecha de la factura; si el stock vino de un ajuste o del inventario heredado,
  lo dice.

**Quién ve qué:** cada bloque aparece solo si tu rol puede consultar ese módulo; si no, verás *Tu rol no tiene acceso a este
módulo*, sin datos. Por ejemplo, el **Vendedor** ve la venta, el envío, el cobro y el ingreso a producto terminado, pero la orden, los
materiales, las etapas, la lavandería y la calidad le salen sin acceso.

## Preguntas frecuentes

**No veo un módulo del menú.** Tu rol no tiene permiso. Pídele a un administrador que lo ajuste en *Roles y permisos*.

**Me sale «Tu rol no tiene permiso para realizar esta acción.»** Es el mismo caso: tu rol puede ver pero no registrar, o ni siquiera ver.

**Mi cuenta dice Pendiente.** Un administrador todavía no te asignó rol.

**No encuentro las fichas técnicas en el menú.** No tienen entrada propia: se abren con el botón **Ficha técnica** de cada referencia, en
*Referencias de Jean → Catálogo de jeans*.

**El sistema no me deja recibir una orden de compra.** Quien creó la orden no puede recibirla; debe hacerlo otra persona con permiso de inventario
(normalmente el Almacenista). Tampoco se recibe contra una orden en borrador, cancelada, cerrada o ya recibida por completo.

**No puedo inspeccionar un lote / no aparece en «Lotes por inspeccionar».** El lote debe haber vuelto de lavandería con prendas recibidas conformes, estar en planta, no tener ya una inspección y pertenecer a una orden que no esté anulada. Si ya fue inspeccionado, búscalo en *Inspecciones registradas*.

**El botón de registrar la inspección está desactivado.** Las aptas más las marras no suman lo recibido, o falta una cantidad válida; la pantalla indica cuántas prendas faltan o sobran.

**No puedo ingresar una inspección / no aparece en «Inspecciones por ingresar».** La inspección debe tener prendas aptas, no haber sido ingresada ya y pertenecer a una orden que no esté anulada. Solo la Secretaria (o el Administrador) ve el botón **Ingresar**; el Vendedor y el Gerente consultan. Si ya fue ingresada, búscala en *Ingresos registrados*.

**El botón «Registrar ingreso» está desactivado.** El reparto por talla y color no suma exactamente las aptas, o hay una cantidad que no es un entero; la pantalla dice cuántas prendas faltan o sobran.

**Me equivoqué en un ingreso.** Un ingreso no se puede editar ni borrar. Se corrige con un ajuste manual en *Producto Terminado → Ajuste manual*: cuenta lo que hay en la bodega y registra la diferencia con su motivo y observación (sección 8). Si no ves ese menú, pídele a un administrador el permiso de ajustar.

**El ajuste dice «El stock cambió».** Otra persona ingresó producto (o cambió el saldo) mientras contabas. No se guardó nada; la matriz ya se recargó, así que vuelve a contar y registra de nuevo.

**Veo ceros resaltados en Existencias.** Es normal: son las tallas y colores de la referencia que todavía no tienen prendas disponibles.

**No puedo facturar una referencia.** Puede no tener precio (pídeselo al Gerente en *Ventas y Despachos → Precios*) o no tener existencias de esa talla y color. La factura es un comprobante interno, no una factura electrónica.

**No sé en qué va un paquete.** Mira el color de su guía en *Envíos → Guías*. Si es de Interrapidísimo y tienes permiso de gestionar los envíos, pulsa **Consultar estado** (la misma guía no se consulta otra vez antes de 10 minutos). Para Envía y Otra el estado lo cambia a mano quien despacha.

**Una factura aparece en «Por despachar».** Todavía no tiene el número de guía: genéralo en el portal de la transportadora y anótalo ahí. Desde 4 horas pide atención y desde 24 horas está vencida.

**Me equivoqué en el número de la guía.** Si el paquete aún no salió (*Por despachar*), anota el número correcto y reemplaza al anterior. Si ya salió, no se puede reemplazar.

**No me deja anular una factura.** Si su guía ya fue despachada (en tránsito, con novedad, entregada o devuelta), la factura no se anula. Con la guía todavía por despachar sí se puede y la guía se anula sola.

**Me equivoqué en una factura.** No se edita ni se borra. El Gerente la anula en *Ventas y Despachos → Facturas* con un motivo; las prendas vuelven al inventario y se emite una factura nueva (sección 10).

**Generé una remisión a lavandería y el lote ya no aparece para enviar.** Es lo normal: al generar la remisión el lote sale de la planta y queda *En Tránsito / Externo*. Vuelve a la
planta cuando se asienta su recepción en *Procesos Externos (Lavandería) → Recepción de Lavandería*.

**El botón «Asentar Reingreso a Planta & Liquidar» está desactivado.** Algún lote no cuadra (conformes + merma + dañadas deben sumar exactamente lo enviado), falta el motivo de la merma o el tipo de
daño. El recuadro *No se puede asentar aún* dice cuál es el problema. Si el botón está activo pero el navegador te marca un campo, falta el número de la **Factura / Remisión Externa del Proveedor**.

**Un lote ya volvió de lavandería pero no lo veo en Inspecciones.** Primero debe asentarse su recepción y haber vuelto al menos una prenda conforme. Después aparece en *Control de Calidad → Inspecciones → Lotes por inspeccionar*
(salvo que su orden esté anulada o ya tenga inspección).

**Un cliente rechazó el paquete: ¿cómo lo registro en cartera?** En *Ventas y Despachos → Gestión de cartera*, busca la factura en *Pendientes de recaudo* y pulsa **Devolución** con el motivo. Las prendas vuelven al inventario
de producto terminado y no se suma dinero al saldo. Si no ves los botones **Pagado** y **Devolución**, tu rol solo consulta (por ejemplo, el Gerente) o la factura ya fue gestionada o está anulada.

**Me equivoqué al marcar una factura como Pagada o Devuelta.** La cartera de una factura se gestiona una sola vez y no se puede deshacer desde la pantalla. Avisa a quien administre el sistema antes de seguir.

**No veo el menú «Reportes».** El tablero gerencial es del Gerente y del Administrador. Un rol personalizado necesita el permiso **Ver** del módulo Reportes en *Roles y permisos*.

**El tablero gerencial no muestra mis últimas ventas o inspecciones.** Pulsa **Actualizar datos**, que recalcula los indicadores, y revisa que el rango de fechas y los filtros no los estén dejando fuera
(**Limpiar filtros** o **Todo el historial**).

**La liquidación dice «Sin tarifa» o «Sin costo».** Falta registrar la tarifa por minuto de esa etapa (pestaña *Tarifas por Minuto*) o la compra del
material se registró sin costo unitario. El cálculo se muestra como parcial hasta completarlo.
