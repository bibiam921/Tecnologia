from conexion import conectar

def validar_usuario(usuario, password):
    conexion = conectar()
    cursor = conexion.cursor(dictionary=True)

    sql = "SELECT * FROM usuarios WHERE usuario=%s AND password=%s"
    cursor.execute(sql, (usuario, password))

    user = cursor.fetchone()

    conexion.close()
    return user