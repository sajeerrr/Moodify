# emotion_detector.py

import cv2
from deepface import DeepFace


class EmotionDetector:

    def __init__(self):
        self.current_emotion = "neutral"

    def detect_emotion(self, frame):

        detected_people = []

        try:

            results = DeepFace.analyze(
                frame,
                actions=["emotion"],
                enforce_detection=False
            )

            # Convert to list
            if not isinstance(results, list):
                results = [results]

            for result in results:

                emotion = result["dominant_emotion"]

                confidence = result["emotion"][emotion]

                region = result.get("region", {})

                x = region.get("x", 0)
                y = region.get("y", 0)
                w = region.get("w", 0)
                h = region.get("h", 0)

                detected_people.append({
                    "emotion": emotion,
                    "confidence": confidence,
                    "x": x,
                    "y": y,
                    "w": w,
                    "h": h
                })

        except Exception as e:
            print("Emotion Detection Error:", e)

        return detected_people

    def draw_emotions(self, frame, people):

        for person in people:

            x = person["x"]
            y = person["y"]
            w = person["w"]
            h = person["h"]

            emotion = person["emotion"]
            confidence = person["confidence"]

            # Face box
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            # Emotion label
            text = f"{emotion} ({confidence:.1f}%)"

            cv2.putText(
                frame,
                text,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        return frame