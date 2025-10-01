from pydub import AudioSegment
from pathlib import Path
import natsort

# FFmpeg configuration
ffmpeg_path = Path(r"D:\Programming\radio\ffmpeg-8.0-essentials_build\bin\ffmpeg.exe")
ffprobe_path = Path(r"D:\Programming\radio\ffmpeg-8.0-essentials_build\bin\ffprobe.exe")
AudioSegment.converter = str(ffmpeg_path)
AudioSegment.ffprobe = str(ffprobe_path)

# Folder paths
input_folder = Path(r"D:\Personal\study\Deutsch\Books\spektrum_a1_cd1")
output_file = input_folder / "merged_audio.mp3"

# Supported formats
extensions = (".mp3", ".wav", ".m4a")
silent_segment = AudioSegment.silent(duration=1000)
combined = AudioSegment.empty()

# Get files and sort them
files = [f for f in natsort.natsorted(input_folder.iterdir()) if f.suffix.lower() in extensions]

print(f"Found {len(files)} files, starting merge...")

for idx, file_path in enumerate(files, 1):
    if not file_path.is_file():
        continue
    try:
        # Convert Path object to string for ffmpeg
        audio = AudioSegment.from_file(str(file_path))
        combined += audio + silent_segment
        print(f"[{idx}/{len(files)}] Processed: {file_path.name}")
    except Exception as e:
        print(f"[{idx}/{len(files)}] Failed to process: {file_path.name}, Reason: {e}")

combined.export(str(output_file), format="mp3")
print(f"Merge complete! Output file: {output_file}")