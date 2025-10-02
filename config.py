import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv('BASE_URL', 'https://opme.orizon.com.br')
LOGIN_PAGE = os.getenv('LOGIN_PAGE', '/TSNMVC/Account/Login')
USERNAME = os.getenv('USERNAME', '')
PASSWORD = os.getenv('PASSWORD', '')
HEADLESS = os.getenv('HEADLESS', 'true').lower() == 'true'
OUTPUT_DIR = os.getenv('OUTPUT_DIR', 'data')