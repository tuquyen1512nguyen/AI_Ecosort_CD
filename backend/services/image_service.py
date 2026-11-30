"""
EcoSort AI - In-Memory Image Preprocessing Service
Decodes uploaded image bytes directly in RAM (no temporary disk files).
"""

import io
import cv2
import numpy as np
from PIL import Image


def decode_image_bytes(file_content: bytes) -> np.ndarray:
    """
    Giải mã trực tiếp byte ảnh từ bộ nhớ RAM sang mảng BGR cho OpenCV và YOLOv8.
    Ném ValueError nếu dữ liệu rỗng hoặc không phải định dạng ảnh hợp lệ.
    """
    if not file_content:
        raise ValueError("Dữ liệu ảnh rỗng.")
    image = Image.open(io.BytesIO(file_content)).convert("RGB")
    image_np = np.array(image)
    return cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)
