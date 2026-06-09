import json
from pathlib import Path


class HighScoreManager:
    def __init__(self):
        self.file_path = Path("highscore.json")
        self.high_score = self.load_high_score()

    def load_high_score(self):
        if not self.file_path.exists():
            return 0

        try:
            with open(self.file_path, "r") as file:
                data = json.load(file)
                return data.get("high_score", 0)
        except:
            return 0

    def save_high_score(self, score):
        if score > self.high_score:
            self.high_score = score

            with open(self.file_path, "w") as file:
                json.dump({"high_score": self.high_score}, file)