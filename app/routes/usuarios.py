from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.models import Usuario, Rol, db
from app.decorators import requiere_permiso

usuarios_bp = Blueprint('usuarios', __name__, url_prefix='/usuarios')


@usuarios_bp.route('/')
@login_required
@requiere_permiso('usuarios', 'ver')
def index():
    usuarios = Usuario.query.order_by(Usuario.created_at.desc()).all()
    return render_template('usuarios/list.html', usuarios=usuarios)


@usuarios_bp.route('/nuevo', methods=['GET', 'POST'])
@login_required
@requiere_permiso('usuarios', 'crear')
def crear():
    roles = Rol.query.all()
    if request.method == 'POST':
        email = request.form['email'].strip().lower()
        if Usuario.query.filter_by(email=email).first():
            flash('El correo ya está registrado.', 'danger')
        else:
            usuario = Usuario(
                nombre=request.form['nombre'].strip(),
                email=email,
                rol_id=int(request.form['rol_id']),
            )
            usuario.set_password(request.form['password'])
            try:
                db.session.add(usuario)
                db.session.commit()
                flash('Usuario creado exitosamente.', 'success')
                return redirect(url_for('usuarios.index'))
            except Exception:
                db.session.rollback()
                flash('Error al crear el usuario.', 'danger')
    return render_template('usuarios/form.html', usuario=None, roles=roles, is_edit=False)


@usuarios_bp.route('/<int:id>/editar', methods=['GET', 'POST'])
@login_required
@requiere_permiso('usuarios', 'actualizar')
def editar(id):
    usuario = Usuario.query.get_or_404(id)
    roles = Rol.query.all()

    if request.method == 'POST':
        usuario.nombre = request.form['nombre'].strip()
        usuario.email = request.form['email'].strip().lower()
        usuario.rol_id = int(request.form['rol_id'])
        usuario.activo = 'activo' in request.form
        if request.form.get('password', '').strip():
            usuario.set_password(request.form['password'])
        try:
            db.session.commit()
            flash('Usuario actualizado exitosamente.', 'success')
            return redirect(url_for('usuarios.index'))
        except Exception:
            db.session.rollback()
            flash('Error al actualizar el usuario.', 'danger')

    return render_template('usuarios/form.html', usuario=usuario, roles=roles, is_edit=True)


@usuarios_bp.route('/<int:id>/eliminar', methods=['POST'])
@login_required
@requiere_permiso('usuarios', 'eliminar')
def eliminar(id):
    usuario = Usuario.query.get_or_404(id)
    if usuario.id == current_user.id:
        flash('No puedes eliminar tu propio usuario.', 'danger')
        return redirect(url_for('usuarios.index'))
    try:
        db.session.delete(usuario)
        db.session.commit()
        flash('Usuario eliminado exitosamente.', 'success')
    except Exception:
        db.session.rollback()
        flash('Error al eliminar el usuario.', 'danger')
    return redirect(url_for('usuarios.index'))
