/* Entradas de mercancía, ajustes manuales e historial de movimientos. */
(function () {
  'use strict';

  var pestana = 'entrada';
  var verBajo = false; // lista de stock bajo desplegada
  var TIPOS = {
    ENTRADA: 'Entrada',
    SALIDA_POR_VENTA: 'Venta',
    AJUSTE_ANULACION: 'Anulación',
    AJUSTE_MANUAL: 'Ajuste manual',
    DEVOLUCION_CAMBIO: 'Devolución por cambio',
    SALIDA_POR_CAMBIO: 'Salida por cambio'
  };

  function opcionesProductos() {
    return '<option value="">Selecciona un producto…</option>' + POS.Productos.listar({ soloActivos: true }).map(function (p) {
      return '<option value="' + p.id + '">' + U.esc(p.nombre) + ' (stock: ' + p.stock + ')</option>';
    }).join('');
  }

  function render(cont) {
    var bajo = POS.Productos.listarStockBajo();
    cont.innerHTML =
      '<section class="tarjeta">' +
      '<h2>Inventario</h2>' +
      avisoStockBajo(bajo) +
      '<div class="pestanas" role="tablist">' +
      '<button role="tab" data-p="entrada">Entrada rápida</button>' +
      '<button role="tab" data-p="ajuste">Ajuste manual</button>' +
      '<button role="tab" data-p="movimientos">Historial de movimientos</button>' +
      '<button role="tab" data-p="revisar"' + U.ayuda.attr('Compara las unidades de cada producto con su historial de ventas, compras y ajustes, y corrige las que no cuadran.', 'Revisar stock', 'inventario-revisar') + '>Revisar stock</button>' +
      '</div>' +
      '<div id="panel"></div>' +
      '</section>';

    var panel = U.$('#panel', cont);
    activarStockBajo(cont, bajo);

    function pintar() {
      U.$$('[data-p]', cont).forEach(function (b) {
        b.className = b.getAttribute('data-p') === pestana ? 'activa' : '';
        b.setAttribute('aria-selected', b.getAttribute('data-p') === pestana ? 'true' : 'false');
      });

      if (pestana === 'entrada') {
        panel.innerHTML =
          '<p class="tenue pequeno">Para una factura de proveedor completa use <a href="#/compras">Compras &gt; Cargar factura</a>: carga todas las líneas, bonificaciones, costos y vencimientos de una vez.</p>' +
          '<form class="form-inventario" id="form-entrada">' +
          '<label class="campo"><span>Producto</span><select name="productoId" required>' + opcionesProductos() + '</select>' +
          '<button type="button" class="boton boton-texto enlace-nuevo" id="btn-nuevo-compra">' + U.icono('mas') + ' Nuevo producto</button></label>' +
          '<label class="campo"><span>Cantidad a ingresar</span><input name="cantidad" type="number" min="1" step="any" required></label>' +
          '<label class="campo"><span>Referencia (opcional)</span><input name="referencia" placeholder="Ej. compra proveedor X"></label>' +
          '<button class="boton boton-primario" type="submit">Registrar entrada</button>' +
          '</form>';
        var fe = U.$('#form-entrada', panel);
        // El producto que llegó en la compra no existe: se crea aquí mismo y queda seleccionado.
        U.$('#btn-nuevo-compra', panel).addEventListener('click', function () {
          FormularioProducto(null, function (nuevo) {
            fe.productoId.innerHTML = opcionesProductos();
            fe.productoId.value = String(nuevo.id);
            fe.cantidad.focus();
          }, { sinStock: true });
        });
        fe.addEventListener('submit', function (e) {
          e.preventDefault();
          try {
            var p = POS.Inventario.registrarEntrada(U.leerForm(fe));
            U.aviso('Entrada registrada. Nuevo stock de ' + p.nombre + ': ' + p.stock, 'ok');
            render(cont);
          } catch (err) {
            U.error(err);
          }
        });
      } else if (pestana === 'ajuste') {
        panel.innerHTML =
          '<form class="form-inventario" id="form-ajuste">' +
          '<label class="campo"><span>Producto</span><select name="productoId" required>' + opcionesProductos() + '</select></label>' +
          '<label class="campo"><span>Nuevo stock</span><input name="nuevoStock" type="number" step="any" required></label>' +
          '<label class="campo"><span>Motivo del ajuste</span><input name="motivo" placeholder="Ej. conteo físico, merma"></label>' +
          '<button class="boton boton-primario" type="submit">Ajustar stock</button>' +
          '</form>';
        var fa = U.$('#form-ajuste', panel);
        fa.productoId.addEventListener('change', function () {
          var p = fa.productoId.value ? POS.Productos.obtener(fa.productoId.value) : null;
          if (p) fa.nuevoStock.value = p.stock;
          fa.setAttribute('data-base', p ? p.stock : '');
        });
        fa.addEventListener('submit', function (e) {
          e.preventDefault();
          try {
            var datos = U.leerForm(fa);
            datos.stockEsperado = fa.getAttribute('data-base');
            var p = POS.Inventario.ajustarManual(datos);
            U.aviso('Stock de ' + p.nombre + ' ajustado a ' + p.stock, 'ok');
            render(cont);
          } catch (err) {
            // Si cambió mientras tanto, queda como referencia el número real para el siguiente intento.
            var actual = fa.productoId.value ? POS.Productos.obtener(fa.productoId.value) : null;
            if (actual) fa.setAttribute('data-base', actual.stock);
            U.aviso(err.message, 'error', 9000);
          }
        });
      } else if (pestana === 'revisar') {
        pintarRevision(panel, cont);
      } else {
        var movs = POS.Inventario.listarMovimientos();
        panel.innerHTML =
          '<div class="tabla-contenedor"><table class="tabla"><thead><tr>' +
          '<th>Fecha</th><th>Producto</th><th>Tipo</th><th class="num">Cantidad</th><th>Referencia</th>' +
          '</tr></thead><tbody>' +
          (movs.length
            ? movs.map(function (m) {
              return '<tr><td>' + U.esc(m.fecha_hora) + '</td><td>' + U.esc(m.producto_nombre) + '</td>' +
                '<td>' + U.esc(TIPOS[m.tipo] || m.tipo) + '</td>' +
                '<td class="num ' + (m.cantidad < 0 ? 'alerta' : 'ok') + '">' + (m.cantidad > 0 ? '+' : '') + m.cantidad + '</td>' +
                '<td>' + U.esc(m.referencia || '') + '</td></tr>';
            }).join('')
            : '<tr><td colspan="5" class="tenue vacio">Sin movimientos.</td></tr>') +
          '</tbody></table></div>' +
          (movs.length >= 500 ? '<p class="tenue pequeno">Se muestran los 500 movimientos más recientes.</p>' : '');
      }
    }

    U.$$('[data-p]', cont).forEach(function (b) {
      b.addEventListener('click', function () {
        pestana = b.getAttribute('data-p');
        pintar();
      });
    });
    // Otra ventana vendió o ajustó unidades: se actualiza el historial o el stock que
    // muestran las listas de productos, sin borrar lo que se está escribiendo.
    App.alCambiarDatos(function () {
      if (pestana === 'movimientos' || pestana === 'revisar') { pintar(); return; }
      U.$$('select[name=productoId]', panel).forEach(function (sel) {
        var elegido = sel.value;
        sel.innerHTML = opcionesProductos();
        sel.value = elegido;
      });
    });

    pintar();
  }

  // Aviso compacto: cuántos productos están agotados y cuántos bajo el mínimo. La lista
  // completa se despliega ordenada (agotados primero) y se puede filtrar.
  function avisoStockBajo(bajo) {
    if (!bajo.length) return '';
    var agotados = bajo.filter(function (p) { return p.stock <= 0; }).length;
    var partes = [];
    if (agotados) partes.push('<strong>' + agotados + '</strong> agotado' + (agotados === 1 ? '' : 's'));
    if (bajo.length - agotados) partes.push('<strong>' + (bajo.length - agotados) + '</strong> por debajo del mínimo');
    return '<div class="aviso-inline stock-bajo">' + U.icono('alerta', 'alerta') +
      '<span>Stock bajo en ' + bajo.length + ' producto' + (bajo.length === 1 ? '' : 's') + ': ' + partes.join(' · ') + '</span>' +
      '<button type="button" class="boton boton-texto" id="btn-ver-bajo" aria-expanded="' + verBajo + '">' + (verBajo ? 'Ocultar lista' : 'Ver lista') + '</button>' +
      '</div>' +
      '<div id="lista-bajo" class="lista-bajo"' + (verBajo ? '' : ' hidden') + '></div>';
  }

  function activarStockBajo(cont, bajo) {
    var btn = U.$('#btn-ver-bajo', cont);
    if (!btn) return;
    var caja = U.$('#lista-bajo', cont);
    var orden = bajo.slice().sort(function (a, b) {
      var aa = a.stock <= 0 ? 0 : 1, bb = b.stock <= 0 ? 0 : 1;
      return aa - bb || a.nombre.localeCompare(b.nombre, 'es', { sensitivity: 'base' });
    });
    function pintarLista() {
      caja.innerHTML =
        '<div class="con-icono">' + U.icono('buscar') + '<input id="filtro-bajo" placeholder="Filtrar por nombre" autocomplete="off"></div>' +
        '<div class="tabla-contenedor lista-bajo-tabla"><table class="tabla"><thead><tr>' +
        '<th>Producto</th><th class="num">Disponibles</th><th class="num">Mínimo</th><th>Estado</th>' +
        '</tr></thead><tbody id="filas-bajo"></tbody></table></div>';
      var filtro = U.$('#filtro-bajo', caja);
      function filas() {
        var t = filtro.value.trim().toLowerCase();
        var lista = orden.filter(function (p) { return !t || p.nombre.toLowerCase().indexOf(t) !== -1; });
        U.$('#filas-bajo', caja).innerHTML = lista.length
          ? lista.map(function (p) {
            var agotado = p.stock <= 0;
            return '<tr><td>' + U.esc(p.nombre) + '</td><td class="num">' + p.stock + '</td><td class="num">' + p.stock_minimo + '</td>' +
              '<td><span class="etiqueta' + (agotado ? ' etiqueta-alerta' : ' etiqueta-bajo') + '">' + (agotado ? 'Agotado' : 'Bajo') + '</span></td></tr>';
          }).join('')
          : '<tr><td colspan="4" class="tenue vacio">Ningún producto coincide.</td></tr>';
      }
      filtro.addEventListener('input', filas);
      filas();
    }
    if (verBajo) pintarLista();
    btn.addEventListener('click', function () {
      verBajo = !verBajo;
      caja.hidden = !verBajo;
      btn.textContent = verBajo ? 'Ocultar lista' : 'Ver lista';
      btn.setAttribute('aria-expanded', String(verBajo));
      if (verBajo) { pintarLista(); U.$('#filtro-bajo', caja).focus(); }
    });
  }

  function pintarRevision(panel, cont) {
    var r = POS.Inventario.revisar();
    var dif = r.diferencias;
    var todoBien = !dif.length && !r.ventasSinDescuento.length;
    panel.innerHTML =
      '<p class="tenue">Cada venta, compra, ajuste, cambio o anulación queda en el historial de movimientos. ' +
      'Aquí se comparan las unidades de cada producto con la suma de su historial (' + r.productos + ' productos, ' + r.movimientos + ' movimientos, ' + r.ventas + ' ventas).</p>' +
      (todoBien
        ? '<div class="aviso-inline aviso-bien">' + U.icono('ok', 'ok') + '<span>Todo cuadra: las unidades de todos los productos coinciden con su historial y todas las ventas descontaron sus productos.</span></div>'
        : '') +
      (dif.length
        ? '<h3>' + dif.length + ' producto' + (dif.length === 1 ? '' : 's') + ' no cuadra' + (dif.length === 1 ? '' : 'n') + ' con su historial</h3>' +
          '<div class="tabla-contenedor"><table class="tabla"><thead><tr><th>Producto</th><th class="num">Unidades hoy</th><th class="num">Según historial</th><th class="num">Diferencia</th></tr></thead><tbody>' +
          dif.map(function (d) {
            return '<tr><td>' + U.esc(d.nombre) + (d.activo ? '' : ' <span class="tenue pequeno">(inactivo)</span>') + '</td><td class="num">' + d.stock + '</td>' +
              '<td class="num"><strong>' + d.segunMovimientos + '</strong></td><td class="num alerta">' + (d.diferencia > 0 ? '+' : '') + d.diferencia + '</td></tr>';
          }).join('') +
          '</tbody></table></div>' +
          ''
        : '') +
      (r.ventasSinDescuento.length
        ? '<h3>Ventas sin su salida en el historial (' + r.ventasSinDescuento.length + ')</h3>' +
          '<ul>' + r.ventasSinDescuento.map(function (v) {
            return '<li>' + U.esc(v.referencia) + ' · ' + U.esc(v.fecha) + ': ' + U.esc(v.faltan.map(function (f) { return f.nombre + ' (' + (-f.cantidad) + ')'; }).join(', ')) + '</li>';
          }).join('') + '</ul>' +
          '<p class="tenue pequeno">La venta quedó registrada pero falta su salida en el historial. Ya se tuvo en cuenta en "Según historial"; al recalcular se registra la salida.</p>'
        : '') +
      (!todoBien
        ? '<p class="tenue pequeno revision-pie">Recalcular deja cada producto con el número "Según historial". Antes se descarga una copia de respaldo y en Auditoría queda el número anterior de cada producto. ' +
          'No se tocan ventas ni compras.</p>' +
          '<button type="button" class="boton boton-primario" id="btn-recalcular">Descargar respaldo y recalcular</button>'
        : '') +
      (r.duplicados.length
        ? '<h3>Posibles productos repetidos (' + r.duplicados.length + ')</h3>' +
          '<p class="tenue pequeno">Si un producto está dos veces, una venta descuenta de uno y el otro sigue igual: parece que "a veces no descuenta". ' +
          'Deje uno solo: pase las unidades con "Ajuste manual" y desactive o elimine el otro en Productos.</p>' +
          '<div class="tabla-contenedor"><table class="tabla"><thead><tr><th>Motivo</th><th>Productos (código · unidades)</th></tr></thead><tbody>' +
          r.duplicados.map(function (g) {
            return '<tr><td>' + U.esc(g.motivo) + '</td><td>' + g.productos.map(function (p) {
              return U.esc(p.nombre) + ' <span class="tenue pequeno">(' + U.esc(p.codigo || 's/c') + ' · ' + p.stock + ')</span>';
            }).join('<br>') + '</td></tr>';
          }).join('') +
          '</tbody></table></div>'
        : '');

    var btn = U.$('#btn-recalcular', panel);
    if (btn) {
      btn.addEventListener('click', function () {
        U.confirmar('Se descargará una copia de respaldo y luego se corregirán las unidades de ' + dif.length + ' producto(s) según su historial' +
          (r.ventasSinDescuento.length ? ' y se registrará la salida de ' + r.ventasSinDescuento.length + ' venta(s)' : '') + '. ¿Continuar?', function () {
          try {
            U.descargar('respaldo-antes-de-recalcular-' + U.marcaArchivo() + '.json', DB.exportar(), 'application/json');
            POS.Inventario.recalcular();
            U.aviso('Inventario corregido: ' + dif.length + ' producto(s) ajustado(s). El detalle quedó en Auditoría.', 'ok', 6000);
            render(cont);
          } catch (err) {
            U.error(err);
          }
        }, 'Descargar y recalcular');
      });
    }
  }

  App.registrar('inventario', { titulo: 'Inventario', icono: 'bodega', soloAdmin: true, render: render });
})();
