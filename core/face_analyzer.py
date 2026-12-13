import math
import os
import urllib.request
import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

MODEL_PATH = os.path.join(
    os.path.dirname(__file__), "face_landmarker.task"
)
MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/"
    "face_landmarker/face_landmarker/float16/1/face_landmarker.task"
)


def _ensure_model():
    if not os.path.exists(MODEL_PATH):
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)


def _dist(p1, p2, w, h):
    x1, y1 = p1.x * w, p1.y * h
    x2, y2 = p2.x * w, p2.y * h
    return math.hypot(x2 - x1, y2 - y1)


def analyze_face(raw_bytes):
    file_bytes = np.asarray(bytearray(raw_bytes), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    if img is None:
        return None, None, "Could not decode image. Try another file."

    _ensure_model()

    h, w, _ = img.shape
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB, data=img_rgb
    )

    base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
    options = vision.FaceLandmarkerOptions(
        base_options=base_options,
        num_faces=1,
    )

    with vision.FaceLandmarker.create_from_options(options) as detector:
        res = detector.detect(mp_image)

    if not res.face_landmarks:
        return None, None, "No face detected. Try a clear front photo."

    lm = res.face_landmarks[0]

    face_height = _dist(lm[10], lm[152], w, h)
    cheek_width = _dist(lm[234], lm[454], w, h)
    jaw_width = _dist(lm[172], lm[397], w, h)

    if face_height == 0:
        return None, None, "Could not measure face proportions."

    whr = cheek_width / face_height
    jhr = jaw_width / face_height
    score = (whr * 0.5) + (jhr * 0.5)

    if score < 0.70:
        result = "Slim"
        color = (52, 211, 153)
    elif score < 0.78:
        result = "Average"
        color = (251, 191, 36)
    else:
        result = "Chubby"
        color = (248, 113, 113)

    xs = [int(p.x * w) for p in lm]
    ys = [int(p.y * h) for p in lm]
    x1, y1 = max(min(xs) - 10, 0), max(min(ys) - 10, 0)
    x2, y2 = min(max(xs) + 10, w), min(max(ys) + 10, h)

    cv2.rectangle(img_rgb, (x1, y1), (x2, y2), color, 2)
    label = f"{result} ({score:.2f})"
    cv2.putText(
        img_rgb,
        label,
        (x1, max(y1 - 10, 25)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2,
    )

    return img_rgb, result, None