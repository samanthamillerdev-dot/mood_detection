#cli.py

import psycopg2
import argparse
from mood_detection import MoodDetection
from config import PG_DATABASE, PG_USER, PG_PASSWORD

def create_database():
    try:
        conn = psycopg2.connect(dbname='postgres', user='postgres', password='your-postgres-password')
        conn.autocommit = True
        cur = conn.cursor()

        cur.execute(f"CREATE DATABASE {PG_DATABASE};")

        conn.close()

        conn = psycopg2.connect(dbname=PG_DATABASE, user='postgres', password='your-postgres-password')
        cur = conn.cursor()

        cur.execute(f"CREATE ROLE {PG_USER} WITH LOGIN SUPERUSER PASSWORD '{PG_PASSWORD}';")
        conn.commit()

        cur.execute(f"GRANT ALL PRIVILEGES ON DATABASE {PG_DATABASE} TO {PG_USER};")
        conn.commit()

        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS audio_metadata (
                id SERIAL PRIMARY KEY,
                filename TEXT NOT NULL,
                upload_time TIMESTAMP NOT NULL,
                blob_url TEXT NOT NULL
            )
            """
        )
        conn.commit()

        conn.close()
        print(f"Database '{PG_DATABASE}' created, and role '{PG_USER}' granted privileges.")
    except Exception as e:
        print(f"Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="Store or retrieve audio based on mood.")
    parser.add_argument("action", choices=["store", "retrieve", "create_database"], help="Action to perform")
    parser.add_argument("file_path", nargs='?', type=str, help="Path to the audio file")

    args = parser.parse_args()

    mood_detector = MoodDetection()

    if args.action == "create_database":
        create_database()
    elif args.action == "store":
        mood_detector.store_audio(args.file_path)
    elif args.action == "retrieve":
        audio_info = mood_detector.retrieve_audio()
        print(audio_info)

if __name__ == "__main__":
    main()
