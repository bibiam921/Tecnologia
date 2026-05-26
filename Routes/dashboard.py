from flask import Blueprint, render_template
from Model.dashboard_model import (
    obtener_resumen,
    ventas_recientes,
    ventas_por_producto,
    ingresos_por_producto
)

# ✅ 1. PRIMERO se crea el Blueprint
dashboard_bp = Blueprint('dashboard', __name__)

# ✅ 2. DESPUÉS se usan las rutas
@dashboard_bp.route('/dashboard')
def dashboard():
    resumen = obtener_resumen()
    recientes = ventas_recientes()
    ventas_prod = ventas_por_producto()
    ingresos_prod = ingresos_por_producto()

    return render_template(
        'dashboard.html',
        resumen=resumen,
        recientes=recientes,
        ventas_prod=ventas_prod,
        ingresos_prod=ingresos_prod
    )