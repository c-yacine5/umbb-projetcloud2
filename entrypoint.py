import os
import subprocess
import time

import psycopg
from app import initialize_database

for attempt in range(15):
    try:
        initialize_database()
        break
    except psycopg.OperationalError:
        if attempt == 14:
            raise
        time.sleep(2)

port = os.getenv("PORT", "5000")
os.execvp(
    "gunicorn",
    ["gunicorn", "--bind", f"0.0.0.0:{port}", "--workers", "2", "--access-logfile", "-", "app:app"],
)
