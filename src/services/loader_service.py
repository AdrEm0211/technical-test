from src.repositories.record_repository import RecordRepository
from src.services.api_service import APIService

class LoaderService:
    def __init__(self, api:APIService, repo:RecordRepository):
        self.api = api
        self.repo = repo

    def run_initial(self, count:int=100) -> int:
        saved = 0
        for _ in range(count):
            data = self.api.fetch()
            self.repo.create(data["value"], data["category"])
            saved += 1
        return saved
