from pathlib import Path
from dotenv import load_dotenv
import os

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = PROJECT_ROOT / "config.env"
load_dotenv(ENV_FILE, override=True)


class ConfigReader:
    @staticmethod
    def get_base_url():
        return os.getenv("BASE_URL")

    @staticmethod
    def get_browser():
        return os.getenv("BROWSER", "chrome")

    @staticmethod
    def get_login_page_title():
        return os.getenv("LOGIN_PAGE_TITLE")

    @staticmethod
    def get_home_page_title():
        return os.getenv("HOME_PAGE_TITLE")
