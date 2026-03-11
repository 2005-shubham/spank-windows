# Windows-Slap-Response (Spank-Windows)

A Python-based Windows alternative to the macOS 'spank' repository. Since most Windows laptops lack a high-sensitivity accelerometer, this script uses **Real-time Audio Analysis** to trigger responses based on physical impact sounds (slaps/thumps).

## Features
- **RMS Intensity Detection:** Uses `sounddevice` to monitor microphone input levels.
- **Randomized Responses:** Cycles through a pool of audio files for variety.
- **Adjustable Sensitivity:** Customizable threshold and cooldown to prevent false triggers.

## Requirements
- Python 3.x
- Libraries: `sounddevice`, `numpy`

## Setup
1. Install dependencies:
   ```bash
   pip install sounddevice numpy
   
2. Place your desired .wav response files in the root directory.

3. Update the SOUND_POOL list in sound_trigger.py with your filenames.

4. Run the script:
   ```bash
   python sound_trigger.py
