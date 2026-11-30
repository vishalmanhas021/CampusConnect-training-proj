"""Image similarity for Lost & Found.
Default (rule-based feature extraction, OpenCV): HSV colour histogram + 4x4 edge-density grid.
Optional (pretrained CNN): MobileNetV3-Small ImageNet features via torchvision (USE_DEEP_IMAGE_MODEL=1).
Output is a similarity in [0,1] used only to SUGGEST matches; humans verify ownership."""
import json
import logging
import os

import numpy as np

log = logging.getLogger(__name__)
_net = None


def _hist_embedding(path):
    import cv2
    img = cv2.imread(path)
    if img is None:
        return None
    img = cv2.resize(img, (128, 128))
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h = cv2.calcHist([hsv], [0, 1, 2], None, [8, 4, 4], [0, 180, 0, 256, 0, 256]).flatten()
    h = np.sqrt(h / (h.sum() + 1e-9))
    edges = cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 80, 160)
    grid = np.array([edges[i * 32:(i + 1) * 32, j * 32:(j + 1) * 32].mean() / 255 for i in range(4) for j in range(4)])
    v = np.concatenate([h, grid])
    return v / (np.linalg.norm(v) + 1e-9)


def _deep_embedding(path):
    global _net
    try:
        import torch
        from PIL import Image
        from torchvision import models
        if _net is None:
            w = models.MobileNet_V3_Small_Weights.DEFAULT
            _net = (models.mobilenet_v3_small(weights=w).eval(), w.transforms())
        net, tf = _net
        with torch.no_grad():
            x = tf(Image.open(path).convert("RGB")).unsqueeze(0)
            f = net.avgpool(net.features(x)).flatten(1)[0].numpy()
        return f / (np.linalg.norm(f) + 1e-9)
    except Exception as e:
        log.warning("Deep image model unavailable (%s); using OpenCV histogram features.", e)
        return None


def embed_image(path):
    """Return JSON string {"backend","vec"} or None."""
    try:
        if os.getenv("USE_DEEP_IMAGE_MODEL", "0") == "1":
            v = _deep_embedding(path)
            if v is not None:
                return json.dumps({"backend": "mobilenetv3-small", "vec": v.tolist()})
        v = _hist_embedding(path)
        return None if v is None else json.dumps({"backend": "opencv-hsv-edge", "vec": v.tolist()})
    except Exception as e:
        log.exception("Image embedding failed: %s", e)
        return None


def image_score(a_json, b_json):
    """Calibrated similarity in [0,1], or None when either image is missing / backends differ."""
    if not a_json or not b_json:
        return None
    a, b = json.loads(a_json), json.loads(b_json)
    if a["backend"] != b["backend"]:
        return None
    cos = float(np.dot(a["vec"], b["vec"]))
    lo = 0.55 if a["backend"] == "opencv-hsv-edge" else 0.30  # calibration: raw cosine of unrelated photos is high
    return max(0.0, min(1.0, (cos - lo) / (1 - lo)))
