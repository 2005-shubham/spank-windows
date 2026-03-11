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