import os
import subprocess

def convert_wav_to_mp3():
    # Get all files in the current directory
    files = [f for f in os.listdir('.') if f.endswith('.wav')]
    
    if not files:
        print("No .wav files found.")
        return

    print(f"Found {len(files)} .wav files. Starting conversion...")

    for filename in files:
        mp3_filename = filename[:-4] + ".mp3"
        print(f"Converting '{filename}' to '{mp3_filename}'...")
        
        # ffmpeg command
        # -i input
        # -vn disable video (just in case)
        # -ar 44100 set audio sampling rate (optional but good)
        # -ac 2 set number of audio channels (stereo)
        # -b:a 192k set audio bitrate
        # -y overwrite output file without asking
        command = [
            "ffmpeg",
            "-i", filename,
            "-vn",
            "-ar", "44100",
            "-ac", "2",
            "-b:a", "192k",
            "-y",
            mp3_filename
        ]
        
        try:
            subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"Successfully converted: {mp3_filename}")
        except subprocess.CalledProcessError as e:
            print(f"Error converting {filename}: {e}")

if __name__ == "__main__":
    convert_wav_to_mp3()
