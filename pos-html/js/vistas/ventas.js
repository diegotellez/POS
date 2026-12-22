/* Punto de venta: búsqueda/escaneo, carrito y cobro. */
(function () {
  'use strict';

  var EPSILON = 0.01;
  // El ticket en curso se guarda en el navegador: sobrevive a cambios de
  // pantalla, a recargar la página y a cerrar sesión, hasta que se cobre o vacíe.
  var CLAVE_CARRITO = 'pos_html_carrito';
  var carrito = leerCarrito();
  var categoriasVenta = []; // categorías principales elegidas para buscar (vacío = todas)

  function leerCarrito() {
    try {
      var guardado = JSON.parse(window.localStorage.getItem(CLAVE_CARRITO) || '[]');
      return Array.isArray(guardado) ? guardado : [];
    } catch (e) {
      return [];
    }
  }

  function guardarCarrito() {
    try {
      if (carrito.length) window.localStorage.setItem(CLAVE_CARRITO, JSON.stringify(carrito));
      else window.localStorage.removeItem(CLAVE_CARRITO);
    } catch (e) {
      /* sin almacenamiento: el ticket vive solo mientras la pestaña esté abierta */
    }
  }

  function totalCarrito() {
    return U.redondear(carrito.reduce(function (a, i) { return a + i.precioUnitario * i.cantidad; }, 0));
  }

  function render(cont, usuario) {
    var esAdmin = usuario && usuario.rol === 'ADMINISTRADOR';
    var turno = POS.Turnos.actual();
    cont.innerHTML =
      '<div class="venta-layout">' +
      '<section class="tarjeta columna-productos">' +
      '<div class="cab-categorias"><span class="tenue pequeno">Categorías</span>' +
      '<button type="button" class="boton boton-texto pequeno" id="btn-todas-cat" hidden>Quitar filtro</button></div>' +
      '<div id="chips-categorias" class="chips" role="group" aria-label="Filtrar por categoría"></div>' +
      '<label class="campo campo-busqueda">' +
      '<span>Buscar o escanear producto</span>' +
      '<div class="con-icono">' + U.icono('buscar') +
      '<input id="busqueda" placeholder="Nombre, código de barras o código interno" autocomplete="off"></div>' +
      '</label>' +
      (!turno
        ? '<div class="aviso-inline">' + U.icono('alerta', 'alerta') +
          '<span>No tienes un turno de caja abierto. Cada usuario vende en su propio turno.</span>' +
          '<a class="boton boton-texto" href="#/turno">Abrir mi turno</a></div>'
        : '<p class="tenue pequeno">Tu ' + POS.Turnos.nombre(turno) + ' · abierto desde ' + U.esc(turno.fecha_hora_apertura) + '</p>') +
      (esAdmin ? '<button type="button" class="boton boton-texto enlace-nuevo" id="btn-nuevo-producto">' + U.icono('mas') + ' Agregar producto nuevo</button>' : '') +
      '<p id="resumen-busqueda" class="resumen-busqueda" aria-live="polite"></p>' +
      '<div id="resultados" class="lista-resultados"></div>' +
      '</section>' +
      '<section class="tarjeta columna-carrito">' +
      '<h2>Ticket</h2>' +
      '<div id="carrito" class="lista-carrito"></div>' +
      '<div class="total-carrito"><span>Total</span><span class="monto-total" id="total">' + U.dinero(0) + '</span></div>' +
      '<div class="acciones-carrito">' +
      '<button class="boton boton-secundario" id="btn-vaciar">Vaciar</button>' +
      '<button class="boton boton-primario boton-pill" id="btn-cobrar">' + U.icono('ok') + ' Cobrar <kbd>F2</kbd></button>' +
      '</div>' +
      (DB.config().cajonModo !== 'ninguno' ? '<button type="button" class="boton boton-texto btn-cajon" id="btn-cajon">Abrir cajón</button>' : '') +
      '</section>' +
      '</div>';

    var input = U.$('#busqueda', cont);
    var resultados = U.$('#resultados', cont);
    var listaActual = [];
    var chips = U.$('#chips-categorias', cont);

    // Todas las categorías (principales y subcategorías), en orden alfabético y a la
    // vista, sin scroll. Una categoría incluye sus subcategorías.
    var categorias = POS.Categorias.listar();
    var porId = {};
    categorias.forEach(function (c) { porId[c.id] = c; });
    function cadenaDe(id) {
      var ids = [];
      var c = porId[id];
      while (c && ids.indexOf(c.id) === -1) {
        ids.push(c.id);
        c = c.categoria_padre_id ? porId[c.categoria_padre_id] : null;
      }
      return ids;
    }
    var conteo = {};
    POS.Productos.listar({ soloActivos: true }).forEach(function (p) {
      if (p.categoria_id) cadenaDe(p.categoria_id).forEach(function (id) { conteo[id] = (conteo[id] || 0) + 1; });
    });
    // Se listan todas las categorías, también las que aún no tienen productos.
    var chipsCat = categorias.slice()
      .sort(function (a, b) { return a.nombre.localeCompare(b.nombre, 'es', { sensitivity: 'base' }); });
    categoriasVenta = categoriasVenta.filter(function (id) { return porId[id]; }).slice(0, 1);
    var btnTodas = U.$('#btn-todas-cat', cont);
    var resumen = U.$('#resumen-busqueda', cont);

    function elegida(id) { return categoriasVenta.indexOf(id) !== -1; }

    function pintarChips() {
      chips.innerHTML = '<button type="button" class="chip' + (!categoriasVenta.length ? ' activa' : '') + '" data-cat="0" aria-pressed="' + !categoriasVenta.length + '">Todas</button>' +
        chipsCat.map(function (c) {
          var on = elegida(c.id);
          return '<button type="button" class="chip' + (on ? ' activa' : '') + (conteo[c.id] ? '' : ' chip-vacia') + '" data-cat="' + c.id + '" aria-pressed="' + on + '">' +
            U.esc(c.nombre) + ' <span class="chip-n">' + (conteo[c.id] || 0) + '</span></button>';
        }).join('');
      btnTodas.hidden = !categoriasVenta.length;
    }
    // Una sola categoría a la vez: elegir otra reemplaza la anterior; tocar la elegida
    // (o "Todas") quita el filtro.
    chips.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('[data-cat]') : null;
      if (!b) return;
      var id = Number(b.getAttribute('data-cat'));
      if (!id) categoriasVenta = [];
      else if (elegida(id)) categoriasVenta = [];
      else categoriasVenta = [id];
      pintarChips();
      pintarResultados();
      input.focus();
    });
    btnTodas.addEventListener('click', function () {
      categoriasVenta = [];
      pintarChips();
      pintarResultados();
      input.focus();
    });

    function enCategoria(p) {
      if (!categoriasVenta.length) return true;
      return !!p.categoria_id && cadenaDe(p.categoria_id).some(elegida);
    }

    function nombresElegidas() {
      return chipsCat.filter(function (c) { return elegida(c.id); }).map(function (c) { return c.nombre; });
    }

    function pintarResumen(termino, n, recortado) {
      var donde = categoriasVenta.length
        ? 'en <strong>' + U.esc(nombresElegidas().join(', ')) + '</strong>'
        : 'en <strong>todas las categorías</strong>';
      var cuantos = n + (recortado ? '+' : '') + ' producto' + (n === 1 ? '' : 's');
      resumen.innerHTML = termino
        ? cuantos + ' para "' + U.esc(termino) + '" ' + donde
        : (categoriasVenta.length ? cuantos + ' ' + donde : 'Productos con precio ' + donde + ' · escribe para buscar');
    }

    function pintarResultados() {
      var termino = input.value.trim();
      var hayCat = categoriasVenta.length > 0;
      var tope = hayCat ? 200 : 60;
      var todos;
      if (termino) {
        // La búsqueda se hace solo en la categoría elegida; sin ninguna, en todas.
        todos = POS.Productos.buscar(termino).filter(enCategoria);
      } else {
        // Sin texto: con una categoría elegida se ve todo lo que tiene (primero lo que
        // tiene precio); sin categoría, los productos con precio para vender con clics.
        todos = POS.Productos.listar({ soloActivos: true })
          .filter(function (p) { return enCategoria(p) && (hayCat || p.precio_venta > 0); })
          .sort(function (a, b) { return (b.precio_venta > 0) - (a.precio_venta > 0); });
      }
      listaActual = todos.slice(0, tope);
      pintarResumen(termino, listaActual.length, todos.length > tope);
      if (!listaActual.length) {
        if (termino && hayCat && POS.Productos.buscar(termino).length) {
          resultados.innerHTML = '<div class="vacio"><p class="tenue">No hay "' + U.esc(termino) + '" en ' + U.esc(nombresElegidas()[0] || 'la categoría') + '.</p>' +
            '<button type="button" class="boton boton-secundario" id="btn-buscar-todas">Buscar en todas las categorías</button></div>';
          U.$('#btn-buscar-todas', resultados).addEventListener('click', function () {
            categoriasVenta = [];
            pintarChips();
            pintarResultados();
            input.focus();
          });
          return;
        }
        resultados.innerHTML = '<div class="vacio"><p class="tenue">No se encontraron productos' + (termino ? ' para "' + U.esc(termino) + '"' : '') + '.</p>' +
          (termino && esAdmin
            ? '<button type="button" class="boton boton-secundario" id="btn-crear-buscado">' + U.icono('mas') + ' Agregar "' + U.esc(termino) + '" como producto nuevo</button>'
            : termino ? '<p class="tenue pequeno">Pide a un administrador que lo cree.</p>' : '') +
          '</div>';
        var btnCrear = U.$('#btn-crear-buscado', resultados);
        if (btnCrear) btnCrear.addEventListener('click', function () { nuevoProducto(termino); });
        return;
      }
      resultados.innerHTML = listaActual.map(function (p, i) {
        var bajo = POS.Productos.stockBajo(p);
        return '<button type="button" class="item-producto" data-i="' + i + '">' +
          '<span class="item-info">' + (p.categoria_nombre ? '<span class="cat-item">' + U.esc(p.categoria_nombre) + '</span>' : '') +
          '<strong>' + U.esc(p.nombre) + '</strong>' +
          '<small class="tenue">' + U.esc(p.codigo_barras || p.codigo_interno) + ' · ' +
          '<span class="' + (bajo ? 'alerta' : '') + '">' + (p.stock <= 0 && !DB.config().permitirVentaSinStock ? 'AGOTADO' : 'Stock: ' + p.stock) + '</span></small></span>' +
          (p.precio_venta > 0
            ? '<span class="precio">' + U.dinero(p.precio_venta) + '</span>'
            : '<span class="sin-precio">Sin precio</span>') + '</button>';
      }).join('');
    }

    function pintarCarrito() {
      var lista = U.$('#carrito', cont);
      if (!carrito.length) {
        lista.innerHTML = '<p class="tenue vacio">Agrega productos para iniciar la venta.</p>';
      } else {
        lista.innerHTML = carrito.map(function (item, i) {
          var excede = item.cantidad > item.stockDisponible;
          return '<div class="item-carrito">' +
            '<div class="item-info"><div>' + U.esc(item.nombre) + '</div>' +
            '<small class="tenue">' + U.dinero(item.precioUnitario) + ' c/u' +
            (excede ? ' · <span class="alerta">stock disponible: ' + item.stockDisponible + '</span>' : '') + '</small></div>' +
            '<div class="controles-cantidad">' +
            '<button class="boton-icono" data-accion="menos" data-i="' + i + '" aria-label="Restar">' + U.icono('menos') + '</button>' +
            '<input class="cantidad" type="number" min="1" step="1" value="' + item.cantidad + '" data-i="' + i + '" aria-label="Cantidad">' +
            '<button class="boton-icono" data-accion="mas" data-i="' + i + '" aria-label="Sumar">' + U.icono('mas') + '</button>' +
            '</div>' +
            '<div class="subtotal">' + U.dinero(item.precioUnitario * item.cantidad) + '</div>' +
            '<button class="boton-icono" data-accion="quitar" data-i="' + i + '" aria-label="Quitar">' + U.icono('borrar') + '</button>' +
            '</div>';
        }).join('');
      }
      guardarCarrito();
      U.$('#total', cont).textContent = U.dinero(totalCarrito());
      U.$('#btn-cobrar', cont).disabled = !carrito.length;
    }

    // Sin permiso de vender sin stock, no se deja pasar de lo disponible.
    function puedeLlevar(productoId, cantidad) {
      if (DB.config().permitirVentaSinStock) return true;
      var prod = POS.Productos.obtener(productoId);
      var stock = prod ? prod.stock : 0;
      if (cantidad <= stock) return true;
      U.aviso(stock > 0 ? 'Solo hay ' + stock + ' unidad(es) de "' + prod.nombre + '" en stock.' :
        '"' + (prod ? prod.nombre : 'Producto') + '" está agotado (stock 0). No se puede vender hasta registrar la compra.', 'error', 5000);
      return false;
    }

    function agregar(p) {
      if (!(p.precio_venta > 0)) {
        U.aviso('"' + p.nombre + '" no tiene precio. Un administrador debe asignarlo en Precios.', 'error', 5000);
        input.focus();
        return;
      }
      var existente = carrito.filter(function (i) { return i.productoId === p.id; })[0];
      if (!puedeLlevar(p.id, (existente ? existente.cantidad : 0) + 1)) { input.focus(); return; }
      if (existente) existente.cantidad += 1;
      else carrito.push({ productoId: p.id, nombre: p.nombre, precioUnitario: p.precio_venta, cantidad: 1, stockDisponible: p.stock });
      pintarCarrito();
      input.focus();
    }

    // Crea un producto sin salir de la venta (el ticket en curso no se toca) y lo agrega.
    function nuevoProducto(texto) {
      texto = String(texto || '').trim();
      var esCodigo = /^\d{6,}$/.test(texto);
      FormularioProducto(null, function (p) {
        input.value = '';
        pintarResultados();
        if (p.precio_venta > 0) agregar(p);
        else U.aviso('"' + p.nombre + '" se creó sin precio; asígnalo para poder venderlo.', 'alerta', 5000);
      }, { nombre: esCodigo ? '' : texto, codigoBarras: esCodigo ? texto : '' });
    }
    var btnNuevo = U.$('#btn-nuevo-producto', cont);
    if (btnNuevo) btnNuevo.addEventListener('click', function () { nuevoProducto(input.value); });

    input.addEventListener('input', pintarResultados);

    // El lector de código de barras USB emula teclado: escribe el código y
    // termina con "Enter". Si coincide con un código exacto se agrega directo.
    input.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter' && e.keyCode !== 13) return;
      e.preventDefault();
      var codigo = input.value.trim();
      if (!codigo) return;
      var p = POS.Productos.obtenerPorCodigo(codigo);
      if (!p && listaActual.length === 1) p = listaActual[0];
      if (p) {
        agregar(p);
        input.value = '';
        pintarResultados();
      } else {
        U.aviso('No hay un producto con el código "' + codigo + '"', 'error');
        pintarResultados();
        input.select();
      }
    });

    resultados.addEventListener('click', function (e) {
      var btn = e.target.closest ? e.target.closest('[data-i]') : null;
      if (btn) agregar(listaActual[Number(btn.getAttribute('data-i'))]);
    });

    U.$('#carrito', cont).addEventListener('click', function (e) {
      var btn = e.target.closest ? e.target.closest('[data-accion]') : null;
      if (!btn) return;
      var i = Number(btn.getAttribute('data-i'));
      var accion = btn.getAttribute('data-accion');
      if (accion === 'mas' && puedeLlevar(carrito[i].productoId, carrito[i].cantidad + 1)) carrito[i].cantidad += 1;
      else if (accion === 'menos') carrito[i].cantidad = Math.max(1, carrito[i].cantidad - 1);
      else if (accion === 'quitar') carrito.splice(i, 1);
      pintarCarrito();
    });

    U.$('#carrito', cont).addEventListener('change', function (e) {
      if (!e.target.classList.contains('cantidad')) return;
      var i = Number(e.target.getAttribute('data-i'));
      var n = Math.floor(Number(e.target.value));
      n = n > 0 ? n : 1;
      if (!puedeLlevar(carrito[i].productoId, n)) {
        var disp = POS.Productos.obtener(carrito[i].productoId);
        n = Math.max(1, disp ? Math.min(n, disp.stock) : 1);
      }
      carrito[i].cantidad = n;
      pintarCarrito();
    });

    var btnCajon = U.$('#btn-cajon', cont);
    if (btnCajon) btnCajon.addEventListener('click', function () {
      U.confirmar('¿Abrir el cajón sin una venta? Queda registrado en Auditoría.', function () { Cajon.abrirManual(); }, 'Abrir cajón');
    });

    U.$('#btn-vaciar', cont).addEventListener('click', function () {
      if (!carrito.length) return;
      U.confirmar('¿Vaciar el ticket actual?', function () {
        carrito = [];
        pintarCarrito();
      }, 'Vaciar');
    });

    function cobrar() {
      if (!carrito.length) return;
      var t = POS.Turnos.actual();
      if (!t) {
        U.aviso('No tienes un turno de caja abierto. Abre tu turno antes de vender.', 'error', 4000);
        return;
      }
      abrirDialogoPago(t, totalCarrito(), function () {
        pintarCarrito();
        pintarResultados();
        input.focus();
      });
    }
    U.$('#btn-cobrar', cont).addEventListener('click', cobrar);

    function onTecla(e) {
      if ((e.key === 'F2' || e.keyCode === 113) && !document.querySelector('.modal-fondo')) {
        e.preventDefault();
        cobrar();
      }
    }
    document.addEventListener('keydown', onTecla);
    App.alSalir(function () { document.removeEventListener('keydown', onTecla); });

    // Otra ventana vendió o ajustó unidades: se actualizan el stock de la lista y el del ticket.
    App.alCambiarDatos(function () {
      carrito.forEach(function (item) {
        var p = POS.Productos.obtener(item.productoId);
        if (p) item.stockDisponible = p.stock;
      });
      pintarResultados();
      pintarCarrito();
    });

    pintarChips();
    pintarResultados();
    pintarCarrito();
    input.focus();
  }

  function abrirDialogoPago(turno, total, alTerminar) {
    var pagos = [{ metodoPago: 'EFECTIVO', monto: total }];
    var recibido = '';

    function totalPagado() {
      return U.redondear(pagos.reduce(function (a, p) { return a + U.numero(p.monto); }, 0));
    }

    var cuerpo =
      '<p class="total-venta">Total a pagar: <strong>' + U.dinero(total) + '</strong></p>' +
      '<div id="pagos"></div>' +
      '<button type="button" class="boton boton-texto" id="btn-otro-pago">' + U.icono('mas') + ' Agregar otro método de pago</button>' +
      '<p id="estado-pago"></p>' +
      '<div class="cambio" id="bloque-cambio">' +
      '<label class="campo"><span>Efectivo recibido (para calcular cambio)</span><input type="number" min="0" step="any" id="recibido"></label>' +
      '<p id="cambio" class="tenue"></p></div>' +
      '<details class="cliente"><summary>Datos del cliente (opcional)</summary>' +
      '<div class="fila-doble">' +
      '<label class="campo"><span>Nombre</span><input id="cliente-nombre"></label>' +
      '<label class="campo"><span>Documento</span><input id="cliente-doc"></label>' +
      '</div></details>';

    U.modal({
      titulo: 'Registrar pago',
      cuerpo: cuerpo,
      botones: [
        { texto: 'Cancelar', clase: 'boton-secundario' },
        {
          texto: 'Confirmar venta',
          clase: 'boton-primario',
          accion: function (cerrar, raiz) {
            if (Math.abs(total - totalPagado()) > EPSILON) {
              U.aviso('Los pagos no cuadran con el total.', 'error');
              return;
            }
            var resultado = POS.Ventas.crear({
              turnoCajaId: turno.id,
              items: carrito.map(function (i) { return { productoId: i.productoId, cantidad: i.cantidad }; }),
              pagos: pagos.filter(function (p) { return U.numero(p.monto) > 0; }).map(function (p) {
                return { metodoPago: p.metodoPago, monto: U.numero(p.monto) };
              }),
              cliente: { nombre: U.$('#cliente-nombre', raiz).value, documento: U.$('#cliente-doc', raiz).value }
            });
            // Lo primero, en el mismo clic de "Confirmar venta": si hubo efectivo, abrir el cajón
            // (directo, o imprimiendo el ticket para que la impresora lo abra).
            var conEfectivo = resultado.venta.pagos.some(function (p) { return p.metodo_pago === 'EFECTIVO' && p.monto > 0; });
            var impreso = conEfectivo && Cajon.porEfectivo(function () {
              U.imprimirHTML(POS.Documentos.ticketHTML(resultado.venta), 380);
            });
            cerrar();
            carrito = [];
            U.aviso('Venta #' + resultado.venta.id + ' registrada', 'ok');
            if (resultado.alertasStock.length) {
              U.aviso('Stock bajo: ' + resultado.alertasStock.map(function (a) {
                return a.nombre + (a.agotado ? ' (agotado)' : ' (' + a.stock + ')');
              }).join(', '), 'alerta', 7000);
            }
            if (!impreso) ofrecerTicket(resultado.venta);
            alTerminar();
          }
        }
      ],
      alAbrir: function (raiz) {
        var cont = U.$('#pagos', raiz);
        var btnConfirmar = U.$('.boton-primario', raiz);

        function actualizarEstado() {
          var diferencia = U.redondear(total - totalPagado());
          var cuadra = Math.abs(diferencia) <= EPSILON;
          var estado = U.$('#estado-pago', raiz);
          estado.className = cuadra ? 'ok' : 'alerta';
          estado.textContent = cuadra ? 'Los pagos cuadran con el total.' : 'Diferencia: ' + U.dinero(diferencia);
          btnConfirmar.disabled = !cuadra;

          var efectivo = pagos.filter(function (p) { return p.metodoPago === 'EFECTIVO'; })
            .reduce(function (a, p) { return a + U.numero(p.monto); }, 0);
          U.$('#bloque-cambio', raiz).style.display = efectivo > 0 ? '' : 'none';
          var rec = U.numero(recibido);
          U.$('#cambio', raiz).innerHTML = recibido === ''
            ? ''
            : rec >= efectivo
              ? 'Cambio a devolver: <strong>' + U.dinero(rec - efectivo) + '</strong>'
              : '<span class="alerta">Faltan ' + U.dinero(efectivo - rec) + ' en efectivo</span>';
        }

        function pintar() {
          cont.innerHTML = pagos.map(function (p, i) {
            return '<div class="fila-pago">' +
              '<label class="campo"><span>Método</span><select data-i="' + i + '" data-campo="metodo">' +
              POS.Ventas.METODOS_PAGO.map(function (m) {
                return '<option value="' + m + '"' + (m === p.metodoPago ? ' selected' : '') + '>' + POS.Ventas.nombreMetodo(m) + '</option>';
              }).join('') + '</select></label>' +
              '<label class="campo"><span>Monto</span><input type="number" min="0" step="any" data-i="' + i + '" data-campo="monto" value="' + p.monto + '"></label>' +
              (pagos.length > 1 ? '<button type="button" class="boton-icono" data-quitar="' + i + '" aria-label="Quitar pago">' + U.icono('cerrar') + '</button>' : '') +
              '</div>';
          }).join('');
          actualizarEstado();
        }

        cont.addEventListener('input', function (e) {
          var i = e.target.getAttribute('data-i');
          if (i === null) return;
          if (e.target.getAttribute('data-campo') === 'monto') pagos[i].monto = e.target.value;
          else pagos[i].metodoPago = e.target.value;
          actualizarEstado();
        });
        cont.addEventListener('change', function (e) {
          var i = e.target.getAttribute('data-i');
          if (i !== null && e.target.getAttribute('data-campo') === 'metodo') {
            pagos[i].metodoPago = e.target.value;
            actualizarEstado();
          }
        });
        cont.addEventListener('click', function (e) {
          var btn = e.target.closest ? e.target.closest('[data-quitar]') : null;
          if (!btn) return;
          pagos.splice(Number(btn.getAttribute('data-quitar')), 1);
          pintar();
        });
        U.$('#btn-otro-pago', raiz).addEventListener('click', function () {
          pagos.push({ metodoPago: 'NEQUI', monto: Math.max(U.redondear(total - totalPagado()), 0) });
          pintar();
        });
        U.$('#recibido', raiz).addEventListener('input', function (e) {
          recibido = e.target.value;
          actualizarEstado();
        });
        raiz.addEventListener('keydown', function (e) {
          if ((e.key === 'Enter' || e.keyCode === 13) && e.target.tagName === 'INPUT' && !btnConfirmar.disabled) {
            e.preventDefault();
            btnConfirmar.click();
          }
        });
        pintar();
      }
    });
  }

  function ofrecerTicket(venta) {
    U.modal({
      titulo: 'Venta #' + venta.id + ' registrada',
      cuerpo: '<p>Total: <strong>' + U.dinero(venta.total) + '</strong></p><p class="tenue">¿Deseas imprimir el comprobante?</p>',
      botones: [
        { texto: 'No imprimir', clase: 'boton-secundario' },
        {
          texto: 'Imprimir ticket',
          clase: 'boton-primario',
          accion: function (cerrar) {
            cerrar();
            U.imprimirHTML(POS.Documentos.ticketHTML(venta), 380);
          }
        }
      ]
    });
  }

  App.registrar('ventas', { titulo: 'Ventas', icono: 'venta', render: render });
})();
