# תמלול בעברית עם Faster Whisper

פרויקט לתמלול הקלטות בעברית באמצעות מודל **Systran/faster-whisper-large-v3**.

## התקנה / Installation

1. התקן את התלויות:
```bash
pip install -r requirements.txt
```

## שימוש / Usage

### תמלול בסיסי:
```bash
python transcribe.py audio.wav
python transcribe.py video.mp4
```

### שמירת התמלול לקובץ:
```bash
python transcribe.py audio.wav -o transcription.txt
```

### שימוש ב-GPU (אם זמין):
```bash
python transcribe.py audio.wav --device cuda --compute-type float16
```

### אפשרויות נוספות:
```bash
python transcribe.py audio.wav --help
```

## פורמטים נתמכים

הסקריפט תומך בפורמטי אודיו ווידאו נפוצים:
- WAV
- MP3
- M4A
- MP4 (וידאו ואודיו)
- FLAC
- ועוד...

## הערות

- בפעם הראשונה, המודל יורד אוטומטית (גודל ~3GB)
- התמלול מתבצע בעברית (hebrew)
- המודל מזהה אוטומטית את השפה

## Hebrew Transcription with Faster Whisper

Project for transcribing Hebrew audio recordings using the **Systran/faster-whisper-large-v3** model.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic transcription:
```bash
python transcribe.py audio.wav
python transcribe.py video.mp4
```

### Save transcription to file:
```bash
python transcribe.py audio.wav -o transcription.txt
```

### Use GPU (if available):
```bash
python transcribe.py audio.wav --device cuda --compute-type float16
```

### Additional options:
```bash
python transcribe.py audio.wav --help
```

## Supported Formats

The script supports common audio and video formats:
- WAV
- MP3
- M4A
- MP4 (video and audio)
- FLAC
- And more...

## Notes

- On first run, the model will be downloaded automatically (~3GB)
- Transcription is performed in Hebrew
- The model automatically detects the language
