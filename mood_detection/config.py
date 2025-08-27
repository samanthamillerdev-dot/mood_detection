#config.py

import os
import psycopg2

# Azure Blob Storage Configuration
AZURE_CONNECTION_STRING = "YOUR_CONNECTION_STRING"
CONTAINER_NAME = "default"

# PostgreSQL Configuration
PG_HOST = os.environ.get("PG_HOST", "localhost")
PG_PORT = os.environ.get("PG_PORT", "5432")
PG_DATABASE = os.environ.get("PG_DATABASE", "mood_detection_db")
PG_USER = os.environ.get("PG_USER", "mood_detection")
PG_PASSWORD = os.environ.get("PG_PASSWORD", "secure_pass123")


# PostgreSQL Connection Function
def get_pg_connection():
    return psycopg2.connect(
        host=PG_HOST,
        port=PG_PORT,
        dbname=PG_DATABASE,
        user=PG_USER,
        password=PG_PASSWORD,
    )
