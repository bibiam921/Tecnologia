from flask import Flask, render_template
from Routes.auth import auth_bp
from Routes.dashboard import dashboard_bp
from Routes.clientes import clientes_bp
from Routes.productos import productos_bp
from Routes.ventas import ventas_bp

app = Flask(__name__)


app.register_blueprint(auth_bp)
app.secret_key = "clave_secreta"
# Registrar rutas
app.register_blueprint(dashboard_bp)
app.register_blueprint(clientes_bp)
app.register_blueprint(productos_bp)
app.register_blueprint(ventas_bp)

@app.route('/')
def inicio():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)