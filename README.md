# Prueba Técnica – CRUD + SOLID + Consumo de API

**Candidato:** Fernando Morales  
**User ID API:** G987AG

## 📌 Descripción
Aplicación CRUD con enfoque **SOLID** que:
1. Consume un API externa para obtener registros.
2. Guarda cada respuesta en la base de datos.
3. Ejecuta barridos para mejorar registros con categoría `bad` hasta que todos sean `medium` o `good`.
4. Expone endpoints CRUD y de control.
5. Incluye pruebas unitarias ejecutables vía Docker.

---

## 🛠️ Tecnologías
- **Lenguaje:** Python 3.11
- **Framework:** FastAPI
- **Base de datos:** SQLite (persistencia en volumen)
- **Contenedores:** Docker + Docker Compose
- **Testing:** Pytest

---

## 📂 Estructura del proyecto
- src/
- utils/db.py 
- repositories/record_repository.py # CRUD y consultas a la BD
- services/
- api_service.py # Consumo del API externo
- loader_service.py # Carga inicial de registros
- improvement_service.py # Barridos de mejora
- main.py # Definición de endpoints FastAPI
- tests/
- test_improvement.py # Tests de ImprovementService
- test_api_service.py # Tests de APIService
- test_loader_service.py # Tests de LoaderService
- Dockerfile
- docker-compose.yml
- requirements.txt

---

## Interfaz
   http://localhost:8000/ui/ 

## ⚙️ Variables de entorno
| Variable         | Descripción                                     | Valor por defecto |
|------------------|-------------------------------------------------|-------------------|
| `USER_ID`        | ID de usuario para el API externo               | `G987AG`          |
| `API_BASE_URL`   | URL base del API externo                        | `https://4advance.co/testapi/get.php` |
| `DB_PATH`        | Ruta a la base de datos SQLite                  | `/app/data/app.db`|
| `PYTHONPATH`     | Ruta base del proyecto                          | `/app`            |

---

## 🚀 Ejecución con Docker

## 1. Construir y levantar
```bash
docker compose build
docker compose up -d
```
---

## 2. Endpoints disponibles
| Método | Ruta            | Descripción                              |
| ------ | --------------- | ---------------------------------------- |
| POST   | `/load-initial` | Carga 100 registros desde el API externo |
| POST   | `/improve`      | Ejecuta barridos hasta eliminar `bad`    |
| GET    | `/records`      | Lista todos los registros                |
| POST   | `/records`      | Crea un registro manual                  |
| PUT    | `/records/{id}` | Actualiza un registro                    |
| DELETE | `/records/{id}` | Elimina un registro                      |
| GET    | `/report`       | Métricas finales por categoría           |

---

## 3. cURL

- **Cargar registros iniciales**
    curl -X POST http://localhost:8000/load-initial

- **Mejorar registros bad**
    curl -X POST http://localhost:8000/improve

- **Ver reporte**
    curl http://localhost:8000/report

---

## Tests

**El servicio test en docker-compose ejecuta Pytest con una db temporal**

- **Todos los tests**
    docker compose run --rm test

- **Test específico**
    docker compose run --rm test tests/test_api_service.py
    docker compose run --rm test tests/test_improvement_service.py
    docker compose run --rm test tests/test_loader_service.py

---

## 📊 Ejemplo de reporte final
{
  "total_records": 100,
  "by_category": {
    "medium": 64,
    "good": 36
  }
}

---

## ✍️ Autor 
Fernando Morales – 2025