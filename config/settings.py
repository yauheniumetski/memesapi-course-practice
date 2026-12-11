import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv('BASE_URL')
API_NAME = os.getenv('API_NAME')
API_TOKEN = os.getenv('API_TOKEN')
