# gesture_volume.py

import cv2
import mediapipe as mp
import time
import numpy as np
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from math import hypot

# pycaw imports (Windows audio)
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# -------- Audio setup (Windows) --------
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume_ctrl = cast(interface, POINTER(IAudioEndpointVolume))
vol_range = volume_ctrl.GetVolumeRange()  # (min, max, step)
VOL_MIN, VOL_MAX = vol_range[0], vol_range[1]

# -------- MediaPipe hand detector setup --------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(static_image_mode=False,
                       max_num_hands=1,
                       min_detection_confidence=0.6,
                       min_tracking_confidence=0.6)

# -------- Utility functions --------
def set_system_volume_from_ratio(r):
    """r in [0.0, 1.0] -> map to system volume and set it"""
    target_db = VOL_MIN + r * (VOL_MAX - VOL_MIN)
    volume_ctrl.SetMasterVolumeLevel(target_db, None)

def map_value(x, in_min, in_max, out_min, out_max):
    """linear map x from [in_min,in_max] to [out_min,out_max]"""
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

# -------- Video capture --------
cap = cv2.VideoCapture(0)
p_time = 0

# Tune these based on your camera / hand distance
MIN_DIST = 20    # pixels -> corresponds to 0% volume
MAX_DIST = 200   # pixels -> corresponds to 100% volume

# Optional smoothing
smoothness = 5
prev_vol_percent = 0

while True:
    success, img = cap.read()
    if not success:
        print("Camera not found. Exiting.")
        break

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    vol_percent = prev_vol_percent  # default keep previous
    if results.multi_hand_landmarks:
        hand_landmarks = results.multi_hand_landmarks[0]
        h, w, _ = img.shape

        # Extract landmark positions
        lm = hand_landmarks.landmark
        # tips: thumb tip is 4, index tip is 8 in MediaPipe hands
        x1, y1 = int(lm[4].x * w), int(lm[4].y * h)   # thumb tip
        x2, y2 = int(lm[8].x * w), int(lm[8].y * h)   # index tip

        # draw points and line
        cv2.circle(img, (x1, y1), 8, (255, 0, 255), cv2.FILLED)
        cv2.circle(img, (x2, y2), 8, (255, 0, 255), cv2.FILLED)
        cv2.line(img, (x1,y1), (x2,y2), (255, 0, 255), 3)
        cv2.circle(img, ((x1 + x2)//2, (y1 + y2)//2), 6, (0,225,0), cv2.FILLED)

        # compute distance
        length = hypot(x2 - x1, y2 - y1)

        # map length to 0..1 ratio
        ratio = np.clip((length - MIN_DIST) / (MAX_DIST - MIN_DIST), 0.0, 1.0)
        # smoothing
        vol_percent_raw = int(np.interp(ratio, [0,1], [0,100]))
        vol_percent = (prev_vol_percent * (smoothness - 1) + vol_percent_raw) // smoothness

        # set system volume
        set_system_volume_from_ratio(vol_percent / 100.0)

        prev_vol_percent = vol_percent

        # draw volume percent
        cv2.putText(img, f'Vol: {vol_percent} %', (10, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 3)

        # draw the hand skeleton
        mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # FPS
    c_time = time.time()
    fps = 1 / (c_time - p_time) if (c_time - p_time) > 0 else 0
    p_time = c_time
    cv2.putText(img, f'FPS: {int(fps)}', (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

    cv2.imshow("Gesture Volume Control", img)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
