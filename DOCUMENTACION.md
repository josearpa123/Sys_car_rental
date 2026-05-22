# Documentación del Sistema de Alquiler de Vehículos

## 1. Descripción General

El Sistema de Alquiler de Vehículos es una aplicación web que permite gestionar una empresa de alquiler de carros. Desde aquí se registran los vehículos disponibles, los clientes, los alquileres activos y los usuarios del sistema. Además cuenta con un módulo de control de acceso donde el administrador define qué puede hacer cada tipo de usuario.

---

## 2. Roles de Usuario

El sistema tiene dos roles predefinidos:

### Administrador

Es el usuario con acceso total. Puede ver, crear, editar y eliminar cualquier registro en todos los módulos. También es el único que puede gestionar otros usuarios y modificar los permisos de cada rol.

**Credenciales de demo:** `admin@rental.com` / `admin123`

**Lo que puede hacer:**

| Módulo | Ver | Crear | Editar | Eliminar |
|--------|:---:|:---:|:---:|:---:|
| Dashboard | ✅ | — | — | — |
| Vehículos | ✅ | ✅ | ✅ | ✅ |
| Clientes | ✅ | ✅ | ✅ | ✅ |
| Alquileres | ✅ | ✅ | ✅ | ✅ |
| Usuarios | ✅ | ✅ | ✅ | ✅ |
| Roles y Permisos | ✅ | — | ✅ | — |

---

### Empleado

Es el usuario operativo del día a día. Puede registrar vehículos, clientes y alquileres, pero no puede eliminar registros ni acceder a la gestión de usuarios o roles. Solo trabaja con lo que necesita para operar.

**Credenciales de demo:** `empleado@rental.com` / `empleado123`

**Lo que puede hacer:**

| Módulo | Ver | Crear | Editar | Eliminar |
|--------|:---:|:---:|:---:|:---:|
| Dashboard | ✅ | — | — | — |
| Vehículos | ✅ | ✅ | ✅ | ❌ |
| Clientes | ✅ | ✅ | ✅ | ❌ |
| Alquileres | ✅ | ✅ | ✅ | ❌ |
| Usuarios | ❌ | ❌ | ❌ | ❌ |
| Roles y Permisos | ❌ | ❌ | ❌ | ❌ |

> Los permisos de cada rol son configurables desde el módulo **Roles y Permisos** (solo Administrador).

---

## 3. Módulos del Sistema

### 3.1 Login

Pantalla de inicio de sesión. El usuario ingresa su correo y contraseña. Si las credenciales son correctas, el sistema lo redirige al Dashboard. Si no tiene permiso para ver un módulo, el enlace no aparece en el menú lateral.

- Valida que el usuario exista y esté activo.
- Redirige automáticamente si ya hay sesión iniciada.
- Muestra mensaje de error si el correo o la contraseña son incorrectos.

---

### 3.2 Dashboard

Pantalla principal después del login. Muestra un resumen rápido del estado del negocio.

**Información que muestra:**
- Total de vehículos registrados en el sistema.
- Cuántos vehículos están disponibles para alquilar.
- Cuántos vehículos están actualmente alquilados.
- Cuántos vehículos están en mantenimiento.
- Total de clientes activos.
- Cuántos alquileres están activos en este momento.

**Accesos rápidos:** Dependiendo del rol, muestra botones directos para crear un nuevo vehículo, un nuevo cliente o un nuevo alquiler.

---

### 3.3 Vehículos

Gestión completa de la flota de carros disponibles para alquilar.

**Datos de cada vehículo:**
- Marca (Toyota, Chevrolet, Mazda, etc.)
- Modelo (Corolla, Captiva, CX-5, etc.)
- Año de fabricación
- Placa (única, se guarda en mayúsculas automáticamente)
- Tipo (Sedán, SUV, Camioneta, Deportivo, Hatchback, Van, Otro)
- Color
- Precio por día en dólares
- Estado: `Disponible`, `Alquilado`, `Mantenimiento`

**Estados del vehículo:**

| Estado | Significado |
|--------|-------------|
| Disponible | El vehículo está listo para ser alquilado. |
| Alquilado | El vehículo tiene un alquiler activo. El sistema lo cambia automáticamente cuando se crea o completa un alquiler. |
| Mantenimiento | El vehículo está en reparación o revisión. Solo el administrador puede asignar este estado manualmente. |

**Regla importante:** No se puede eliminar un vehículo que tenga alquileres registrados en el historial.

---

### 3.4 Clientes

Registro de todas las personas que alquilan vehículos.

**Datos de cada cliente:**
- Nombre y apellido
- Cédula (única en el sistema)
- Correo electrónico
- Teléfono
- Dirección
- Estado: Activo / Inactivo

**Regla importante:** No se puede eliminar un cliente que tenga alquileres registrados. En su lugar, se puede desactivar.

---

### 3.5 Alquileres

Módulo central del negocio. Aquí se registra cada vez que un cliente lleva un vehículo.

**Al crear un alquiler se selecciona:**
- El vehículo (solo muestra los que están `Disponible`)
- El cliente (solo muestra los activos)
- Fecha de inicio
- Fecha de fin
- Observaciones opcionales

**Cálculo automático:** El sistema calcula el precio total multiplicando los días por el precio por día del vehículo. El resultado se muestra en pantalla antes de confirmar.

**Cuando se guarda el alquiler:** El vehículo pasa automáticamente a estado `Alquilado`.

**Estados de un alquiler:**

| Estado | Significado |
|--------|-------------|
| Activo | El vehículo está fuera, el alquiler está en curso. |
| Completado | El vehículo fue devuelto. Al completar, el vehículo vuelve a `Disponible`. |
| Cancelado | El alquiler se canceló. El vehículo vuelve a `Disponible`. |

**Al editar un alquiler** solo se puede cambiar el estado y las observaciones (no se pueden modificar fechas, vehículo ni cliente después de creado).

---

### 3.6 Usuarios

Solo visible para el Administrador. Permite gestionar las cuentas de acceso al sistema.

**Datos de cada usuario:**
- Nombre completo
- Correo electrónico (es el nombre de usuario para el login)
- Contraseña (se guarda cifrada, nunca en texto plano)
- Rol asignado (Administrador o Empleado)
- Estado: Activo / Inactivo

**Reglas:**
- Un usuario inactivo no puede iniciar sesión aunque tenga las credenciales correctas.
- El administrador no puede eliminar su propio usuario para evitar quedarse sin acceso.
- Al editar, si se deja el campo de contraseña vacío, la contraseña no cambia.

---

### 3.7 Roles y Permisos

Solo visible para el Administrador. Permite configurar exactamente qué puede hacer cada rol en el sistema.

**Cómo funciona:**

La pantalla muestra una tabla con todos los módulos del sistema en las filas y cuatro columnas de permisos: **Ver**, **Crear**, **Actualizar**, **Eliminar**. Cada celda tiene un toggle (interruptor) que se puede activar o desactivar.

```
╔══════════════╦═══════╦════════╦═══════════╦══════════╗
║ Módulo       ║  Ver  ║ Crear  ║ Actualizar║ Eliminar ║
╠══════════════╬═══════╬════════╬═══════════╬══════════╣
║ Dashboard    ║  [●]  ║  [ ]   ║    [ ]    ║   [ ]    ║
║ Vehículos    ║  [●]  ║  [●]   ║    [●]    ║   [ ]    ║
║ Clientes     ║  [●]  ║  [●]   ║    [●]    ║   [ ]    ║
║ Alquileres   ║  [●]  ║  [●]   ║    [●]    ║   [ ]    ║
║ Usuarios     ║  [ ]  ║  [ ]   ║    [ ]    ║   [ ]    ║
║ Roles        ║  [ ]  ║  [ ]   ║    [ ]    ║   [ ]    ║
╚══════════════╩═══════╩════════╩═══════════╩══════════╝
(Ejemplo: configuración del rol Empleado)
```

Al guardar, los cambios aplican inmediatamente a todos los usuarios que tengan ese rol. El menú lateral de cada usuario se actualiza automáticamente para mostrar solo las secciones a las que tiene acceso.

---

## 4. Menú Lateral (Sidebar)

El menú lateral se adapta automáticamente según el rol del usuario. Si un usuario no tiene permiso de **Ver** un módulo, el enlace no aparece en su menú. Esto evita que el usuario intente acceder a secciones que no le corresponden.

**Lo que siempre muestra (para todos):**
- Nombre del usuario y su rol
- Enlace al Dashboard
- Enlace para Cerrar Sesión

**Lo que aparece según permisos:**
- Vehículos, Clientes, Alquileres (si tiene permiso de Ver)
- Sección "Administración" con Usuarios y Roles (solo si tiene permiso de Ver en esos módulos)

---

## 5. Base de Datos

El sistema usa **PostgreSQL**. Estas son las tablas principales:

### Tabla `roles`
Almacena los tipos de usuario.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | Integer | Clave primaria |
| nombre | String(50) | Nombre del rol (único) |
| descripcion | String(200) | Descripción opcional |

### Tabla `usuarios`
Almacena las cuentas de acceso.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | Integer | Clave primaria |
| nombre | String(100) | Nombre completo |
| email | String(100) | Correo (único, usado para login) |
| password_hash | String(256) | Contraseña cifrada con Werkzeug |
| rol_id | Integer | FK → roles.id |
| activo | Boolean | Si puede iniciar sesión |
| created_at | DateTime | Fecha de creación |

### Tabla `permisos`
Controla qué puede hacer cada rol en cada módulo.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | Integer | Clave primaria |
| rol_id | Integer | FK → roles.id |
| modulo | String(50) | Nombre del módulo |
| puede_ver | Boolean | Permiso de lectura |
| puede_crear | Boolean | Permiso de creación |
| puede_actualizar | Boolean | Permiso de edición |
| puede_eliminar | Boolean | Permiso de eliminación |

> Restricción: la combinación `(rol_id, modulo)` es única.

### Tabla `vehiculos`
Registro de la flota.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | Integer | Clave primaria |
| marca | String(50) | Marca del vehículo |
| modelo | String(50) | Modelo |
| anio | Integer | Año de fabricación |
| placa | String(20) | Placa (única) |
| tipo | String(30) | Sedán, SUV, Camioneta, etc. |
| color | String(30) | Color del vehículo |
| precio_dia | Numeric(10,2) | Precio por día en USD |
| estado | String(20) | disponible / alquilado / mantenimiento |
| created_at | DateTime | Fecha de registro |

### Tabla `clientes`
Registro de clientes.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | Integer | Clave primaria |
| nombre | String(100) | Nombre |
| apellido | String(100) | Apellido |
| cedula | String(20) | Cédula (única) |
| email | String(100) | Correo electrónico |
| telefono | String(20) | Teléfono de contacto |
| direccion | Text | Dirección |
| activo | Boolean | Si está activo |
| created_at | DateTime | Fecha de registro |

### Tabla `alquileres`
Registro de cada alquiler realizado.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | Integer | Clave primaria |
| vehiculo_id | Integer | FK → vehiculos.id |
| cliente_id | Integer | FK → clientes.id |
| usuario_id | Integer | FK → usuarios.id (quién registró) |
| fecha_inicio | Date | Fecha de salida del vehículo |
| fecha_fin | Date | Fecha pactada de devolución |
| precio_total | Numeric(10,2) | Días × precio_dia |
| estado | String(20) | activo / completado / cancelado |
| observaciones | Text | Notas adicionales |
| created_at | DateTime | Fecha de creación del registro |

### Diagrama de relaciones

```
roles ──────────┬──── usuarios ────── alquileres ──── vehiculos
                │                         │
                └──── permisos            └──────────── clientes
```

---

## 6. Cómo ejecutar el sistema

**Requisito:** tener Docker Desktop instalado.

```bash
# 1. Clonar o descargar el repositorio
git clone <url-del-repo>
cd Sys_car_rental

# 2. Levantar todo con un solo comando
docker compose up --build

# 3. Abrir en el navegador
http://localhost:5000
```

El sistema crea las tablas y carga los datos de demostración automáticamente al primer arranque.

**Para detener:**
```bash
docker compose down
```

**Para detener y borrar todos los datos:**
```bash
docker compose down -v
```

---

## 7. Seguridad

- Las contraseñas se almacenan cifradas usando el algoritmo **PBKDF2-SHA256** (Werkzeug). Nunca se guarda la contraseña en texto plano.
- Las sesiones se manejan con **Flask-Login**. Al cerrar sesión, la cookie de sesión se invalida.
- Cada ruta del sistema verifica los permisos del usuario antes de ejecutarse. Si el usuario no tiene permiso, es redirigido al Dashboard con un mensaje de error.
- Un usuario inactivo no puede iniciar sesión aunque conozca las credenciales.

---

## 8. Tecnologías utilizadas

| Componente | Tecnología | Versión |
|-----------|-----------|---------|
| Lenguaje backend | Python | 3.11 |
| Framework web | Flask | 3.0.3 |
| ORM (base de datos) | Flask-SQLAlchemy | 3.1.1 |
| Autenticación | Flask-Login | 0.6.3 |
| Base de datos | PostgreSQL | 15 |
| Frontend | Bootstrap | 5.3 |
| Íconos | Bootstrap Icons | 1.11 |
| Contenedores | Docker + Docker Compose | — |
