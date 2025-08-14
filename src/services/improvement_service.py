from collections import Counter
from src.repositories.record_repository import RecordRepository
from src.services.api_service import APIService

class ImprovementService:
    def __init__(self, api:APIService, repo:RecordRepository):
        self.api = api
        self.repo = repo

    def sweep_until_no_bad(self) -> dict:
        sweeps = 0
        improvement_calls = 0
        evolution = []

        while True:
            bad_list = self.repo.list_bad()
            if not bad_list:
                break
            sweeps += 1

            for rid, _, _ in bad_list:
                new = self.api.fetch()
                improvement_calls += 1
                if new["category"] in ("medium", "good"):
                    self.repo.update(rid, new["value"], new["category"])

            # snapshot de categorías luego de cada barrido
            rows = self.repo.list()
            counts = Counter([row[2] for row in rows]) 
            evolution.append(dict(counts))

        return {
            "sweeps": sweeps,
            "improvement_calls": improvement_calls,
            "evolution": evolution
        }
