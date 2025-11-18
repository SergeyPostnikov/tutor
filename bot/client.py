class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    async def register_student(self, first_name: str, last_name: str) -> dict:
        pass

    async def add_score(self, student_id: int, subject: str, score: int) -> dict:
        pass

    async def get_scores(self, student_id: int) -> dict:
        pass
