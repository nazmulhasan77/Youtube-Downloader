import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DEBUG = os.getenv('DEBUG', 'False') == 'True'
    DOWNLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'downloads')
    ALLOWED_EXTENSIONS = {'mp4', 'mkv', 'webm', 'mp3', 'wav', 'm4a'}
    MAX_RETRIES = 3
