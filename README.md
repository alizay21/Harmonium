🎹 Laptop Harmonium

Turn your laptop keyboard into a playable Indian Classical Harmonium using Python.

This project maps your keyboard keys to musical notes (Sa Re Ga Ma Pa Dha Ni) across three octaves and generates harmonium-like sound using real-time audio synthesis.

✨ Features
🎵 3 Octaves (Lower, Middle, Upper)
🎶 Indian Classical Notes (Sa Re Ga Ma Pa Dha Ni)
🔊 Real-time audio generation
🎼 Harmonic layering for authentic harmonium tone
🧵 Multi-threaded playback (smooth performance)
⌨️ Works even when the window is minimized
🛑 Press ESC to exit
🎹 Key Layout
Lower Octave
Z  X  C  V  B  N  M
Sa Re Ga Ma Pa Dha Ni
Middle Octave
A  S  D  F  G  H  J  K  L
Sa Re Ga Ma Pa Dha Ni Sa Re
Upper Octave
Q  W  E  R  T  Y  U  I  O
Sa Re Ga Ma Pa Dha Ni Sa Re
🧠 How It Works

The program uses:

NumPy → To generate sine waves
SoundDevice → To play audio
Pynput → To detect keyboard presses
Threading → For non-blocking note playback
🎶 Sound Synthesis

The harmonium tone is generated using:

Fundamental frequency
Multiple harmonics (2nd–6th)
Attack–Sustain–Release envelope
Volume normalization

This creates a realistic reed-instrument sound similar to a real harmonium.

📦 Requirements

Install the required libraries before running:

pip install numpy sounddevice pynput
▶️ How to Run
Open the project folder in VS Code.
Open terminal.
Run:
python your_file_name.py
Press the mapped keys to play notes.
Press ESC to exit.
