import os
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = os.getenv("DATA_PATH", "data/leads.csv")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")