import os
from dotenv import load_dotenv 
load_dotenv()
DB_NAME = os.getenv("DB_NAME", "careerpilot.db")
SECRET_KEY = os.getenv("SECRET_KEY", "careerpilot_secret")