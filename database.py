from pathlib import Path

import mysql.connector
from dotenv import dotenv_values


ENV_FILE = Path(__file__).with_name(".env")
REQUIRED_SETTINGS = ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME")


def get_connection():
    settings = dotenv_values(ENV_FILE)
    missing_settings = [
        setting
        for setting in REQUIRED_SETTINGS
        if not settings.get(setting) or not settings[setting].strip()
    ]
    if missing_settings:
        raise RuntimeError(
            "Missing required database settings in .env: "
            + ", ".join(missing_settings)
        )

    return mysql.connector.connect(
        host=settings["DB_HOST"].strip(),
        user=settings["DB_USER"].strip(),
        password=settings["DB_PASSWORD"],
        database=settings["DB_NAME"].strip(),
    )
