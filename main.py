# main.py

import cv2
import time

from emotion_detector import EmotionDetector
from music_player import MusicPlayer

# ==========================================
# INITIALIZE MODULES
# ==========================================

detector = EmotionDetector()

player = MusicPlayer()

# ==========================================
# WEBCAM
# ==========================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

print("Webcam Started...")
print("Press Q to quit")

# ==========================================
# VARIABLES
# ==========================================

current_emotion = "neutral"

last_detection_time = 0

# ==========================================
# MAIN LOOP
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    current_time = time.time()

    # Detect every 3 seconds
    if current_time - last_detection_time > 3:

        people = detector.detect_emotion(frame)

        if people:

            # First person emotion
            detected_emotion = people[0]["emotion"]

            # Mood changed
            if detected_emotion != current_emotion:

                current_emotion = detected_emotion

                print(
                    f"\nDetected Emotion: "
                    f"{current_emotion}"
                )

                # Play matching song
                player.play_song(current_emotion)

        last_detection_time = current_time

    # Draw emotions
    frame = detector.draw_emotions(
        frame,
        people if 'people' in locals() else []
    )

    # Current mood display
    cv2.putText(
        frame,
        f"Current Mood: {current_emotion}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )

    # Show webcam
    cv2.imshow(
        "AI Mood Music Player",
        frame
    )

    # Exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ==========================================
# CLEANUP
# ==========================================

player.stop_music()

cap.release()

cv2.destroyAllWindows()