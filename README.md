# device_systems

API REST para la gestión de usuarios desarrollada con **FastAPI** y **Pydantic 2**. Implementa operaciones CRUD completas con validación de datos, modelos de respuesta estandarizados y cabeceras HTTP personalizadas.

## Requisitos

- Python 3.10+
- Editor de código (VS Code, PyCharm, etc.)
- Cliente HTTP (Postman, Thunder Client, curl)
- Git y GitHub

## Instalación

```bash
# Clonar el repositorio
git clone <repo-url>
cd device_systems

# Crear y activar entorno virtual
python -m venv .venv
.venv\Scripts\activate    # Windows
source .venv/bin/activate  # Linux/Mac

# Instalar dependencias
pip install -r requirements.txt
```

## Ejecución del servidor

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

El servidor arranca en `http://127.0.0.1:8000`.

## Documentación interactiva (Swagger UI)

Una vez el servidor esté corriendo, abre en el navegador:

```
http://127.0.0.1:8000/docs
```

También disponible en ReDoc:

```
http://127.0.0.1:8000/redoc
```

## Endpoints

| Método | Ruta | Descripción | Códigos de respuesta |
|--------|------|-------------|---------------------|
| `GET` | `/users` | Listar todos los usuarios (con paginación y filtros) | 200 |
| `GET` | `/users/{user_id}` | Obtener un usuario por ID | 200, 404 |
| `POST` | `/users` | Crear un nuevo usuario | 201, 400 |
| `PUT` | `/users/{user_id}` | Actualizar un usuario existente | 200, 400, 404 |
| `DELETE` | `/users/{user_id}` | Eliminar un usuario | 204, 404 |

### Parámetros de consulta (`GET /users`)

| Parámetro | Tipo | Descripción |
|-----------|------|-------------|
| `skip` | `int` | Número de registros a saltar (defecto: 0) |
| `limit` | `int` | Máximo de registros a retornar (defecto: 10, máx: 100) |
| `role` | `str` | Filtrar por rol (`admin`, `support`, `user`) |
| `is_active` | `bool` | Filtrar por estado activo/inactivo |

## Ejemplos de peticiones

### GET /users — Listar todos los usuarios

```bash
curl -s http://127.0.0.1:8000/users | python -m json.tool
```

Respuesta:
```json
{
    "message": "Users retrieved successfully",
    "data": []
}
```

### GET /users — Filtrar por rol

```bash
curl -s "http://127.0.0.1:8000/users?role=admin" | python -m json.tool
```

### GET /users — Filtrar por estado activo

```bash
curl -s "http://127.0.0.1:8000/users?is_active=true" | python -m json.tool
```

### GET /users/{user_id} — Obtener usuario por ID

```bash
curl -s http://127.0.0.1:8000/users/1 | python -m json.tool
```

Respuesta:
```json
{
    "message": "User retrieved successfully",
    "data": {
        "id": 1,
        "name": "Test User",
        "email": "test@example.com",
        "role": "admin",
        "is_active": true
    }
}
```

### POST /users — Crear un usuario

```bash
curl -s -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Juan Pérez",
    "email": "juan@example.com",
    "password": "Pass1234",
    "role": "user"
}' | python -m json.tool
```

Respuesta:
```json
{
    "message": "User created successfully",
    "data": {
        "id": 1,
        "name": "Juan Pérez",
        "email": "juan@example.com",
        "role": "user",
        "is_active": true
    }
}
```

### POST /users — Error por correo duplicado

```bash
curl -s -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Otro Usuario",
    "email": "juan@example.com",
    "password": "Pass5678"
}' | python -m json.tool
```

Respuesta:
```json
{
    "detail": "Email 'juan@example.com' already exists"
}
```

## Cabeceras HTTP personalizadas

Todas las respuestas incluyen:

- `X-App-Name: device_systems`
- `X-API-Version: 1.0`

## Estructura del proyecto

```
device_systems/
├── app/
│   ├── __init__.py
│   ├── main.py                  # Punto de entrada de la aplicación
│   ├── routes/
│   │   ├── __init__.py
│   │   └── user_routes.py       # Endpoints CRUD de usuarios
│   └── schemas/
│       ├── __init__.py
│       ├── response_schema.py   # Modelo de respuesta estandarizado
│       └── user_schema.py       # Modelos Pydantic de usuario
├── requirements.txt
└── .venv/                       # Entorno virtual (no incluido en git)
```

## Capturas de Swagger UI

Para ver la documentación interactiva, ejecuta el servidor y abre en tu navegador:

```
http://127.0.0.1:8000/docs
```

Allí podrás:
- Explorar todos los endpoints disponibles
- Probar cada operación directamente desde el navegador
- Ver los esquemas de datos (request/response)
- Observar los códigos de estado HTTP
