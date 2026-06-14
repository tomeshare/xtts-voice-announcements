from TTS.api import TTS
import os

# katalog wyjściowy
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# inicjalizacja modelu (tylko raz!)
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

speaker_wav = "sample.wav"

# lista komunikatów
messages = {
    #"drzwi_zewnetrzne_zostaly_otwarte": "Drzwi zewnętrzne zostały otwarte",
    #"drzwi_zewnetrzne_zostaly_zamkniete": "Drzwi zewnętrzne zostały zamknięte",
    #"czajnik_start": "Rozpoczynam proces gwałtownego zwiększania energii kinetycznej cząsteczek tlenku diwodoru",
    #"czajnik_gotowy": "Woda osiągnęła stan wrzenia. Można rozpocząć proces parzenia",
    #"tryb_dzienny_zostal_aktywowany": "Tryb dzienny został aktywowany",
    #"tryb_nocny_aktywowany": "Tryb nocny został aktywowany",
    "tryb_wieczorny_zostal_aktywowany": "Tryb wieczorny został aktywowany",
   
   }



for key, text in messages.items():
    temp_wav = f"{key}.wav"
    output_mp3 = os.path.join(OUTPUT_DIR, f"{key}.mp3")

    print(f"Generuję: {output_mp3}")

    # generuj WAV (tymczasowy)
    tts.tts_to_file(
        text=text,
        speaker_wav=speaker_wav,
        language="pl",
        file_path=temp_wav
    )

    # konwersja do MP3
    os.system(f'afconvert -f mp4f -d aac "{temp_wav}" "{output_mp3}"')

    # usuń WAV
    os.remove(temp_wav)

print("done...")