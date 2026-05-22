from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.models import Alquiler, Vehiculo, Cliente, db
from app.decorators import requiere_permiso

alquileres_bp = Blueprint('alquileres', __name__, url_prefix='/alquileres')

ESTADOS = ['activo', 'completado', 'cancelado']


@alquileres_bp.route('/')
@login_required
@requiere_permiso('alquileres', 'ver')
def index():
    alquileres = Alquiler.query.order_by(Alquiler.created_at.desc()).all()
    return render_template('alquileres/list.html', alquileres=alquileres)


@alquileres_bp.route('/nuevo', methods=['GET', 'POST'])
@login_required
@requiere_permiso('alquileres', 'crear')
def crear():
    if request.method == 'POST':
        fecha_inicio = datetime.strptime(request.form['fecha_inicio'], '%Y-%m-%d').date()
        fecha_fin = datetime.strptime(request.form['fecha_fin'], '%Y-%m-%d').date()

        if fecha_fin <= fecha_inicio:
            flash('La fecha de fin debe ser posterior a la fecha de inicio.', 'danger')
        else:
            vehiculo = Vehiculo.query.get(int(request.form['vehiculo_id']))
            if vehiculo.estado != 'disponible':
                flash('El vehículo seleccionado ya no está disponible.', 'danger')
            else:
                dias = (fecha_fin - fecha_inicio).days
                precio_total = dias * float(vehiculo.precio_dia)

                alquiler = Alquiler(
                    vehiculo_id=vehiculo.id,
                    cliente_id=int(request.form['cliente_id']),
                    usuario_id=current_user.id,
                    fecha_inicio=fecha_inicio,
                    fecha_fin=fecha_fin,
                    precio_total=precio_total,
                    observaciones=request.form.get('observaciones', '').strip(),
                )
                vehiculo.estado = 'alquilado'
                try:
                    db.session.add(alquiler)
                    db.session.commit()
                    flash(f'Alquiler registrado. Total: ${precio_total:.2f}', 'success')
                    return redirect(url_for('alquileres.index'))
                except Exception:
                    db.session.rollback()
                    flash('Error al registrar el alquiler.', 'danger')

    vehiculos_disponibles = Vehiculo.query.filter_by(estado='disponible').all()
    clientes = Cliente.query.filter_by(activo=True).order_by(Cliente.apellido).all()
    return render_template('alquileres/form.html',
                           alquiler=None,
                           vehiculos=vehiculos_disponibles,
                           clientes=clientes,
                           is_edit=False)


@alquileres_bp.route('/<int:id>/editar', methods=['GET', 'POST'])
@login_required
@requiere_permiso('alquileres', 'actualizar')
def editar(id):
    alquiler = Alquiler.query.get_or_404(id)

    if request.method == 'POST':
        estado_anterior = alquiler.estado
        nuevo_estado = request.form.get('estado', alquiler.estado)
        alquiler.observaciones = request.form.get('observaciones', '').strip()
        alquiler.estado = nuevo_estado

        if nuevo_estado in ('completado', 'cancelado') and estado_anterior == 'activo':
            alquiler.vehiculo.estado = 'disponible'
        elif nuevo_estado == 'activo' and estado_anterior != 'activo':
            alquiler.vehiculo.estado = 'alquilado'

        try:
            db.session.commit()
            flash('Alquiler actualizado exitosamente.', 'success')
            return redirect(url_for('alquileres.index'))
        except Exception:
            db.session.rollback()
            flash('Error al actualizar el alquiler.', 'danger')

    return render_template('alquileres/form.html',
                           alquiler=alquiler,
                           vehiculos=[],
                           clientes=[],
                           estados=ESTADOS,
                           is_edit=True)


@alquileres_bp.route('/<int:id>/eliminar', methods=['POST'])
@login_required
@requiere_permiso('alquileres', 'eliminar')
def eliminar(id):
    alquiler = Alquiler.query.get_or_404(id)
    try:
        if alquiler.estado == 'activo':
            alquiler.vehiculo.estado = 'disponible'
        db.session.delete(alquiler)
        db.session.commit()
        flash('Alquiler eliminado exitosamente.', 'success')
    except Exception:
        db.session.rollback()
        flash('Error al eliminar el alquiler.', 'danger')
    return redirect(url_for('alquileres.index'))
