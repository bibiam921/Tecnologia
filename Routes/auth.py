from flask import Blueprint, render_template, request, redirect, session
from Model.auth_model import validar_usuario

auth_bp = Blueprint('auth', __name__)

# 🔐 LOGIN
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']

        user = validar_usuario(usuario, password)

        if user:
            session['user'] = user['usuario']
            session['rol'] = user['rol']
            return redirect('/dashboard')

        return "❌ Credenciales incorrectas"

    return render_template('login.html')


# 🚪 LOGOUT (AQUÍ VA ESTO)
@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect('/login')