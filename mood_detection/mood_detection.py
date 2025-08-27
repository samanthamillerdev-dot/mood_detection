#mood_detection.py

import os
import datetime
import pydub
from db_manager import insert_audio_metadata, get_blob_url_by_mood
from azure_manager import ensure_container_exists, upload_to_blob

class MoodDetection:
    def __init__(self):
        pass

    @staticmethod
    def get_audio_duration(file_path):
        audio = pydub.AudioSegment.from_file(file_path)
        return len(audio) / 1000

    @staticmethod
    def store_audio(file_path):
        if not file_path.lower().endswith((".wav", ".mp3")):
            print("Invalid file format. Please provide a .wav or .mp3 file.")
            return

        if MoodDetection.get_audio_duration(file_path) > 30:
            print("The audio duration exceeds 30 seconds. Please provide a shorter audio.")
            return

        ensure_container_exists()
        blob_url = upload_to_blob(file_path)
        insert_audio_metadata(os.path.basename(file_path), blob_url)
        print(f"Stored {file_path} successfully!")

    @staticmethod
    def determine_mood_by_time():
        current_hour = datetime.datetime.now().hour
        if 0 <= current_hour < 12:
            return "Happy/Calm"
        elif 12 <= current_hour < 18:
            return "Happy/Sad"
        else:
            return "Calm/Sad"

    @staticmethod
    def retrieve_audio():
        mood = MoodDetection.determine_mood_by_time()
        print(mood)
        blob_url = get_blob_url_by_mood(mood)
        if not blob_url:
            return "No audio file found for the current mood."
        return f"Audio file for the mood '{mood}': {blob_url}"

if __name__ == "__main__":
    mood_detector = MoodDetection()
    file_path = input("Please enter the path to your audio file: ")

    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        exit(1)

    mood_detector.store_audio(file_path)
    audio_info = mood_detector.retrieve_audio()
    print(audio_info)
