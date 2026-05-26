from conexion import conectar

# 🔹 LISTAR VENTAS
def obtener_ventas():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT v.venta_id, c.nombre AS cliente, p.nombre AS producto,
               v.cantidad, v.precio_unitario, v.fecha_venta
        FROM ventas v
        JOIN clientes c ON v.cliente_id = c.cliente_id
        JOIN productos p ON v.producto_id = p.producto_id
    """)

    datos = cursor.fetchall()
    conexion.close()
    return datos


# 🔹 OBTENER CLIENTES
def obtener_clientes():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("SELECT * FROM clientes")
    datos = cursor.fetchall()

    conexion.close()
    return datos


# 🔹 OBTENER PRODUCTOS
def obtener_productos():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("SELECT * FROM productos")
    datos = cursor.fetchall()

    conexion.close()
    return datos


# 🔥 GUARDAR VENTA + DESCONTAR STOCK
def guardar_venta(cliente_id, producto_id, cantidad):
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    # 🔹 Obtener precio y stock
    cursor.execute("SELECT precio, stock FROM productos WHERE producto_id=%s", (producto_id,))
    producto = cursor.fetchone()

    precio = producto['precio']
    stock = producto['stock']

    if cantidad > stock:
        conexion.close()
        return False  # ❌ No hay stock suficiente

    # 🔹 Insertar venta
    cursor.execute("""
        INSERT INTO ventas (cliente_id, producto_id, cantidad, precio_unitario)
        VALUES (%s, %s, %s, %s)
    """, (cliente_id, producto_id, cantidad, precio))

    # 🔹 Descontar stock
    cursor.execute("""
        UPDATE productos SET stock = stock - %s
        WHERE producto_id=%s
    """, (cantidad, producto_id))

    conexion.commit()
    conexion.close()

    return True