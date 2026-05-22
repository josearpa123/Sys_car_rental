from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager


@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))


class Rol(db.Model):
    __tablename__ = 'roles'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    descripcion = db.Column(db.String(200))
    usuarios = db.relationship('Usuario', backref='rol', lazy=True)
    permisos = db.relationship('Permiso', backref='rol', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Rol {self.nombre}>'


class Usuario(db.Model, UserMixin):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    activo = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def tiene_permiso(self, modulo, accion):
        permiso = Permiso.query.filter_by(rol_id=self.rol_id, modulo=modulo).first()
        if permiso is None:
            return False
        return getattr(permiso, f'puede_{accion}', False)

    def __repr__(self):
        return f'<Usuario {self.email}>'


class Permiso(db.Model):
    __tablename__ = 'permisos'
    id = db.Column(db.Integer, primary_key=True)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    modulo = db.Column(db.String(50), nullable=False)
    puede_ver = db.Column(db.Boolean, default=False)
    puede_crear = db.Column(db.Boolean, default=False)
    puede_actualizar = db.Column(db.Boolean, default=False)
    puede_eliminar = db.Column(db.Boolean, default=False)

    __table_args__ = (db.UniqueConstraint('rol_id', 'modulo', name='uq_rol_modulo'),)


class Vehiculo(db.Model):
    __tablename__ = 'vehiculos'
    id = db.Column(db.Integer, primary_key=True)
    marca = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(50), nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    placa = db.Column(db.String(20), unique=True, nullable=False)
    tipo = db.Column(db.String(30), nullable=False)
    color = db.Column(db.String(30))
    precio_dia = db.Column(db.Numeric(10, 2), nullable=False)
    estado = db.Column(db.String(20), default='disponible')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    alquileres = db.relationship('Alquiler', backref='vehiculo', lazy=True)

    def __repr__(self):
        return f'<Vehiculo {self.placa}>'


class Cliente(db.Model):
    __tablename__ = 'clientes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    cedula = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    direccion = db.Column(db.Text)
    activo = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    alquileres = db.relationship('Alquiler', backref='cliente', lazy=True)

    def __repr__(self):
        return f'<Cliente {self.cedula}>'


class Alquiler(db.Model):
    __tablename__ = 'alquileres'
    id = db.Column(db.Integer, primary_key=True)
    vehiculo_id = db.Column(db.Integer, db.ForeignKey('vehiculos.id'), nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    fecha_inicio = db.Column(db.Date, nullable=False)
    fecha_fin = db.Column(db.Date, nullable=False)
    precio_total = db.Column(db.Numeric(10, 2))
    estado = db.Column(db.String(20), default='activo')
    observaciones = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    usuario = db.relationship('Usuario', backref='alquileres_registrados')

    def __repr__(self):
        return f'<Alquiler {self.id}>'
