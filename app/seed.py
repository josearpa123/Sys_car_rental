from app import db
from app.models import Rol, Usuario, Permiso, Vehiculo, Cliente

MODULOS = ['dashboard', 'vehiculos', 'clientes', 'alquileres', 'usuarios', 'roles']


def seed_data():
    if Rol.query.count() > 0:
        return

    admin = Rol(nombre='Administrador', descripcion='Acceso total al sistema')
    empleado = Rol(nombre='Empleado', descripcion='Acceso operativo básico')
    db.session.add_all([admin, empleado])
    db.session.flush()

    for modulo in MODULOS:
        db.session.add(Permiso(
            rol_id=admin.id, modulo=modulo,
            puede_ver=True, puede_crear=True,
            puede_actualizar=True, puede_eliminar=True
        ))

    permisos_empleado = {
        'dashboard':  (True,  False, False, False),
        'vehiculos':  (True,  True,  True,  False),
        'clientes':   (True,  True,  True,  False),
        'alquileres': (True,  True,  True,  False),
        'usuarios':   (False, False, False, False),
        'roles':      (False, False, False, False),
    }
    for modulo, (ver, crear, act, elim) in permisos_empleado.items():
        db.session.add(Permiso(
            rol_id=empleado.id, modulo=modulo,
            puede_ver=ver, puede_crear=crear,
            puede_actualizar=act, puede_eliminar=elim
        ))

    admin_user = Usuario(nombre='Administrador', email='admin@rental.com', rol_id=admin.id)
    admin_user.set_password('admin123')

    emp_user = Usuario(nombre='Empleado Demo', email='empleado@rental.com', rol_id=empleado.id)
    emp_user.set_password('empleado123')

    db.session.add_all([admin_user, emp_user])

    vehiculos_demo = [
        Vehiculo(marca='Toyota', modelo='Corolla', anio=2022, placa='ABC-123', tipo='Sedán', color='Blanco', precio_dia=45.00, estado='disponible'),
        Vehiculo(marca='Chevrolet', modelo='Captiva', anio=2021, placa='XYZ-456', tipo='SUV', color='Gris', precio_dia=65.00, estado='disponible'),
        Vehiculo(marca='Mazda', modelo='CX-5', anio=2023, placa='MAZ-789', tipo='SUV', color='Rojo', precio_dia=70.00, estado='disponible'),
        Vehiculo(marca='Renault', modelo='Logan', anio=2020, placa='REN-321', tipo='Sedán', color='Negro', precio_dia=38.00, estado='disponible'),
    ]
    db.session.add_all(vehiculos_demo)

    clientes_demo = [
        Cliente(nombre='Juan', apellido='Pérez', cedula='1234567890', email='juan@email.com', telefono='555-0001', direccion='Calle 1 #10-20'),
        Cliente(nombre='María', apellido='González', cedula='0987654321', email='maria@email.com', telefono='555-0002', direccion='Carrera 5 #15-30'),
        Cliente(nombre='Carlos', apellido='Rodríguez', cedula='1122334455', email='carlos@email.com', telefono='555-0003', direccion='Av. Principal #8'),
    ]
    db.session.add_all(clientes_demo)

    db.session.commit()
    print("Datos iniciales creados correctamente.")
