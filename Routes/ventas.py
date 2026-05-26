from flask import Blueprint, render_template, request, redirect, url_for, flash
from Model.venta_model import *

ventas_bp = Blueprint('ventas', __name__)

# 🔹 LISTAR
@ventas_bp.route('/ventas')
def ventas():
    ventas = obtener_ventas()
    clientes = obtener_clientes()
    productos = obtener_productos()

    return render_template('ventas.html',
                           ventas=ventas,
                           clientes=clientes,
                           productos=productos)


# 🔹 GUARDAR
@ventas_bp.route('/guardar_venta', methods=['POST'])
def guardar():
    cliente_id = request.form['cliente_id']
    producto_id = request.form['producto_id']
    cantidad = int(request.form['cantidad'])

    ok = guardar_venta(cliente_id, producto_id, cantidad)

    if ok:
        flash("Venta realizada correctamente", "success")
    else:
        flash("Stock insuficiente", "danger")

    return redirect(url_for('ventas.ventas'))