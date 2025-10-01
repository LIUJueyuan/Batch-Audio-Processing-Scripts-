import os
import natsort

# Folder path (change this to the path where your audio files are located)
folder = r"D:\Personal\study\Deutsch\Books\spektrum_a1_cd1"

# Supported audio formats
extensions = (".mp3", ".wav", ".m4a")

# Get audio files from the folder and sort them naturally
files = [f for f in natsort.natsorted(os.listdir(folder)) if f.endswith(extensions)]

print(f"Found {len(files)} audio files, starting rename process...")

for idx, file_name in enumerate(files, 1):
    old_path = os.path.join(folder, file_name)
    # Keep the original extension
    ext = os.path.splitext(file_name)[1]
    # Generate names like 01.mp3, 02.wav...
    new_name = f"{idx:02d}{ext}"
    new_path = os.path.join(folder, new_name)
    
    os.rename(old_path, new_path)
    print(f"{file_name} -> {new_name}")

print("Renaming complete!")