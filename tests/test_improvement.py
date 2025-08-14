from src.services.improvement_service import ImprovementService
from src.repositories.record_repository import RecordRepository
from src.utils.db import init_db

class FakeAPI:
    def __init__(self, seq): self.seq = iter(seq)
    def fetch(self): return next(self.seq)

def test_bad_to_medium(tmp_path, monkeypatch):
    # usar DB temporal
    monkeypatch.setenv("DB_PATH", str(tmp_path / "t.db"))
    init_db()
    repo = RecordRepository()
    rid = repo.create(10, "bad")
    api = FakeAPI([{"value": 70, "category": "medium"}])
    service = ImprovementService(api, repo)
    out = service.sweep_until_no_bad()
    rows = repo.list()
    assert rows[0][2] == "medium"
    assert out["sweeps"] == 1
