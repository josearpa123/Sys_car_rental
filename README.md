# Sistema de Alquiler de Vehículos 🚗

Proyecto de base de datos — Sistema web para gestión de alquiler de vehículos.

## Tecnologías

| Capa | Tecnología |
|------|-----------|
| Backend | Python 3.11 + Flask |
| Base de datos | PostgreSQL 15 |
| Frontend | Bootstrap 5 + Jinja2 |
| Infraestructura | Docker + Docker Compose |

## Características

- **Login con 2 roles**: Administrador y Empleado
- **3 CRUDs completos**: Vehículos, Clientes, Alquileres
- **Gestión de usuarios**: crear, editar, desactivar
- **Gestión de permisos por rol**: tabla con toggles para Ver / Crear / Actualizar / Eliminar por módulo
- **Dashboard** con estadísticas de la flota

## Ejecutar con Docker (recomendado)

**Requisito:** tener [Docker Desktop](https://www.docker.com/products/docker-desktop/) instalado.

```bash
git clone <url-del-repo>
cd Sys_car_rental
docker compose up --build
```

Abrir en el navegador: **http://localhost:5000**

### Cuentas de demostración

| Rol | Correo | Contraseña |
|-----|--------|-----------|
| Administrador | admin@rental.com | admin123 |
| Empleado | empleado@rental.com | empleado123 |

## Estructura del proyecto

```
Sys_car_rental/
├── app/
│   ├── __init__.py          # App factory Flask
│   ├── models.py            # Modelos SQLAlchemy
│   ├── decorators.py        # Control de permisos
│   ├── seed.py              # Datos iniciales
│   ├── routes/
│   │   ├── auth.py          # Login / logout
│   │   ├── dashboard.py
│   │   ├── vehiculos.py     # CRUD vehículos
│   │   ├── clientes.py      # CRUD clientes
│   │   ├── alquileres.py    # CRUD alquileres
│   │   ├── usuarios.py      # CRUD usuarios
│   │   └── roles.py         # Gestión de permisos
│   ├── templates/           # HTML (Jinja2)
│   └── static/              # CSS, JS
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── run.py                   # Punto de entrada
```

## Módulos y permisos

| Módulo | Administrador | Empleado |
|--------|:---:|:---:|
| Dashboard | ✅ Ver | ✅ Ver |
| Vehículos | ✅ CRUD | ✅ Ver + Crear + Editar |
| Clientes | ✅ CRUD | ✅ Ver + Crear + Editar |
| Alquileres | ✅ CRUD | ✅ Ver + Crear + Editar |
| Usuarios | ✅ CRUD | ❌ Sin acceso |
| Roles | ✅ CRUD | ❌ Sin acceso |

## Esquema de la base de datos

```sql
roles         → id, nombre, descripcion
usuarios      → id, nombre, email, password_hash, rol_id, activo
permisos      → id, rol_id, modulo, puede_ver, puede_crear, puede_actualizar, puede_eliminar
vehiculos     → id, marca, modelo, anio, placa, tipo, color, precio_dia, estado
clientes      → id, nombre, apellido, cedula, email, telefono, direccion, activo
alquileres    → id, vehiculo_id, cliente_id, usuario_id, fecha_inicio, fecha_fin, precio_total, estado
```

## Detener el sistema

```bash
docker compose down
# Para eliminar también los datos de la base de datos:
docker compose down -v
```
