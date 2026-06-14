# XTTS - szybki start

Skrypt generuje komunikaty glosowe na bazie zalaczonej probki glosu (`sample.wav`) i zapisuje je jako MP3 w katalogu `output/`.

## Wymagania

- Python 3.12
- plik `sample.wav` w katalogu projektu
- macOS (w kodzie jest `afconvert` do MP3)

## Uruchomienie

1. Wejdz do katalogu projektu.
2. Utworz i aktywuj wirtualne srodowisko.
3. Zainstaluj zaleznosci.
4. Uruchom skrypt.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python generate.py
```

Wyniki znajdziesz w `output/`.

## Edycja komunikatow

Teksty zmieniasz w slowniku `messages` w pliku `generate.py`.
Nazwa klucza jest nazwa pliku MP3, np. `alarm` -> `output/alarm.mp3`.

## Najczestszy blad

`ModuleNotFoundError: No module named 'TTS'` oznacza zwykle uruchomienie zlego Pythona.

Uruchamiaj zawsze po aktywacji `.venv`:

```bash
source .venv/bin/activate
python generate.py
```

Jesli pojawi sie blad `ImportError: Coqui TTS requires the PyTorch and Torchaudio libraries`, doinstaluj:

```bash
python -m pip install torch==2.11.0 torchaudio==2.11.0
```
