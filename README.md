# Todo List App

API REST de gestión de tareas con panel visual interactivo. El backend expone endpoints para crear, leer, actualizar y eliminar tareas; el frontend consume esa API y muestra los datos en una interfaz web.

## Stack

| Capa | Tecnología |
|---|---|
| API | Python 3.12 · FastAPI 0.110+ |
| Base de datos | SQLite (módulo `sqlite3` estándar) |
| Validación | Pydantic v2 |
| Frontend | Streamlit 1.32+ |
| Tests | pytest 8+ |

## Estructura del proyecto

```
proyect_2/
├── backend/
│   ├── app/
│   │   ├── database.py     # Conexión SQLite y creación de tabla
│   │   ├── models.py       # Esquemas Pydantic (request/response)
│   │   ├── crud.py         # Operaciones de base de datos
│   │   └── routes/
│   │       └── todos.py    # Endpoints REST
│   │   └── main.py         # App FastAPI + CORS + lifespan
│   ├── tests/
│   │   ├── conftest.py     # Fixtures: BD aislada por test
│   │   └── test_todos.py   # Tests por endpoint
│   ├── requirements.txt
│   └── run.py              # Punto de entrada del servidor
└── frontend/
    ├── api_client.py       # Cliente HTTP hacia la API
    ├── app.py              # Interfaz Streamlit
    └── requirements.txt
```

## Requisitos previos

- Python 3.12 o superior
- pip

## Instalación

Instala las dependencias de cada capa por separado:

```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend (en otra terminal o después)
cd frontend
pip install -r requirements.txt
```

## Cómo ejecutar

El proyecto necesita dos procesos corriendo en paralelo.

**Terminal 1 — API (puerto 8000):**
```bash
cd backend
python run.py
```

**Terminal 2 — Frontend (puerto 8501):**
```bash
cd frontend
streamlit run app.py --server.headless true
```

Abre **http://localhost:8501** en el navegador.

> La API debe estar corriendo antes de abrir el frontend. Si Streamlit no puede conectar con la API, muestra un mensaje de error en pantalla.

## Endpoints de la API

Base URL: `http://localhost:8000`

| Método | Ruta | Descripción | Parámetros |
|---|---|---|---|
| `GET` | `/api/todos` | Lista todas las tareas | `?status=pending` o `?status=done` (opcional) |
| `GET` | `/api/todos/{id}` | Devuelve una tarea | — |
| `POST` | `/api/todos` | Crea una tarea | Body: `title`, `description` (obligatorios) |
| `PATCH` | `/api/todos/{id}` | Actualiza una tarea | Body: `title`, `description`, `status` (opcionales) |
| `DELETE` | `/api/todos/{id}` | Elimina una tarea | — |

Documentación interactiva disponible en **http://localhost:8000/docs** mientras el servidor esté activo.

### Ejemplo de uso

```bash
# Crear una tarea
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Comprar leche", "description": "Entera, 2 litros"}'

# Listar solo las pendientes
curl http://localhost:8000/api/todos?status=pending

# Marcar como completada
curl -X PATCH http://localhost:8000/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "done"}'
```

## Tests

Los tests usan una base de datos SQLite temporal aislada por cada test, sin afectar datos reales.

```bash
cd backend
python -m pytest tests/ -v
```

Cobertura actual: **11 tests** (happy path + casos de error por endpoint).
