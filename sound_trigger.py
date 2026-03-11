import sounddevice as sd
import numpy as np
import winsound
import time
import os
import random

# --- CONFIGURATION ---
THRESHOLD = 20.0  # Adjust based on your desk environment
COOLDOWN = 1.0    # Seconds to wait before the next reaction
# Add your audio file names here
SOUND_POOL = ["audio_sexy_00.wav", "audio_sexy_58.wav", "audio_sexy_59.wav"]

last_played = 0

def play_random_response():
    """Selects and plays a random sound from the pool."""
    global last_played
    
    # Filter only the files that actually exist in your folder
    available_sounds = [s for s in SOUND_POOL if os.path.exists(s)]
    
    if available_sounds:
        selected_audio = random.choice(available_sounds)
        print(f"📢 Reaction Triggered: {selected_audio}")
        winsound.PlaySound(selected_audio, winsound.SND_FILENAME | winsound.SND_ASYNC)
    else:
        print("⚠️ No valid audio files found from the pool! Playing beep.")
        winsound.Beep(1000, 500)

def callback(indata, frames, time_info, status):
    """Monitors mic input for sudden spikes (slaps)."""
    global last_played
    volume_norm = np.linalg.norm(indata) * 10
    
    if volume_norm > THRESHOLD and (time.time() - last_played) > COOLDOWN:
        print(f"💥 Slap Detected! Intensity: {volume_norm:.2f}")
        last_played = time.time()
        play_random_response()

print("--- 💻 MULTI-SOUND SPANK ACTIVE ---")
print(f"Monitoring... Make sure your .wav files are in the folder.")

try:
    with sd.InputStream(callback=callback, channels=1, samplerate=44100):
        while True:
            sd.sleep(100)
except Exception as e:
    print(f"An error occurred: {e}")
except KeyboardInterrupt:
    print("\nSystem deactivated.")