from conexion import conectar

# 🔢 RESUMEN GENERAL
def obtener_resumen():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total FROM clientes")
    clientes = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) AS total FROM productos")
    productos = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) AS total FROM ventas")
    ventas = cursor.fetchone()['total']

    cursor.execute("SELECT SUM(cantidad * precio_unitario) AS total FROM ventas")
    ingresos = cursor.fetchone()['total'] or 0

    conexion.close()

    return {
        "clientes": clientes,
        "productos": productos,
        "ventas": ventas,
        "ingresos": float(ingresos)  # 🔥 convierte Decimal a número
    }


# 📋 VENTAS RECIENTES
def ventas_recientes():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT c.nombre AS cliente, p.nombre AS producto, v.cantidad, v.fecha_venta
        FROM ventas v
        JOIN clientes c ON v.cliente_id = c.cliente_id
        JOIN productos p ON v.producto_id = p.producto_id
        ORDER BY v.fecha_venta DESC LIMIT 5
    """)

    datos = cursor.fetchall()
    conexion.close()
    return datos


# 📊 VENTAS POR PRODUCTO
def ventas_por_producto():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.nombre AS producto, SUM(v.cantidad) AS total
        FROM ventas v
        JOIN productos p ON v.producto_id = p.producto_id
        GROUP BY p.nombre
    """)

    datos = cursor.fetchall()
    conexion.close()
    return datos


# 💰 INGRESOS POR PRODUCTO
def ingresos_por_producto():
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.nombre AS producto, SUM(v.cantidad * v.precio_unitario) AS total
        FROM ventas v
        JOIN productos p ON v.producto_id = p.producto_id
        GROUP BY p.nombre
    """)

    datos = cursor.fetchall()
    conexion.close()
    return datos