import time, requests

class APIService:
    def __init__(self, base_url:str, user_id:str, max_retries:int=3, backoff:float=0.6):
        self.base_url = base_url
        self.user_id = user_id
        self.max_retries = max_retries
        self.backoff = backoff

    # {"valores":0..100, "category":"bad|medium|good"}
    def fetch(self) -> dict:
        url = f"{self.base_url}?user_id={self.user_id}"
        for i in range(self.max_retries + 1):
            try:
                r = requests.get(url, timeout=5)
                r.raise_for_status()
                data = r.json()
                return data
            except Exception:
                if i == self.max_retries:
                    raise
                time.sleep(self.backoff * (2 ** i))  # exponencial
