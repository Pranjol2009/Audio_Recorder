# 🎙️ Python Audio Recorder

A console-based **real-time audio recording application** built using Python.
This project records sound from the user’s microphone, displays a live recording timer, and saves the audio automatically as a WAV file with a unique filename.

---

## 📌 Project Overview

The Python Audio Recorder demonstrates how real-world applications capture and process live audio streams. Instead of recording for a fixed duration, the program uses **audio streaming**, allowing the user to control when recording starts and stops — similar to real recording software.

This project was built as part of a project-based learning approach to strengthen practical Python skills through hands-on development.

---

## ✨ Features

* 🎤 Real-time microphone recording
* ⏱️ Live recording timer in console
* 🔁 Continuous audio streaming (no fixed duration)
* 💾 Automatic WAV file saving
* 📂 Auto-increment filenames (prevents overwriting recordings)
* ⚠️ Error handling for safer execution

---

## 🧠 Concepts Practiced

* Python loops and control flow
* Streaming data handling
* Working with external libraries
* File handling and automation
* Exception handling
* Real-time program feedback

---

## 🛠️ Technologies Used

* Python 3
* `sounddevice` — audio input streaming
* `NumPy` — audio data processing
* `SciPy` — WAV file writing

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/python-audio-recorder.git
cd python-audio-recorder
```

2. Install required libraries:

```bash
pip install sounddevice numpy scipy
```

---

## ▶️ Usage

Run the program:

```bash
python recorder.py
```

* Recording begins after a short preparation countdown.
* Press **Enter** (or stop command implemented) to finish recording.
* The audio file will be saved automatically.

---

## 📁 Output

Recorded files are saved as:

```
recording_1.wav
recording_2.wav
recording_3.wav
...
```

Each new recording receives a unique filename.

---

## 🚀 Future Improvements

* Pause and resume recording
* Noise level indicator
* Audio playback feature
* GUI version using Tkinter or PyQt

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙌 Learning Goal

This project focuses on learning by building — understanding how real software works internally rather than only following tutorials. It serves as a foundation for future multimedia, signal processing, and interactive Python applications.
