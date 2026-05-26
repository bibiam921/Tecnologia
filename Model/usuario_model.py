from conexion import conectar

def login_usuario(usuario, password):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM usuarios 
        WHERE usuario=%s AND password=%s
    """, (usuario, password))

    user = cursor.fetchone()
    conn.close()
    return user