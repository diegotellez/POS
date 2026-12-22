import sys
from base import *

C = sys.argv[1]
SALIDA = sys.argv[2]

h = []

# ------------------------------------------------------------------ 1
h += [h1('1. Bienvenida')]
h += [p('Este manual explica cómo usar el <b>Sistema POS</b> en el día a día de la droguería: abrir la caja, vender, cobrar, '
        'imprimir tickets, cerrar la caja y, para el administrador, manejar productos, precios, inventario y reportes.'),
      p('Las secciones 2 a 6 son para todo el personal de caja. Las secciones 7 a 12 son solo para administradores. La '
        'sección 13 explica lo que recibe el dueño del negocio.')]
h += [h2('1.1 Roles')]
h += [tabla(['Función', 'Cajero', 'Administrador'], [
    ['Vender, cobrar e imprimir tickets', 'Sí', 'Sí'],
    ['Abrir y cerrar el turno de caja, y corregir la base', 'Sí', 'Sí'],
    ['Registrar gastos y pedidos pagados en el turno', 'Sí', 'Sí'],
    ['Anular un gasto registrado por error', 'No', 'Sí'],
    ['Ver el historial y anular ventas', 'Sí', 'Sí'],
    ['Crear productos desde la venta', 'No', 'Sí'],
    ['Reabrir un turno cerrado por error', 'No', 'Sí'],
    ['Productos, precios, categorías e inventario', 'No', 'Sí'],
    ['Reportes, usuarios, auditoría, configuración y respaldos', 'No', 'Sí'],
], [9, 3, 3])]
h += [h2('1.2 Un día normal en la caja')]
h += [pasos([
    '<b>Ingresar</b> con su usuario (sección 2).',
    '<b>Abrir el turno</b> registrando la base de efectivo (sección 3).',
    '<b>Vender</b> durante el día (sección 4) y <b>registrar los gastos</b> que se pagan con la caja (sección 3.2).',
    '<b>Cerrar el turno</b>: contar el efectivo y registrar el arqueo. Se envía el cierre al dueño por WhatsApp (sección 6).',
    'El administrador <b>descarga el respaldo</b> del día (sección 12).',
])]

# ------------------------------------------------------------------ 2
h += [PageBreak(), h1('2. Ingresar al sistema')]
h += [pasos([
    'Abra el acceso directo <b>Caja POS</b> del escritorio (o el archivo <font face="Mono">index.html</font>).',
    'Escriba su <b>usuario</b> y <b>contraseña</b> y pulse <b>Ingresar</b>.',
])]
h += [figura(C + '/u01-login.jpg', 'Figura 1. Inicio de sesión.', ancho=UTIL * 0.42, recorte=(0.33, 0.22, 0.67, 0.78))]
h += [h2('2.1 La pantalla principal')]
h += [viñetas([
    '<b>Menú lateral</b> (izquierda): las pantallas del sistema. El cajero ve Ventas, Historial de ventas, Turno de caja y Soporte; el administrador ve todas.',
    '<b>Barra superior</b>: nombre del negocio, usuario conectado y su rol, y el botón para <b>cerrar sesión</b> (icono de salida, a la derecha).',
    'Los <b>avisos</b> aparecen abajo al centro durante unos segundos: verde para operaciones exitosas, rojo para errores y naranja para alertas.',
    'En celular o pantallas pequeñas, el menú se abre con el botón de tres líneas de la barra superior.',
])]
h += [caja('Consejo', 'Cierre la sesión cuando entregue la caja a otra persona, para que cada venta quede registrada a nombre de quien la hizo.')]

# ------------------------------------------------------------------ 3
h += [h1('3. Turno de caja: apertura, base y gastos')]
h += [p('El turno de caja es <b>de cada usuario</b>: cada uno (administrador o cajero) abre su propio turno con su base, vende en él, '
        'registra allí sus gastos y cambios, y lo cierra con su propio arqueo. Cada usuario tiene un número de turno fijo: el administrador es el '
        '<b>Turno 1</b> y el cajero el <b>Turno 2</b> (se cambia en Usuarios), y pueden estar abiertos al mismo tiempo. <b>No se puede vender sin tener su turno abierto.</b>')]
h += [pasos([
    'En el menú, entre a <b>Turno de caja</b>.',
    'Escriba la <b>base inicial de efectivo</b>: el dinero con el que empieza la caja para dar cambio (si no hay, deje 0). '
    'Cada usuario abre el suyo; el cajero no necesita al administrador para abrirlo.',
    'Pulse <b>Abrir turno</b>. El sistema lo lleva a Ventas.',
])]
h += [figura(C + '/u06-abrir-turno.jpg', 'Figura 2. Apertura del turno con la base de efectivo.', alto_max=8 * cm, recorte=(0.18, 0.07, 0.72, 0.42))]
h += [p('El administrador ve en <b>Turno de caja &gt; Otros turnos abiertos</b> los turnos de los demás usuarios (base, lo vendido y el '
        'efectivo esperado) y puede <b>cerrar</b> el de alguien que se fue sin cerrarlo, contando ese efectivo. También puede reabrir el último '
        'turno cerrado de cada usuario.')]
h += [h2('3.1 Corregir la base')]
h += [p('Si la base quedó mal (se contó mal o se abrió con un valor equivocado), en <b>Turno de caja</b> despliegue '
        '<b>¿La base quedó mal? Corregir la base inicial</b>, escriba el valor correcto y el motivo, y pulse <b>Guardar base</b>. '
        'Lo puede hacer el cajero o el administrador mientras el turno esté abierto; el cambio queda en Auditoría.')]
h += [h2('3.2 Registrar gastos y pedidos pagados')]
h += [p('Cuando se paga algo con dinero de la caja (un pedido, un servicio, un sueldo o un adelanto), regístrelo '
        'en <b>Turno de caja &gt; Gastos y pedidos pagados en este turno</b>:')]
h += [pasos([
    'Elija el <b>tipo</b>: <b>Pedidos</b>, <b>Servicios</b>, <b>Sueldos</b> u Otros.',
    'Escriba el <b>valor</b> y <b>con qué se pagó</b>: efectivo de la caja, Nequi, QR o transferencia.',
    'Para Pedidos, Servicios y Otros escriba el <b>concepto</b> (qué se pagó y, si aplica, la factura o el proveedor).',
    'Pulse <b>Registrar</b>. El gasto aparece en la lista del turno. Si se pagó en efectivo, el cajón se abre (si está configurado).',
])]
h += [figura(C + '/u06b-gastos.jpg', 'Figura 3. Gastos del turno y corrección de la base.', alto_max=13 * cm, recorte=(0.18, 0.0, 0.72, 1.0))]
h += [caja('Así afecta la caja', ['Lo pagado en <b>efectivo</b> sale del cajón: se descuenta del efectivo esperado al cerrar. Lo pagado por '
           'Nequi, QR o transferencia queda registrado pero no cambia el efectivo del cajón.',
           'El sistema no deja registrar un pago en efectivo mayor al dinero que debería haber en la caja. Si un gasto se registró por '
           'error, un administrador puede <b>anularlo</b> (con motivo) mientras el turno está abierto.'], 'nota')]

h += [h2('3.3 Sueldos semanales y adelantos')]
h += [p('Los sueldos se liquidan por semana, de lunes a domingo. Un administrador registra una sola vez a cada empleado con su '
        '<b>sueldo semanal</b> en <b>Respaldo y configuración &gt; Empleados y sueldo semanal</b>. Después, cualquier usuario '
        'registra los pagos desde el turno:')]
h += [pasos([
    'En <b>Tipo</b> elija <b>Sueldos</b>.',
    'Elija el <b>empleado</b>, si es un <b>Adelanto</b> o el <b>Pago de la semana</b>, y la <b>semana</b> (esta, la pasada o la anterior).',
    'Debajo se ve el sueldo semanal, los adelantos ya entregados, lo pagado y lo <b>pendiente</b>. Con "Pago de la semana" el '
    'valor se llena solo con lo pendiente (sueldo menos adelantos).',
    'Escriba una nota si quiere (por ejemplo "transporte") y pulse <b>Registrar</b>.',
])]
h += [figura(C + '/u06c-sueldos.jpg', 'Figura 3b. Pago de la semana: el sistema descuenta el adelanto y sugiere lo pendiente.', alto_max=12 * cm)]
h += [p('La tabla <b>Sueldos de la semana</b> resume a cada empleado. Si un pago haría que reciba más que su sueldo semanal, el '
        'sistema pide confirmación. Los sueldos aparecen como gasto tipo "Sueldos" en el cierre, el WhatsApp y los reportes.')]

# ------------------------------------------------------------------ 4
h += [CondPageBreak(12 * cm), h1('4. Vender')]
h += [figura(C + '/u02-ventas.jpg', 'Figura 4. Pantalla de ventas: buscador y productos a la izquierda, ticket a la derecha.')]
h += [h2('4.1 Agregar productos al ticket')]
h += [p('Hay tres formas de agregar un producto; puede combinarlas en la misma venta:')]
h += [tabla(['Forma', 'Cómo'], [
    ['Escanear', 'Con el cursor en el buscador, pase el producto por el lector de código de barras. Se agrega solo.'],
    ['Buscar por nombre', 'Escriba parte del nombre (por ejemplo "ibupro") y haga clic en el producto de la lista.'],
    ['Código interno', 'Escriba el código interno (por ejemplo 200002) y presione Enter.'],
], [3.5, 12.5])]
h += [p('Si agrega el mismo producto otra vez, se suma una unidad a la línea existente. Cuando el buscador está vacío, la '
        'lista muestra los productos que ya tienen precio para vender con clics.')]
h += [p('Arriba de la pantalla están <b>todas las categorías</b>, en orden alfabético y a la vista (sin desplazarse). '
        'Toque una para buscar solo en ella (al tocar otra, la anterior se desmarca); una categoría incluye sus subcategorías (por ejemplo, '
        '<b>Medicamentos</b> incluye Analgésicos, Antigripales, etc.). Tocar de nuevo la categoría elegida la desmarca, y '
        '<b>Todas</b> o <b>Quitar filtro</b> vuelven a buscar en todo el catálogo. Debajo está la barra de búsqueda, y '
        'encima de los resultados se lee dónde se está buscando, por ejemplo: <i>4 productos para "dolex" en Analgésicos y '
        'antiinflamatorios</i>. Si no hay resultados en las categorías elegidas, el botón <b>Buscar en todas las categorías</b> '
        'repite la búsqueda en todo el catálogo. El lector de código de barras siempre encuentra el producto, sin importar la categoría.')]
h += [figura(C + '/u02b-categorias.jpg', 'Figura 5. Búsqueda dentro de una categoría al vender.', alto_max=12 * cm, recorte=(0.18, 0.07, 0.67, 0.95))]
h += [h2('4.2 Modificar el ticket')]
h += [viñetas([
    '<b>Cantidad</b>: use los botones <b>–</b> y <b>+</b>, o escriba la cantidad en la casilla del producto.',
    '<b>Quitar un producto</b>: pulse el icono de la papelera de esa línea.',
    '<b>Vaciar</b>: borra todo el ticket (pide confirmación).',
    'Si la cantidad supera las existencias, la línea muestra "stock disponible" en naranja. La venta se puede hacer igual, pero avise al administrador.',
])]
h += [caja('El ticket no se pierde', 'El ticket en curso queda guardado aunque cambie de pantalla, recargue la página o cierre la '
           'sesión. Se borra solo al cobrar o al pulsar Vaciar.', 'nota')]
h += [h2('4.3 Productos sin precio o que no existen')]
h += [viñetas([
    'Un producto que dice <b>"Sin precio"</b> no se puede vender. Pida al administrador que le asigne precio en la pantalla Precios.',
    'Un producto <b>AGOTADO</b> (stock 0) no se puede vender, y no se puede llevar más cantidad de la que hay. Registre primero la compra. '
    'Si el negocio prefiere vender aunque el sistema marque 0, el administrador activa <i>Permitir vender productos sin stock</i> en Configuración.',
    'Si escanea o busca algo que <b>no existe</b>, el sistema lo indica. El administrador verá el botón <b>Agregar como producto nuevo</b> '
    '(el código escaneado queda escrito): al guardarlo con precio, pasa directo al ticket sin perder lo que ya estaba.',
])]
h += [figura(C + '/u19-no-encontrado.jpg', 'Figura 6. Código no registrado: el administrador puede crearlo sin salir de la venta.', alto_max=7 * cm, recorte=(0.18, 0.07, 0.68, 0.5))]

h += [PageBreak(), h2('4.4 Cobrar')]
h += [pasos([
    'Pulse <b>Cobrar</b> o la tecla <b>F2</b>.',
    'Por defecto se registra todo en <b>Efectivo</b>. Para otro medio (<b>Nequi</b>, <b>QR</b> o <b>Transferencia</b>), cámbielo en la lista <i>Método</i>.',
    '<b>Pago mixto</b>: escriba el monto del primer medio y pulse <b>Agregar otro método de pago</b>; el sistema propone el valor que falta.',
    'Para calcular el cambio, escriba el <b>efectivo recibido</b>: el sistema muestra el <b>cambio a devolver</b>.',
    'Opcional: despliegue <b>Datos del cliente</b> y escriba nombre y documento (aparecen en el ticket).',
    'Cuando diga "Los pagos cuadran con el total", pulse <b>Confirmar venta</b> (o Enter).',
])]
h += [caja('Cajón monedero', 'Si el pago incluye efectivo, el cajón se abre solo (si el administrador lo configuró). Con Nequi, QR o '
           'transferencia no se abre. Para abrirlo sin una venta use <b>Abrir cajón</b>, debajo del botón Cobrar: pide confirmación y queda en Auditoría.', 'nota')]
h += [figura(C + '/u03-pago.jpg', 'Figura 7. Registro de pago mixto (efectivo y Nequi) con cálculo del cambio.', alto_max=8.8 * cm, recorte=(0.3, 0.09, 0.7, 0.9))]
h += [CondPageBreak(9 * cm), h2('4.5 Imprimir el ticket')]
texto45 = [p('Al confirmar, el sistema pregunta si desea imprimir el comprobante (si el cajón está en modo "Al imprimir" y se pagó en efectivo, el ticket se imprime solo). Pulse <b>Imprimir ticket</b> para abrir el diálogo '
             'de impresión (elija la impresora térmica) o <b>No imprimir</b>.'),
           p('Si algún producto queda con stock bajo o agotado, aparece un aviso naranja. El ticket se puede reimprimir '
             'después desde el Historial de ventas.')]
_img = PILImage.open(C + '/u04-ticket.jpg')
_w = 4.0 * cm
tk = [Image(C + '/u04-ticket.jpg', width=_w, height=_w * _img.size[1] / _img.size[0]), Paragraph('Figura 8. Comprobante (80 mm).', E['pie'])]
lado = Table([[texto45, tk]], colWidths=[UTIL - 4.6 * cm, 4.6 * cm])
lado.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0),
                          ('RIGHTPADDING', (0, 0), (0, 0), 14), ('BOX', (1, 0), (1, 0), 0, colors.white)]))
h += [lado]

# ------------------------------------------------------------------ 5
h += [PageBreak(), h1('5. Historial de ventas, cambios y anulaciones')]
h += [p('En <b>Historial de ventas</b> se consultan las ventas del turno actual o de cualquier turno anterior.')]
h += [viñetas([
    '<b>Filtros</b>: turno, estado (completada / anulada) y rango de fechas.',
    '<b>Ver detalle</b> (icono de documento): productos, precios y pagos de la venta.',
    '<b>Reimprimir</b> (icono de impresora): vuelve a imprimir el ticket.',
    '<b>Devolver / Cambiar</b>: registra la devolución de uno o varios productos, o un cambio por otros (sección 5.1). '
    'También está dentro de <b>Ver detalle</b>. En pantallas angostas se ocultan las columnas Usuario, Cliente y Pago para que los botones se vean siempre.',
    '<b>Anular</b>: cancela la venta completa. Pide el <b>motivo</b>, devuelve los productos al inventario y queda registrado en Auditoría. '
    'Las ventas anuladas no suman en el cierre. Una venta que ya tiene cambios no se anula: se ajusta con Devolver / Cambiar.',
])]
h += [figura(C + '/u05-historial.jpg', 'Figura 9. Historial de ventas del turno.', alto_max=8 * cm)]
h += [h2('5.1 Devolver o cambiar productos de una venta')]
h += [p('Cuando un cliente vuelve para cambiar productos, busque la venta en el Historial y pulse <b>Devolver / Cambiar</b>. '
        'La ventana tiene tres pasos numerados y parte de lo que el cliente tiene hoy de esa venta (incluidos cambios anteriores).')]
h += [pasos([
    '<b>¿Qué devuelve el cliente?</b> Baje con el botón – (o escribiendo) la cantidad del producto que trae. La fila se marca "devuelve".',
    '<b>¿Qué se lleva a cambio?</b> En el recuadro punteado, busque por nombre o escanee el código de barras del producto nuevo y tóquelo. '
    'Aparece en la lista <i>Se lleva</i>, donde puede cambiar la cantidad o quitarlo con la papelera. Si solo devuelve, deje este paso vacío.',
    '<b>Diferencia.</b> Se ve cuánto <b>devuelve</b>, cuánto <b>se lleva</b> y cuánto <b>paga</b> el cliente. Si se lleva algo más caro, '
    'elija el método de pago del excedente; en efectivo puede escribir con cuánto paga y el sistema calcula el cambio a entregar.',
    'Pulse <b>Registrar y cobrar</b> (o <b>Registrar cambio</b> si no hay excedente). Si quiere, imprima el comprobante.',
])]
h += [figura(C + '/u05c-cambio.jpg', 'Figura 10. Devuelve un producto y se lleva otro más caro: el cliente paga el excedente.', alto_max=11 * cm, recorte=(0.16, 0.08, 0.84, 0.96))]
h += [tabla(['Diferencia', 'Qué hace el sistema'], [
    ['El cliente lleva más valor', 'Cobra la diferencia con el método de pago elegido (efectivo, Nequi, QR o transferencia).'],
    ['El cliente lleva menos valor', '<b>Norma: no se devuelve dinero.</b> La diferencia queda registrada como "saldo a favor no devuelto" y así lo dice el comprobante.'],
    ['Caso excepcional', 'Un <b>administrador</b> puede marcar "devolver el dinero", indicando el método y el <b>motivo</b> (obligatorio). Queda en Auditoría.'],
    ['Sin diferencia', 'Solo se ajusta el inventario.'],
], [5, 11])]
h += [p('El cambio queda registrado en el <b>turno de quien lo hace</b> (el del día en que se hace), no en el de la venta original, para que la caja '
        'cuadre con el dinero real. Lo devuelto vuelve al inventario y lo nuevo sale de él. En el cierre y en el mensaje de WhatsApp '
        'aparecen la cantidad de cambios, el saldo no devuelto y el dinero devuelto, si hubo.')]
h += [caja('Atención', 'Anular una venta no se puede deshacer. Si se equivocó de producto antes de cobrar, corrija el ticket en '
           'lugar de cobrar y anular.', 'aviso')]

# ------------------------------------------------------------------ 6
h += [PageBreak(), h1('6. Cerrar el turno de caja')]
h += [pasos([
    'Cuente el efectivo que hay en la caja (incluida la base inicial).',
    'Entre a <b>Turno de caja</b>, escriba el <b>efectivo contado</b> y pulse <b>Cerrar turno</b>.',
    'Confirme. Después de cerrar ya no se pueden registrar ventas en ese turno.',
])]
h += [figura(C + '/u07a-cerrar.jpg', 'Figura 11. Turno abierto: resumen del día y formulario de arqueo.', alto_max=8 * cm, recorte=(0.18, 0.07, 0.72, 0.6))]
h += [h2('6.1 El arqueo')]
h += [p('El sistema calcula el <b>efectivo esperado</b> = base inicial + ventas en efectivo del turno − gastos pagados en efectivo, '
        'y lo compara con lo contado:')]
h += [tabla(['Resultado', 'Significado'], [
    ['Cuadre exacto', 'Lo contado es igual a lo esperado.'],
    ['FALTANTE (en rojo)', 'Hay menos dinero del esperado. Revise vueltos, ventas en efectivo registradas como Nequi o QR, o retiros sin registrar.'],
    ['SOBRANTE', 'Hay más dinero del esperado. Revise ventas no registradas o pagos por Nequi o QR registrados como efectivo.'],
], [4, 12])]
h += [h2('6.2 Envío del cierre al dueño')]
h += [p('Si el administrador configuró el número de WhatsApp, al cerrar se abre WhatsApp con un mensaje ya escrito. <b>Solo '
        'tiene que tocar Enviar.</b> Si WhatsApp no se abre, use el botón <b>Enviar resumen por WhatsApp</b> del resumen del cierre.')]
h += [figura(C + '/u07c-resumen.jpg', 'Figura 12. Resumen del cierre: arqueo, todos los productos vendidos y envío por WhatsApp.', alto_max=13 * cm, recorte=(0.18, 0.0, 0.72, 1.0))]
h += [h2('6.3 Si cerró la caja por error')]
h += [p('Avise al administrador: en <b>Turno de caja</b> verá <b>¿Cerraste la caja por error? &gt; Reabrir turno</b>. El turno '
        'vuelve a quedar abierto con sus ventas y se borra el arqueo. Solo se puede reabrir el último turno y solo si no se ha '
        'abierto otro después.')]

# ------------------------------------------------------------------ 7
h += [PageBreak(), h1('7. Productos (administrador)')]
h += [p('En <b>Productos</b> se ve todo el catálogo con código, categoría, <b>precio de compra</b>, <b>precio de venta</b>, '
        '<b>ganancia</b> (calculada), stock y stock mínimo. El stock en naranja indica que está en el mínimo o por debajo; la ganancia '
        'en rojo, que el producto se vende por debajo del costo.')]
h += [figura(C + '/u09-productos.jpg', 'Figura 13. Catálogo de productos filtrado.', alto_max=8 * cm)]
h += [viñetas([
    '<b>Nuevo producto</b>: nombre (obligatorio), código de barras, descripción, categoría, precio de compra, precio de venta, stock mínimo y stock inicial. '
    'Mientras escribe los precios se muestra la <b>ganancia por unidad</b> (venta menos compra) con el porcentaje sobre la venta y sobre el costo. '
    'El <b>código interno</b> se genera solo (2000xx).',
    'El <b>precio de compra</b> también se actualiza solo al cargar una factura en Compras.',
    '<b>Disponibles</b>: las unidades se corrigen escribiendo directamente en la columna. <b>Enter</b> guarda y pasa al producto siguiente; '
    '<b>Esc</b> deshace. Cada cambio queda como ajuste de inventario (Inventario &gt; Movimientos y Auditoría).',
    'Si el POS está abierto en varias ventanas, cada una se actualiza sola cuando otra vende o ajusta unidades. '
    'Si se vendió mientras usted escribía una cantidad, el sistema no la guarda: muestra el número real para que lo revise.',
    '<b>Editar</b> (lápiz): cambia los datos, incluidas las unidades disponibles con un motivo opcional (por ejemplo, conteo físico).',
    '<b>Desactivar</b>: el producto deja de aparecer en ventas, pero se conserva. Con <i>Mostrar inactivos</i> se puede reactivar.',
    '<b>Eliminar</b> (papelera roja): borra el producto. Se puede borrar aunque tenga compras (la factura conserva el nombre). Si ya tiene ventas, no se borra sino que se desactiva, para conservar el historial de ventas. '
    'Con las casillas de la izquierda se pueden <b>eliminar varios</b> a la vez (por ejemplo, productos del catálogo base que no maneja).',
    '<b>Stock mínimo</b>: cuando el stock llega a ese número, el sistema avisa. Con 0 no se generan alertas.',
])]
h += [figura(C + '/u10-producto-form.jpg', 'Figura 14. Formulario de producto.', alto_max=10 * cm, recorte=(0.3, 0.03, 0.7, 0.97))]

# ------------------------------------------------------------------ 8
h += [PageBreak(), h1('8. Precios (administrador)')]
h += [p('La pantalla <b>Precios</b> sirve para asignar precios rápido, en especial a los 288 productos del catálogo base que '
        'vienen sin precio. La barra superior muestra cuántos productos tienen precio.')]
h += [h2('8.1 Carga rápida producto por producto')]
h += [pasos([
    'Deje marcado <b>Solo sin precio</b> para ver lo que falta. Filtre por nombre o categoría si lo necesita.',
    'Escriba el precio y presione <b>Enter</b>: se guarda (la fila se pone verde) y el cursor pasa al siguiente producto.',
    'Para asociar el código de barras real, haga clic en la casilla <i>Escanear</i> del producto y páselo por el lector: el cursor salta a su precio.',
])]
h += [figura(C + '/u11-precios.jpg', 'Figura 15. Carga rápida de precios.', alto_max=9 * cm)]
h += [h2('8.2 Cargar precios desde WhatsApp o texto')]
h += [p('Si el proveedor o el dueño envía los precios por WhatsApp (texto o audio), el sistema los interpreta:')]
h += [pasos([
    'Para un audio: en WhatsApp mantenga presionada la nota de voz &gt; <b>Transcribir</b>, y copie el texto.',
    'En Precios pulse <b>Cargar desde WhatsApp o texto</b>, pegue el texto y pulse <b>Interpretar</b>.',
    'Revise la tabla. <b>Coincide</b>: el producto se reconoció con seguridad. <b>Revisar</b>: elija el producto correcto de la lista, '
    'o deje <b>Crear producto nuevo</b>. Puede corregir cualquier precio.',
    'Pulse <b>Guardar precios</b>.',
])]
h += [tabla(['Se puede escribir o dictar así', 'Precio que entiende'], [
    ['Dolex niños 10+, 14 mil', '$14.000'],
    ['Advil max a 8.500', '$8.500'],
    ['Pañales etapa 4 x 30 a 45 lucas', '$45.000'],
    ['Buscapina catorce mil quinientos', '$14.500'],
    ['Alka seltzer 12 tabletas 15k', '$15.000'],
], [10, 6])]
h += [p('La presentación del producto (500 mg, x 10, 2+) no se confunde con el precio. Se pueden poner varios productos en '
        'un mismo mensaje, cada uno seguido de su precio.')]
h += [figura(C + '/u12b-whatsapp-revision.jpg', 'Figura 16. Revisión de precios interpretados desde un mensaje.', alto_max=9.5 * cm, recorte=(0.15, 0.1, 0.85, 0.9))]

# ------------------------------------------------------------------ 9
h += [PageBreak(), h1('9. Categorías (administrador)')]
h += [p('Las categorías ordenan el catálogo y permiten filtrar en Precios. Pueden tener subcategorías (por ejemplo '
        'Medicamentos &gt; Analgésicos). Escriba el nombre, elija la categoría padre si es subcategoría y pulse <b>Agregar</b>. '
        'Con el lápiz se renombra o se cambia de padre; con la papelera se elimina (sus productos quedan sin categoría).')]
h += [figura(C + '/u20-categorias.jpg', 'Figura 17. Árbol de categorías con cantidad de productos.', alto_max=9 * cm)]

# ------------------------------------------------------------------ 10
h += [PageBreak(), h1('10. Compras e inventario (administrador)')]
h += [h2('10.1 Cargar una factura de compra')]
h += [p('En <b>Compras</b> se carga la factura completa del proveedor de una sola vez. El borrador se guarda solo: puede salir de la '
        'pantalla, atender una venta y volver sin perder nada.')]
h += [pasos([
    'Elija el <b>proveedor</b> (o <b>+ Nuevo</b>), escriba el <b>número de factura</b>, la fecha y si es de contado o a <b>crédito</b> (con la fecha de vencimiento del pago).',
    'Agregue las líneas de una de estas formas: <b>buscando o escaneando</b> cada producto (por nombre, código de barras o código del proveedor); '
    '<b>Importar ZIP / XML</b>: el ZIP de la factura electrónica tal como llega al correo (descárguelo y súbalo, o arrástrelo a la pantalla; '
    'se pueden subir varios a la vez y las demás facturas quedan en <b>Facturas por cargar</b>); o <b>Pegar líneas</b> (el texto que le prepare Claude a partir de una foto, o una tabla de Excel).',
    'En cada línea revise <b>cantidad</b>, <b>bonificación</b> (unidades de obsequio), <b>costo</b> y <b>precio de venta</b>. El sistema muestra el margen (en rojo si es menor al 15 % '
    'o negativo) y avisa si el costo subió. Lote y vencimiento son opcionales.',
    'Marque la casilla <b>✓</b> de cada línea a medida que verifica la mercancía (igual que el resaltado en la factura de papel).',
    'Pulse <b>Guardar factura y sumar al inventario</b>. El stock sube con lo comprado más lo bonificado, y si cambió el precio de venta se actualiza.',
])]
h += [figura(C + '/u13d-factura.jpg', 'Figura 18. Carga de una factura: bonificación junto a la compra, margen y verificación por línea.', alto_max=11 * cm)]
h += [tabla(['Situación', 'Qué hace el sistema'], [
    ['Primera factura de un proveedor', 'Los productos que no reconoce quedan "Sin emparejar": pulse <b>Elegir producto</b> o <b>Crear</b>, o <b>Crear todos los que faltan</b> para crearlos de una vez con el nombre y el código de barras de la factura.'],
    ['Facturas siguientes', 'El sistema recuerda el código de cada producto en ese proveedor y empareja las líneas solo.'],
    ['Bonificaciones (ej. Roma: 1000016141 y 2000016141)', 'Si al crear el proveedor marcó que el primer dígito indica el tipo de línea, la bonificación se suma a la misma línea del producto.'],
    ['"revisar" en una línea', 'Se emparejó por el nombre: confirme que es la misma presentación.'],
    ['Factura repetida', 'No se deja guardar dos veces el mismo número del mismo proveedor.'],
    ['Factura a crédito', 'Queda en <b>Facturas a crédito por pagar</b>. Al pagarla, <b>Registrar pago</b> la anota como gasto tipo Pedidos en el turno abierto.'],
    ['Vencimientos', '<b>Próximos a vencer</b> lista los lotes que vencen en 6 meses. Es solo un aviso: no impide vender.'],
], [5, 11])]
h += [h2('10.2 Entrada rápida de un producto')]
h += [pasos([
    'Para sumar un solo producto sin factura, entre a <b>Inventario &gt; Entrada rápida</b>.',
    'Elija el producto (o <b>+ Nuevo producto</b>), escriba la <b>cantidad</b> y una <b>referencia</b>, y pulse <b>Registrar entrada</b>.',
])]
h += [figura(C + '/u13-compras.jpg', 'Figura 18b. Entrada rápida de un producto.', alto_max=6.5 * cm, recorte=(0.18, 0.07, 1.0, 0.5))]
h += [h2('10.3 Ajuste manual')]
h += [p('Para corregir el stock después de un conteo físico, una merma o un vencimiento: elija el producto (se muestra su stock '
        'actual), escriba el <b>nuevo stock</b> real y el <b>motivo</b>. El ajuste queda en Auditoría.')]
h += [h2('10.4 Historial de movimientos')]
h += [p('Lista los últimos 500 movimientos: compras (Entrada), ventas, anulaciones y ajustes manuales, con fecha, cantidad y referencia.')]
h += [figura(C + '/u13c-movimientos.jpg', 'Figura 19. Historial de movimientos de inventario.', alto_max=8 * cm)]
h += [h2('10.5 Stock bajo y Revisar stock')]
h += [p('Arriba de Inventario, el aviso de <b>stock bajo</b> resume cuántos productos están agotados y cuántos están por debajo del mínimo. '
        '<b>Ver lista</b> los muestra en una tabla (agotados primero) que se puede filtrar por nombre.')]
h += [p('La pestaña <b>Revisar stock</b> compara las unidades de cada producto con la suma de su historial de movimientos y muestra:')]
h += [viñetas([
    '<b>Productos que no cuadran</b>: unidades hoy, unidades según el historial y la diferencia.',
    '<b>Ventas sin su salida en el historial</b>, si alguna quedó registrada sin descontar.',
    '<b>Posibles productos repetidos</b> (mismo nombre o código de barras). Si un producto está dos veces, la venta descuenta de uno y el otro '
    'sigue igual: parece que "a veces no descuenta". Deje uno solo.',
])]
h += [p('<b>Descargar respaldo y recalcular</b> primero descarga una copia de respaldo y luego deja cada producto con el número del historial. '
        'No toca ventas ni compras, y en Auditoría queda el número anterior de cada producto.')]

# ------------------------------------------------------------------ 11
h += [PageBreak(), h1('11. Reportes (administrador)')]
h += [p('En <b>Reportes</b> elija un turno para ver su reporte consolidado: total vendido, cantidad de ventas y anuladas, '
        'diferencia de arqueo, desglose por método de pago y por usuario, arqueo de caja y <b>todos los productos vendidos</b>.')]
h += [figura(C + '/u14-reportes.jpg', 'Figura 20. Reporte consolidado del turno.', alto_max=13.5 * cm)]
h += [h2('11.1 Ventas mensuales')]
h += [p('En la pestaña <b>Ventas mensuales</b> elija el mes. Verá el total vendido, la cantidad de ventas, el promedio por día con '
        'ventas, el ticket promedio, el mejor día, los gastos del mes y el resultado de <b>ventas menos gastos</b>. Debajo están el '
        'gráfico de ventas por día (pase el mouse por una barra para ver el detalle), las ventas por categoría y por método de '
        'pago, los gastos por tipo, el detalle por día y todos los productos vendidos en el mes. También se puede imprimir o '
        'guardar como PDF y <b>descargar en Excel</b>.')]
h += [tabla(['Hoja del Excel', 'Contenido'], [
    ['Categoría', 'Categoría y subcategoría, unidades vendidas, total y porcentaje del mes.'],
    ['Método', 'Efectivo, Nequi, QR y transferencia: número de pagos, valor y porcentaje.'],
    ['Día a día', 'Todos los días del mes: número de ventas, total vendido, gastos y ventas menos gastos, con totales.'],
    ['Detalle', 'Una fila por producto vendido: fecha, hora, venta, cajero, categoría, producto, código, cantidad, precio, subtotal y forma de pago. Tiene filtros.'],
], [3.5, 12.5])]
h += [figura(C + '/u14b-mensual.jpg', 'Figura 21. Reporte de ventas mensuales.', alto_max=14 * cm)]
h += [tabla(['Botón (reporte por turno)', 'Qué hace'], [
    ['Imprimir / Guardar PDF', 'Abre el reporte para imprimir o guardarlo como PDF (en el diálogo de impresión elija "Guardar como PDF").'],
    ['Exportar ventas (CSV)', 'Descarga todas las líneas de venta del turno para abrir en Excel.'],
    ['Enviar por WhatsApp', 'Envía el resumen del turno (con el enlace al detalle) al número configurado.'],
], [4.5, 11.5])]

# ------------------------------------------------------------------ 12
h += [PageBreak(), h1('12. Usuarios, auditoría y respaldo (administrador)')]
h += [h2('12.1 Usuarios')]
h += [viñetas([
    'Crear: nombre de usuario, contraseña y rol (Cajero o Administrador).',
    'Cambiar el rol o desactivar a alguien con el interruptor <b>Activo</b>. No puede desactivarse a sí mismo, y siempre debe quedar un administrador activo.',
    '<b>Cambiar contraseña</b> de cualquier usuario.',
])]
h += [h2('12.2 Auditoría')]
h += [p('Registro de acciones sensibles con fecha y usuario: cambios de precio, ajustes de inventario, anulaciones, aperturas, '
        'cierres y reaperturas de turno, cambios de usuarios y de configuración.')]
h += [h2('12.3 Respaldo y configuración')]
h += [viñetas([
    '<b>Descargar respaldo</b> al terminar cada día y guardarlo fuera del equipo (USB o Google Drive). Es la única forma de recuperar la información si se borra el navegador.',
    '<b>Restaurar respaldo</b> reemplaza todos los datos por los del archivo elegido.',
    'En <b>Configuración</b> se cambian el nombre del negocio, NIT, dirección, moneda, ancho del ticket, número de WhatsApp y mensaje del ticket.',
])]
h += [caja('Respaldo diario', 'Los datos viven en el navegador de la caja. Si alguien borra el historial del navegador, solo el '
           'respaldo permite recuperarlos. Detalles en el Manual de instalación, configuración y mantenimiento.', 'aviso')]
h += [h2('12.4 Soporte: errores y solicitudes al proveedor')]
h += [p('En el menú <b>Soporte</b> (cajero y administrador) se reporta un error, se pide una mejora o un reporte nuevo. '
        'Cada envío recibe un código, por ejemplo <b>S-K7Q-0003</b>, y se abre WhatsApp con el mensaje listo para el proveedor.')]
h += [viñetas([
    '<b>Mis solicitudes</b> muestra el estado: <i>Enviada</i>, <i>Lista en 2.x</i> (ya está hecha: actualice el POS) y <i>Publicada</i> (ya está en este equipo).',
    '<b>Errores detectados automáticamente</b> (administrador): si algo falla, el POS lo anota solo con la pantalla y la versión, y avisa al proveedor. '
    'Si aparece el aviso rojo "Ocurrió un error inesperado", toque <b>Avisar</b>.',
    '<b>Información técnica</b>: versión, navegador y configuración. Nunca se envían ventas, clientes ni contraseñas.',
])]
h += [h2('12.5 Ayudas en pantalla')]
h += [p('Los círculos verdes con <b>?</b> explican cada opción: pase el ratón por encima o tóquelos en el celular. '
        'Cuando llega una función nueva, aparece un globo con la etiqueta <b>NUEVO</b> la primera vez; pulse <b>Entendido</b> para cerrarlo. '
        'En la pantalla de Ventas no aparecen globos automáticos para no estorbar al cobrar.')]

# ------------------------------------------------------------------ 13
h += [PageBreak(), h1('13. Para el dueño: el cierre en WhatsApp')]
h += [p('Cada vez que se cierra la caja, el dueño recibe por WhatsApp un mensaje corto como este:')]
mensaje = open(C + '/mensaje.txt', encoding='utf-8').read()
import re as _re
mensaje = _re.sub(r'#cierre-\S+', '#cierre-…', mensaje)
lineas = [l.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') for l in mensaje.split('\n')]
lineas = [_re.sub(r'\*(.+?)\*', r'<b>\1</b>', l) for l in lineas]
h += [Paragraph('<br/>'.join(lineas), E['mono'])]
h += [p('Con solo leerlo sabe <b>cuánto se vendió</b>, cómo se pagó y si la caja cuadró. Al tocar <b>Ver detalle</b> se abre una '
        'página con el cierre completo: formas de pago, arqueo, ventas por cajero y todos los productos vendidos. No hace falta '
        'iniciar sesión, y funciona aunque la caja no tenga internet, porque los datos viajan dentro del enlace.')]
h += [figura(C + '/u17-cierre-movil.jpg', 'Figura 22. Detalle del cierre visto en el celular del dueño.', alto_max=11.5 * cm)]
h += [caja('Nota', 'El detalle es una foto del momento del cierre. Si después se reabre el turno o se anula una venta, se '
           'recibirá un cierre nuevo al volver a cerrar.', 'nota')]

# ------------------------------------------------------------------ 14
h += [PageBreak(), h1('14. Atajos y preguntas frecuentes')]
h += [h2('14.1 Atajos de teclado')]
h += [tabla(['Tecla', 'Acción'], [
    ['F2', 'Cobrar el ticket actual (en Ventas).'],
    ['Enter en el buscador', 'Agregar el producto del código escrito o escaneado.'],
    ['Enter en el cobro', 'Confirmar la venta cuando los pagos cuadran.'],
    ['Enter en Precios', 'Guardar el precio y pasar al siguiente producto.'],
    ['Esc', 'Cerrar la ventana de diálogo abierta.'],
], [5, 11])]
h += [h2('14.2 Preguntas frecuentes')]
faq = [
    ('No puedo vender: dice que no tengo turno abierto.', 'Cada usuario vende en su propio turno: abra el suyo en Turno de caja (sección 3).'),
    ('Pagué un pedido con plata de la caja.', 'Regístrelo en Turno de caja > Gastos y pedidos pagados (sección 3.2) para que el cierre cuadre.'),
    ('Escaneo un producto y no pasa nada.', 'Verifique que el cursor esté en el buscador. Si aparece "No se encontraron productos", el código no está registrado: el administrador lo puede asignar en Precios o crear el producto.'),
    ('El producto dice "Sin precio".', 'El administrador debe asignarle precio en Precios.'),
    ('Me equivoqué en una venta ya cobrada.', 'Anúlela en Historial de ventas indicando el motivo y vuelva a hacer la venta correcta.'),
    ('Un cliente quiere cambiar un producto.', 'Historial de ventas > Devolver / Cambiar (sección 5.1). Por norma no se devuelve dinero; solo un administrador puede autorizarlo.'),
    ('Cerré la caja antes de tiempo.', 'El administrador puede reabrir el último turno (sección 6.3).'),
    ('No salió el ticket.', 'Permita las ventanas emergentes del navegador y reimprímalo desde Historial de ventas.'),
    ('No se abrió WhatsApp al cerrar.', 'Use el botón "Enviar resumen por WhatsApp" del resumen de cierre, o el de Reportes.'),
    ('¿Puedo usar el sistema en otro computador?', 'Sí, restaurando un respaldo en ese equipo (lo hace el administrador). Cada navegador guarda sus propios datos.'),
]
h += [tabla(['Pregunta', 'Respuesta'], [[q, a] for q, a in faq], [6, 10])]

construir(SALIDA, 'Manual del Usuario', 'Guía de uso para cajeros, administradores y dueño', h)
print('ok', SALIDA)
