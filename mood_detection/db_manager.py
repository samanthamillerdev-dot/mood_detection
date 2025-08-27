#db_manager.py

from contextlib import contextmanager
from config import get_pg_connection
import datetime


@contextmanager
def database_connection():
    conn = get_pg_connection()
    try:
        yield conn
    finally:
        conn.close()



def insert_audio_metadata(filename, blob_url):
    with database_connection() as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO audio_metadata (filename, upload_time, blob_url) VALUES (%s, %s, %s)",
            (filename, datetime.datetime.now(), blob_url),
        )
        conn.commit()


def get_blob_url_by_mood(mood):
    with database_connection() as conn:
        c = conn.cursor()
        current_date = datetime.datetime.now().date()

        if mood == "Happy/Calm":
            time_start = datetime.datetime.combine(current_date, datetime.time(0, 0))
            time_end = datetime.datetime.combine(
                current_date, datetime.time(11, 59, 59)
            )
        elif mood == "Happy/Sad":
            time_start = datetime.datetime.combine(current_date, datetime.time(12, 0))
            time_end = datetime.datetime.combine(
                current_date, datetime.time(17, 59, 59)
            )
        else:
            time_start = datetime.datetime.combine(current_date, datetime.time(18, 0))
            time_end = datetime.datetime.combine(
                current_date + datetime.timedelta(days=1), datetime.time(6, 0)
            )

        c.execute(
            "SELECT blob_url FROM audio_metadata WHERE upload_time BETWEEN %s AND %s ORDER BY upload_time DESC LIMIT 1",
            (time_start, time_end),
        )
        result = c.fetchone()
        return result[0] if result else None
