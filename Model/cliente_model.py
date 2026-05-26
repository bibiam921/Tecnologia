from conexion import conectar

# 🔹 LISTAR CLIENTES
def obtener_clientes():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)  # 🔥 IMPORTANTE

    cursor.execute("SELECT * FROM clientes")
    datos = cursor.fetchall()

    conexion.close()
    return datos


# 🔹 GUARDAR CLIENTE
def guardar_cliente(nombre, apellido, email, telefono, direccion, ciudad):
    conexion = conectar()
    cursor = conexion.cursor()

    sql = """INSERT INTO clientes 
             (nombre, apellido, email, telefono, direccion, ciudad)
             VALUES (%s, %s, %s, %s, %s, %s)"""

    cursor.execute(sql, (nombre, apellido, email, telefono, direccion, ciudad))
    conexion.commit()
    conexion.close()


# 🔴 ELIMINAR
def eliminar_cliente(id):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM clientes WHERE cliente_id=%s", (id,))
    conexion.commit()
    conexion.close()


# 🟡 OBTENER UN CLIENTE
def obtener_cliente_por_id(id):
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)  # 🔥 IMPORTANTE

    cursor.execute("SELECT * FROM clientes WHERE cliente_id=%s", (id,))
    dato = cursor.fetchone()

    conexion.close()
    return dato


# 🟢 ACTUALIZAR
def actualizar_cliente(id, nombre, apellido, email, telefono, direccion, ciudad):
    conexion = conectar()
    cursor = conexion.cursor()

    sql = """UPDATE clientes 
             SET nombre=%s, apellido=%s, email=%s, telefono=%s, direccion=%s, ciudad=%s
             WHERE cliente_id=%s"""

    cursor.execute(sql, (nombre, apellido, email, telefono, direccion, ciudad, id))
    conexion.commit()
    conexion.close()