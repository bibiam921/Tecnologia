from flask import Blueprint, render_template, request, redirect, url_for, flash
from Model.cliente_model import *

clientes_bp = Blueprint('clientes', __name__)

@clientes_bp.route('/clientes')
def clientes():
    datos = obtener_clientes()
    return render_template('clientes.html', clientes=datos)


@clientes_bp.route('/guardar_cliente', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    apellido = request.form['apellido']
    email = request.form['email']

    # 🔴 VALIDACIÓN BACKEND
    if not nombre or not apellido or not email:
        flash("Todos los campos obligatorios deben llenarse", "danger")
        return redirect(url_for('clientes.clientes'))

    guardar_cliente(
        nombre,
        apellido,
        email,
        request.form['telefono'],
        request.form['direccion'],
        request.form['ciudad']
    )

    flash("Cliente guardado correctamente", "success")
    return redirect(url_for('clientes.clientes'))


@clientes_bp.route('/actualizar_cliente', methods=['POST'])
def actualizar():
    actualizar_cliente(
        request.form['id'],
        request.form['nombre'],
        request.form['apellido'],
        request.form['email'],
        request.form['telefono'],
        request.form['direccion'],
        request.form['ciudad']
    )

    flash("Cliente actualizado correctamente", "success")
    return redirect(url_for('clientes.clientes'))


@clientes_bp.route('/eliminar_cliente/<int:id>')
def eliminar(id):
    eliminar_cliente(id)
    flash("Cliente eliminado", "warning")
    return redirect(url_for('clientes.clientes'))
