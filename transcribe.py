"""
תמלול הקלטות בעברית באמצעות faster-whisper
Transcription of Hebrew audio recordings using faster-whisper
"""

import argparse
import sys
from pathlib import Path
from faster_whisper import WhisperModel

def transcribe_audio(
    audio_path: str,
    model_name: str = "Systran/faster-whisper-large-v3",
    device: str = "auto",
    compute_type: str = "auto",
    language: str = "he",
    output_file: str = None
):
    """
    מבצע תמלול של הקלטה בעברית
    
    Args:
        audio_path: נתיב לקובץ האודיו
        model_name: שם המודל לשימוש
        device: התקן לביצוע (cpu/cuda/auto)
        compute_type: סוג חישוב (float16/int8/auto)
        language: שפת האודיו (he = עברית)
        output_file: קובץ פלט לשמירת התמלול (אופציונלי)
    """
    print(f"טוען מודל: {model_name}...")
    print(f"Loading model: {model_name}...")
    
    # טעינת המודל
    model = WhisperModel(
        model_name,
        device=device,
        compute_type=compute_type
    )
    
    print(f"מתמלל את הקובץ: {audio_path}")
    print(f"Transcribing file: {audio_path}")
    
    # ביצוע תמלול
    segments, info = model.transcribe(
        audio_path,
        language=language,
        beam_size=5
    )
    
    print(f"\nזוהתה שפה: {info.language} (הסתברות: {info.language_probability:.2f})")
    print(f"Detected language: {info.language} (probability: {info.language_probability:.2f})")
    
    # איסוף כל הקטעים
    transcript = []
    print("\nתמלול:")
    print("Transcription:")
    print("-" * 50)
    
    for segment in segments:
        text = segment.text.strip()
        transcript.append(text)
        print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {text}")
    
    full_text = " ".join(transcript)
    
    print("-" * 50)
    print(f"\nתמלול מלא:")
    print(f"Full transcription:")
    print(full_text)
    
    # שמירה לקובץ אם צוין
    if output_file:
        output_path = Path(output_file)
        output_path.write_text(full_text, encoding='utf-8')
        print(f"\nהתמלול נשמר ל: {output_file}")
        print(f"Transcription saved to: {output_file}")
    
    return full_text

def main():
    parser = argparse.ArgumentParser(
        description="תמלול הקלטות בעברית באמצעות faster-whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
דוגמאות שימוש / Usage examples:
  python transcribe.py audio.wav
  python transcribe.py video.mp4 -o output.txt
  python transcribe.py audio.mp3 -o output.txt
  python transcribe.py video.mp4 --device cuda --compute-type float16
        """
    )
    
    parser.add_argument(
        "audio_file",
        type=str,
        help="נתיב לקובץ האודיו/וידאו / Path to audio/video file"
    )
    
    parser.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="קובץ פלט לשמירת התמלול / Output file for transcription"
    )
    
    parser.add_argument(
        "--model",
        type=str,
        default="Systran/faster-whisper-large-v3",
        help="שם המודל לשימוש / Model name to use"
    )
    
    parser.add_argument(
        "--device",
        type=str,
        default="auto",
        choices=["auto", "cpu", "cuda"],
        help="התקן לביצוע / Device to use"
    )
    
    parser.add_argument(
        "--compute-type",
        type=str,
        default="auto",
        choices=["auto", "int8", "int8_float16", "int16", "float16", "float32"],
        help="סוג חישוב / Compute type"
    )
    
    parser.add_argument(
        "--language",
        type=str,
        default="he",
        help="שפת האודיו (he = עברית) / Audio language (he = Hebrew)"
    )
    
    args = parser.parse_args()
    
    # בדיקה שקובץ האודיו/וידאו קיים
    audio_path = Path(args.audio_file)
    if not audio_path.exists():
        print(f"שגיאה: הקובץ {args.audio_file} לא נמצא")
        print(f"Error: File {args.audio_file} not found")
        sys.exit(1)
    
    try:
        transcribe_audio(
            audio_path=str(audio_path),
            model_name=args.model,
            device=args.device,
            compute_type=args.compute_type,
            language=args.language,
            output_file=args.output
        )
    except Exception as e:
        print(f"שגיאה במהלך התמלול: {e}")
        print(f"Error during transcription: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
