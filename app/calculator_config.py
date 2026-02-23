import os
from dotenv import load_dotenv

class Config:
    def __init__(self):
        load_dotenv()
        self.history_file = os.getenv("HISTORY_FILE", "history.csv")
