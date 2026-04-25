import os

HIGHSCORE_FILE = "highscore.txt"


class Score:
    def __init__(self):
        self.current = 0
        self.high = self._load_high()

    def add(self, points=10):
        self.current += points
        if self.current > self.high:
            self.high = self.current
            self._save_high()

    def reset(self):
        self.current = 0

    def _load_high(self):
        if os.path.exists(HIGHSCORE_FILE):
            try:
                with open(HIGHSCORE_FILE, "r") as f:
                    return int(f.read().strip())
            except (ValueError, IOError):
                pass
        return 0

    def _save_high(self):
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(self.high))
