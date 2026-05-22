from flask import Blueprint, render_template
from flask_login import login_required
from app.models import Vehiculo, Cliente, Alquiler
from app.decorators import requiere_permiso

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/dashboard')
@login_required
@requiere_permiso('dashboard', 'ver')
def index():
    stats = {
        'total_vehiculos': Vehiculo.query.count(),
        'vehiculos_disponibles': Vehiculo.query.filter_by(estado='disponible').count(),
        'vehiculos_alquilados': Vehiculo.query.filter_by(estado='alquilado').count(),
        'vehiculos_mantenimiento': Vehiculo.query.filter_by(estado='mantenimiento').count(),
        'total_clientes': Cliente.query.filter_by(activo=True).count(),
        'alquileres_activos': Alquiler.query.filter_by(estado='activo').count(),
        'alquileres_completados': Alquiler.query.filter_by(estado='completado').count(),
    }
    return render_template('dashboard.html', stats=stats)
