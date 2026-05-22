from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required
from app.models import Cliente, db
from app.decorators import requiere_permiso

clientes_bp = Blueprint('clientes', __name__, url_prefix='/clientes')


@clientes_bp.route('/')
@login_required
@requiere_permiso('clientes', 'ver')
def index():
    clientes = Cliente.query.order_by(Cliente.created_at.desc()).all()
    return render_template('clientes/list.html', clientes=clientes)


@clientes_bp.route('/nuevo', methods=['GET', 'POST'])
@login_required
@requiere_permiso('clientes', 'crear')
def crear():
    if request.method == 'POST':
        cliente = Cliente(
            nombre=request.form['nombre'].strip(),
            apellido=request.form['apellido'].strip(),
            cedula=request.form['cedula'].strip(),
            email=request.form.get('email', '').strip(),
            telefono=request.form.get('telefono', '').strip(),
            direccion=request.form.get('direccion', '').strip(),
        )
        try:
            db.session.add(cliente)
            db.session.commit()
            flash('Cliente creado exitosamente.', 'success')
            return redirect(url_for('clientes.index'))
        except Exception:
            db.session.rollback()
            flash('Error: verifica que la cédula no esté duplicada.', 'danger')

    return render_template('clientes/form.html', cliente=None, is_edit=False)


@clientes_bp.route('/<int:id>/editar', methods=['GET', 'POST'])
@login_required
@requiere_permiso('clientes', 'actualizar')
def editar(id):
    cliente = Cliente.query.get_or_404(id)

    if request.method == 'POST':
        cliente.nombre = request.form['nombre'].strip()
        cliente.apellido = request.form['apellido'].strip()
        cliente.cedula = request.form['cedula'].strip()
        cliente.email = request.form.get('email', '').strip()
        cliente.telefono = request.form.get('telefono', '').strip()
        cliente.direccion = request.form.get('direccion', '').strip()
        cliente.activo = 'activo' in request.form
        try:
            db.session.commit()
            flash('Cliente actualizado exitosamente.', 'success')
            return redirect(url_for('clientes.index'))
        except Exception:
            db.session.rollback()
            flash('Error al actualizar el cliente.', 'danger')

    return render_template('clientes/form.html', cliente=cliente, is_edit=True)


@clientes_bp.route('/<int:id>/eliminar', methods=['POST'])
@login_required
@requiere_permiso('clientes', 'eliminar')
def eliminar(id):
    cliente = Cliente.query.get_or_404(id)
    try:
        db.session.delete(cliente)
        db.session.commit()
        flash('Cliente eliminado exitosamente.', 'success')
    except Exception:
        db.session.rollback()
        flash('No se puede eliminar: el cliente tiene alquileres asociados.', 'danger')
    return redirect(url_for('clientes.index'))
