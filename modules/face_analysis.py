import cv2
import av
import numpy as np
import threading
from streamlit_webrtc import VideoTransformerBase

# Global store for the latest scores
lock = threading.Lock()
shared_scores = {"confidence": 100, "nervousness": 0, "eye_movement": 0}

class FaceEmotionProcessor(VideoTransformerBase):
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.prev_x = 0
        self.movement_accum = 0
        self.looking_away_count = 0
        self.total_frames = 0
        self.faces_detected = 0

    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")
        
        # 1. Flip for Selfie View
        img = cv2.flip(img, 1)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
        
        self.total_frames += 1
        
        if len(faces) > 0:
            self.faces_detected += 1
            (x, y, w, h) = faces[0]
            
            # Nervousness (Jitter)
            if self.prev_x != 0: 
                self.movement_accum += abs(x - self.prev_x)
            self.prev_x = x
            
            # Eye Tracking (Looking away)
            height, width, _ = img.shape
            if abs(x + w//2 - width//2) > (width // 3): 
                self.looking_away_count += 1
            
            # Draw Box
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
        else:
            self.looking_away_count += 1
            
        # Update Global Scores safely
        with lock:
            if self.total_frames > 0:
                shared_scores['confidence'] = int((self.faces_detected / self.total_frames) * 100)
                shared_scores['nervousness'] = min(100, int((self.movement_accum / self.total_frames) * 2))
                shared_scores['eye_movement'] = int((self.looking_away_count / self.total_frames) * 100)

        return av.VideoFrame.from_ndarray(img, format="bgr24")

def get_current_scores():
    with lock:
        return shared_scores