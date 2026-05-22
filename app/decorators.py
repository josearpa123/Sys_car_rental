from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user


def requiere_permiso(modulo, accion):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for('auth.login'))
            if not current_user.tiene_permiso(modulo, accion):
                flash('No tienes permiso para realizar esta acción.', 'danger')
                return redirect(url_for('dashboard.index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator
