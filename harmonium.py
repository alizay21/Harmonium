import numpy as np
import sounddevice as sd
import threading
from pynput import keyboard

# ─── Audio Settings ───────────────────────────────────────────────
SAMPLE_RATE = 44100
DURATION = 1.2       # seconds each note plays
VOLUME = 0.4

# ─── Harmonium Note Frequencies ───────────────────────────────────
# Using Indian classical note names: Sa Re Ga Ma Pa Dha Ni Sa
# Middle octave (row: A S D F G H J K L)
# Upper octave  (row: Q W E R T Y U I O)

NOTE_FREQUENCIES = {
    # Middle octave — home row
    'a': 261.63,  # Sa  (C4)
    's': 293.66,  # Re  (D4)
    'd': 329.63,  # Ga  (E4)
    'f': 349.23,  # Ma  (F4)
    'g': 392.00,  # Pa  (G4)
    'h': 440.00,  # Dha (A4)
    'j': 493.88,  # Ni  (B4)
    'k': 523.25,  # Sa  (C5)
    'l': 587.33,  # Re  (D5)

    # Upper octave — top row
    'q': 523.25,  # Sa  (C5)
    'w': 587.33,  # Re  (D5)
    'e': 659.25,  # Ga  (E5)
    'r': 698.46,  # Ma  (F5)
    't': 783.99,  # Pa  (G5)
    'y': 880.00,  # Dha (A5)
    'u': 987.77,  # Ni  (B5)
    'i': 1046.50, # Sa  (C6)
    'o': 1174.66, # Re  (D6)

    # Lower octave — bottom row
    'z': 130.81,  # Sa  (C3)
    'x': 146.83,  # Re  (D3)
    'c': 164.81,  # Ga  (E3)
    'v': 174.61,  # Ma  (F3)
    'b': 196.00,  # Pa  (G3)
    'n': 220.00,  # Dha (A3)
    'm': 246.94,  # Ni  (B3)
}

NOTE_NAMES = {
    261.63: 'Sa', 293.66: 'Re', 329.63: 'Ga', 349.23: 'Ma',
    392.00: 'Pa', 440.00: 'Dha', 493.88: 'Ni', 523.25: 'Sa',
    587.33: 'Re', 659.25: 'Ga', 698.46: 'Ma', 783.99: 'Pa',
    880.00: 'Dha', 987.77: 'Ni', 1046.50: 'Sa', 1174.66: 'Re',
    130.81: 'Sa', 146.83: 'Re', 164.81: 'Ga', 174.61: 'Ma',
    196.00: 'Pa', 220.00: 'Dha', 246.94: 'Ni',
}

# ─── Harmonium Sound Synthesis ────────────────────────────────────
def generate_harmonium_tone(frequency, duration=DURATION, volume=VOLUME):
    """
    Generates a harmonium-like tone using additive synthesis.
    A harmonium has a reed quality — we simulate this with harmonics.
    """
    t = np.linspace(0, duration, int(SAMPLE_RATE * duration), endpoint=False)

    # Fundamental + harmonics (reed instrument character)
    wave = (
        1.00 * np.sin(2 * np.pi * frequency * 1 * t) +   # fundamental
        0.50 * np.sin(2 * np.pi * frequency * 2 * t) +   # 2nd harmonic
        0.25 * np.sin(2 * np.pi * frequency * 3 * t) +   # 3rd harmonic
        0.12 * np.sin(2 * np.pi * frequency * 4 * t) +   # 4th harmonic
        0.06 * np.sin(2 * np.pi * frequency * 5 * t) +   # 5th harmonic
        0.03 * np.sin(2 * np.pi * frequency * 6 * t)     # 6th harmonic
    )

    # Envelope: quick attack, sustain, gentle release
    attack_samples  = int(0.02 * SAMPLE_RATE)
    release_samples = int(0.25 * SAMPLE_RATE)
    sustain_samples = len(t) - attack_samples - release_samples

    envelope = np.concatenate([
        np.linspace(0, 1, attack_samples),
        np.ones(sustain_samples),
        np.linspace(1, 0, release_samples)
    ])

    wave = wave * envelope * volume

    # Normalize
    max_val = np.max(np.abs(wave))
    if max_val > 0:
        wave = wave / max_val * volume

    return wave.astype(np.float32)

# ─── Play note in a background thread ─────────────────────────────
def play_note(frequency):
    def _play():
        tone = generate_harmonium_tone(frequency)
        sd.play(tone, samplerate=SAMPLE_RATE)
        # Don't block — let it play and finish naturally
    thread = threading.Thread(target=_play, daemon=True)
    thread.start()

# ─── Key Press Handler ────────────────────────────────────────────
pressed_keys = set()

def on_press(key):
    try:
        char = key.char.lower() if key.char else None
        if char and char in NOTE_FREQUENCIES and char not in pressed_keys:
            pressed_keys.add(char)
            freq = NOTE_FREQUENCIES[char]
            note = NOTE_NAMES.get(freq, '?')
            print(f"  🎵  [{char.upper()}]  →  {note}  ({freq:.1f} Hz)")
            play_note(freq)
    except AttributeError:
        pass  # Special keys like Shift, Ctrl — ignore

def on_release(key):
    try:
        char = key.char.lower() if key.char else None
        if char:
            pressed_keys.discard(char)
    except AttributeError:
        # Check for Escape key to quit
        if key == keyboard.Key.esc:
            print("\n  🛑  Esc pressed — stopping harmonium. Goodbye!\n")
            return False  # Stops the listener

# ─── Main ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n" + "═" * 50)
    print("       🎹  LAPTOP HARMONIUM  🎹")
    print("═" * 50)
    print()
    print("  KEY LAYOUT:")
    print("  Z X C V B N M     →  Lower octave (Sa Re Ga...)")
    print("  A S D F G H J K L →  Middle octave (Sa Re Ga...)")
    print("  Q W E R T Y U I O →  Upper octave  (Sa Re Ga...)")
    print()
    print("  Press any mapped key to play a note.")
    print("  Works even when this window is minimized!")
    print("  Press  ESC  to quit.")
    print()
    print("─" * 50)
    print("  Listening... 🎵")
    print("─" * 50 + "\n")

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()