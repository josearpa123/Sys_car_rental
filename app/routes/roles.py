from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required
from app.models import Rol, Permiso, db
from app.decorators import requiere_permiso

roles_bp = Blueprint('roles', __name__, url_prefix='/roles')

MODULOS = ['dashboard', 'vehiculos', 'clientes', 'alquileres', 'usuarios', 'roles']
MODULOS_NOMBRES = {
    'dashboard': 'Dashboard',
    'vehiculos': 'Vehículos',
    'clientes': 'Clientes',
    'alquileres': 'Alquileres',
    'usuarios': 'Usuarios',
    'roles': 'Roles',
}


@roles_bp.route('/')
@login_required
@requiere_permiso('roles', 'ver')
def index():
    roles = Rol.query.all()
    return render_template('roles/list.html', roles=roles)


@roles_bp.route('/<int:id>/permisos', methods=['GET', 'POST'])
@login_required
@requiere_permiso('roles', 'actualizar')
def permisos(id):
    rol = Rol.query.get_or_404(id)

    if request.method == 'POST':
        for modulo in MODULOS:
            permiso = Permiso.query.filter_by(rol_id=rol.id, modulo=modulo).first()
            if not permiso:
                permiso = Permiso(rol_id=rol.id, modulo=modulo)
                db.session.add(permiso)

            permiso.puede_ver = f'{modulo}_ver' in request.form
            permiso.puede_crear = f'{modulo}_crear' in request.form
            permiso.puede_actualizar = f'{modulo}_actualizar' in request.form
            permiso.puede_eliminar = f'{modulo}_eliminar' in request.form

        db.session.commit()
        flash(f'Permisos del rol "{rol.nombre}" guardados correctamente.', 'success')
        return redirect(url_for('roles.index'))

    permisos_dict = {p.modulo: p for p in Permiso.query.filter_by(rol_id=rol.id).all()}
    return render_template('roles/permisos.html',
                           rol=rol,
                           permisos=permisos_dict,
                           modulos=MODULOS,
                           modulos_nombres=MODULOS_NOMBRES)
