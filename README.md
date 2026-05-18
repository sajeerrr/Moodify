# Moodify — AI Emotion Based Music Player

Moodify is a real-time AI-powered emotion detection music player that uses your webcam to analyze facial expressions and automatically play songs based on your mood.

The system detects emotions such as happiness, sadness, anger, surprise, fear, and neutrality using computer vision and deep learning. According to the detected emotion, the application selects and plays matching music instantly.

The project is built using Python, OpenCV, DeepFace, and Pygame. It supports live webcam emotion analysis, automatic music switching, keyboard controls, and mood stabilization for smoother user experience.

Project features and planned MVP upgrades include:
- Multiple person support
- Emotion confidence filtering
- Smooth mood switching
- Playlist queue
- Prevent same song repeat
- Song info overlay
- FPS optimization
- Mood history
- Volume control
- Fullscreen webcam
- Emotion emojis
- Better UI colors
- Keyboard controls
- Face tracking
- Auto pause when no face detected

---

# Features

- Real-time emotion detection using webcam
- Automatic song recommendation based on mood
- Smooth emotion stabilization system
- No-repeat random song playback
- Live webcam preview
- Song overlay display
- Keyboard controls
- Volume control
- Auto pause when no face is detected
- Emotion emoji display
- Modular Python architecture

---

# Tech Stack

- Python
- OpenCV
- DeepFace
- Pygame
- NumPy
- TensorFlow

---

# Project Structure

```bash
Moodify/
│
├── main.py
├── emotion_detector.py
├── music_player.py
├── requirements.txt
│
├── songs/
│   ├── happy/
│   ├── sad/
│   ├── angry/
│   ├── neutral/
│   ├── surprise/
│   └── fear/
│
└── README.md
```

---

# How It Works

1. Webcam captures live video.
2. OpenCV processes frames.
3. DeepFace analyzes facial expressions.
4. Dominant emotion is detected.
5. Matching playlist is selected.
6. Pygame plays songs automatically.
7. Mood stabilization prevents rapid switching.

---

# Supported Emotions

| Emotion | Music Type |
|----------|------------|
| Happy | Energetic / Pop |
| Sad | Calm / Soft |
| Angry | Rock / Intense |
| Neutral | Chill / Ambient |
| Surprise | Upbeat |
| Fear | Relaxing |

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/yourusername/moodify.git
cd moodify
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

Example `requirements.txt`

```txt
opencv-python
deepface
pygame
numpy
tensorflow
```

---

# Run the Project

```bash
python main.py
```

---

# Keyboard Controls

| Key | Action |
|------|--------|
| Q | Quit application |
| N | Next song |
| + | Increase volume |
| - | Decrease volume |
| SPACE | Pause / Resume music |

---

# Mood Stability System

The project includes a mood stabilization mechanism to avoid rapid song changes.

Instead of switching songs instantly after every frame, the same emotion must be detected multiple times before music changes.

Benefits:
- Smooth transitions
- Better listening experience
- Reduced unnecessary song switching

---

# Future Improvements

- Spotify integration
- AI playlist recommendation
- Mobile application
- Multi-face emotion tracking
- Voice emotion detection
- Cloud deployment
- User authentication
- Emotion analytics dashboard

---

# Example Use Cases

- Smart music systems
- Mood-aware entertainment apps
- Mental wellness applications
- Interactive AI assistants
- Smart home automation
- AI DJ systems
