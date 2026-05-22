from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required
from app.models import Vehiculo, db
from app.decorators import requiere_permiso

vehiculos_bp = Blueprint('vehiculos', __name__, url_prefix='/vehiculos')

TIPOS = ['Sedán', 'SUV', 'Camioneta', 'Deportivo', 'Hatchback', 'Van', 'Otro']
ESTADOS = ['disponible', 'alquilado', 'mantenimiento']


@vehiculos_bp.route('/')
@login_required
@requiere_permiso('vehiculos', 'ver')
def index():
    vehiculos = Vehiculo.query.order_by(Vehiculo.created_at.desc()).all()
    return render_template('vehiculos/list.html', vehiculos=vehiculos)


@vehiculos_bp.route('/nuevo', methods=['GET', 'POST'])
@login_required
@requiere_permiso('vehiculos', 'crear')
def crear():
    if request.method == 'POST':
        vehiculo = Vehiculo(
            marca=request.form['marca'].strip(),
            modelo=request.form['modelo'].strip(),
            anio=int(request.form['anio']),
            placa=request.form['placa'].strip().upper(),
            tipo=request.form['tipo'],
            color=request.form.get('color', '').strip(),
            precio_dia=float(request.form['precio_dia']),
            estado='disponible',
        )
        try:
            db.session.add(vehiculo)
            db.session.commit()
            flash('Vehículo creado exitosamente.', 'success')
            return redirect(url_for('vehiculos.index'))
        except Exception:
            db.session.rollback()
            flash('Error: verifica que la placa no esté duplicada.', 'danger')

    return render_template('vehiculos/form.html', vehiculo=None, tipos=TIPOS, estados=ESTADOS, is_edit=False)


@vehiculos_bp.route('/<int:id>/editar', methods=['GET', 'POST'])
@login_required
@requiere_permiso('vehiculos', 'actualizar')
def editar(id):
    vehiculo = Vehiculo.query.get_or_404(id)

    if request.method == 'POST':
        vehiculo.marca = request.form['marca'].strip()
        vehiculo.modelo = request.form['modelo'].strip()
        vehiculo.anio = int(request.form['anio'])
        vehiculo.placa = request.form['placa'].strip().upper()
        vehiculo.tipo = request.form['tipo']
        vehiculo.color = request.form.get('color', '').strip()
        vehiculo.precio_dia = float(request.form['precio_dia'])
        vehiculo.estado = request.form.get('estado', vehiculo.estado)
        try:
            db.session.commit()
            flash('Vehículo actualizado exitosamente.', 'success')
            return redirect(url_for('vehiculos.index'))
        except Exception:
            db.session.rollback()
            flash('Error al actualizar el vehículo.', 'danger')

    return render_template('vehiculos/form.html', vehiculo=vehiculo, tipos=TIPOS, estados=ESTADOS, is_edit=True)


@vehiculos_bp.route('/<int:id>/eliminar', methods=['POST'])
@login_required
@requiere_permiso('vehiculos', 'eliminar')
def eliminar(id):
    vehiculo = Vehiculo.query.get_or_404(id)
    try:
        db.session.delete(vehiculo)
        db.session.commit()
        flash('Vehículo eliminado exitosamente.', 'success')
    except Exception:
        db.session.rollback()
        flash('No se puede eliminar: el vehículo tiene alquileres asociados.', 'danger')
    return redirect(url_for('vehiculos.index'))
