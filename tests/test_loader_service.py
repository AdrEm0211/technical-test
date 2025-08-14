import os
from src.services.loader_service import LoaderService
from src.repositories.record_repository import RecordRepository
from src.utils.db import init_db

class FakeAPI:
    """Simula la API externa y cuenta cuántas veces fue llamada."""
    def __init__(self, value=70, category="medium"):
        self.value = value
        self.category = category
        self.calls = 0

    def fetch(self):
        self.calls += 1
        return {"value": self.value, "category": self.category}

def test_run_initial_inserts_exact_count(tmp_path, monkeypatch):
    # 1) DB temporal
    monkeypatch.setenv("DB_PATH", str(tmp_path / "loader_test.db"))
    init_db()

    # 2) Repo y API fake
    repo = RecordRepository()
    api = FakeAPI(value=85, category="medium")

    # 3) Ejecutar carga inicial con N
    N = 5
    loader = LoaderService(api, repo)
    saved = loader.run_initial(N)

    # 4) Verificaciones
    rows = repo.list()
    assert saved == N
    assert len(rows) == N
    assert api.calls == N                    # se llamó N veces a la API
    # Todas las filas con la categoría que simulamos
    assert all(r[2] == "medium" for r in rows)  # índice 2 = category
