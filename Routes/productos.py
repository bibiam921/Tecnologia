from flask import Blueprint, render_template, request, redirect, url_for, flash
from Model.producto_model import *
from conexion import conectar

productos_bp = Blueprint('productos', __name__)

# 🔹 LISTAR
@productos_bp.route('/productos')
def productos():
    datos = obtener_productos()
    return render_template('productos.html', productos=datos)


# 🔹 GUARDAR
@productos_bp.route('/guardar_producto', methods=['POST'])
def guardar():
    guardar_producto(
        request.form['nombre'],
        request.form['descripcion'],
        request.form['precio'],
        request.form['stock'],
        request.form['categoria']
    )

    flash("Producto guardado correctamente", "success")
    return redirect(url_for('productos.productos'))


# 🔹 ELIMINAR
@productos_bp.route('/eliminar_producto/<int:id>')
def eliminar(id):
    eliminar_producto(id)
    flash("Producto eliminado", "danger")
    return redirect(url_for('productos.productos'))


# 🔹 ACTUALIZAR
@productos_bp.route('/actualizar_producto', methods=['POST'])
def actualizar():
    actualizar_producto(
        request.form['id'],
        request.form['nombre'],
        request.form['descripcion'],
        request.form['precio'],
        request.form['stock'],
        request.form['categoria']
    )

    flash("Producto actualizado", "success")
    return redirect(url_for('productos.productos'))


# 🔍 BUSCAR
@productos_bp.route('/buscar_producto')
def buscar_producto():
    texto = request.args.get('texto')

    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("SELECT * FROM productos WHERE nombre LIKE %s", ('%' + texto + '%',))
    datos = cursor.fetchall()

    conexion.close()
    return render_template('tabla_productos.html', productos=datos)