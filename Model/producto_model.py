from conexion import conectar

# 🔹 LISTAR
def obtener_productos():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("SELECT * FROM productos")
    datos = cursor.fetchall()

    conexion.close()
    return datos


# 🔹 CREAR
def guardar_producto(nombre, descripcion, precio, stock, categoria):
    conexion = conectar()
    cursor = conexion.cursor()

    sql = """INSERT INTO productos 
             (nombre, descripcion, precio, stock, categoria)
             VALUES (%s, %s, %s, %s, %s)"""

    cursor.execute(sql, (nombre, descripcion, precio, stock, categoria))
    conexion.commit()
    conexion.close()


# 🔹 ELIMINAR
def eliminar_producto(id):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM productos WHERE producto_id=%s", (id,))
    conexion.commit()
    conexion.close()


# 🔹 ACTUALIZAR
def actualizar_producto(id, nombre, descripcion, precio, stock, categoria):
    conexion = conectar()
    cursor = conexion.cursor()

    sql = """UPDATE productos 
             SET nombre=%s, descripcion=%s, precio=%s, stock=%s, categoria=%s
             WHERE producto_id=%s"""

    cursor.execute(sql, (nombre, descripcion, precio, stock, categoria, id))
    conexion.commit()
    conexion.close()