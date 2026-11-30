"""
EcoSort AI - Computer Vision & Inference Service
Performs in-memory image preprocessing, non-blocking YOLOv8 object detection via
threadpool, latency measurement, and mapping of 22 waste classes to 3 categories.
"""

import logging
import os
import time
from typing import Any, Dict, List, Optional, Tuple

from fastapi.concurrency import run_in_threadpool

import settings
from services.image_service import decode_image_bytes

logger = logging.getLogger("ecosort.ai_service")

# Lazy singleton giữ mô hình YOLOv8 (không tải lúc import để tăng tốc khởi động & dễ unit test)
_model = None


def get_model():
    """Tải mô hình YOLOv8 theo cơ chế lazy singleton."""
    global _model
    if _model is None:
        try:
            from ultralytics import YOLO

            candidates = [
                settings.DETECTION_MODEL,
                str(settings.BASE_DIR / "weights" / "best.pt"),
                str(settings.BASE_DIR / "train" / "yolov8n.pt"),
            ]
            selected = next((p for p in candidates if p and os.path.exists(p)), None)
            if selected:
                logger.info("Loading YOLOv8 weights from: %s", selected)
                _model = YOLO(selected)
            else:
                logger.warning("Local weights not found; falling back to yolov8n.pt")
                _model = YOLO("yolov8n.pt")
            logger.info("YOLOv8 model ready (%d classes)", len(_model.names))
        except Exception as exc:
            logger.error("Failed to load YOLOv8 model: %s", exc)
            _model = None
    return _model


def classify_waste_type(class_name: str) -> Tuple[str, str, str]:
    """
    Ánh xạ tên nhãn phát hiện từ YOLOv8 sang nhóm phân loại môi trường.
    Returns: (waste_type, color_hex, guide_text)
    """
    normalized = (class_name or "").strip().lower().replace(" ", "_")
    specific_guide = settings.CLASS_SPECIFIC_GUIDES.get(normalized)

    if normalized in settings.RECYCLABLE_SET:
        return (
            "RECYCLABLE",
            "#22c55e",
            specific_guide or "Rửa sạch và bỏ vào thùng tái chế.",
        )

    if normalized in settings.NON_RECYCLABLE_SET:
        return (
            "NON_RECYCLABLE",
            "#64748b",
            specific_guide or "Bỏ vào thùng rác sinh hoạt.",
        )

    if normalized in settings.HAZARDOUS_SET:
        return (
            "HAZARDOUS",
            "#ef4444",
            specific_guide or "Cần xử lý riêng, không bỏ chung với rác sinh hoạt.",
        )

    return "UNKNOWN", "#64748b", "Chưa có hướng dẫn xử lý."


def _run_yolo_predict(model, image_cv, conf_threshold: float):
    """Hàm chạy đồng bộ dùng bên trong run_in_threadpool."""
    return model.predict(image_cv, conf=conf_threshold, verbose=False)


async def predict_waste_image(
    file,
    conf_threshold: Optional[float] = None,
    file_content: Optional[bytes] = None,
) -> Dict[str, Any]:
    """
    Giải mã ảnh trực tiếp trong RAM (không ghi rác ra ổ đĩa), chạy suy luận YOLOv8
    trong threadpool và trả về danh sách đa vật thể kèm thời gian suy luận thực tế (ms).
    """
    if conf_threshold is None or not isinstance(conf_threshold, (int, float)):
        conf_threshold = settings.CONFIDENCE_THRESHOLD

    content = file_content if file_content is not None else await file.read()
    if not content:
        raise ValueError("Tệp ảnh tải lên trống hoặc không có nội dung hợp lệ.")

    try:
        image_cv = decode_image_bytes(content)
    except Exception as exc:
        raise ValueError(f"Tệp tải lên không phải hình ảnh hợp lệ hoặc đã bị hỏng: {exc}") from exc

    model = get_model()
    if model is None:
        return {
            "class": "Mô hình chưa sẵn sàng",
            "vietnamese_name": "Không xác định",
            "type": "UNKNOWN",
            "confidence": 0.0,
            "color": "#64748b",
            "guide": "Không thể nạp trọng số mô hình AI. Vui lòng kiểm tra backend/weights/best.pt.",
            "total_detected": 0,
            "inference_time_ms": 0.0,
            "detections": [],
        }

    start_ts = time.perf_counter()
    results = await run_in_threadpool(_run_yolo_predict, model, image_cv, float(conf_threshold))
    elapsed_ms = round((time.perf_counter() - start_ts) * 1000, 2)

    names = model.names
    detections: List[Dict[str, Any]] = []

    for result in results:
        boxes = result.boxes
        if boxes is not None and len(boxes) > 0:
            for box in boxes:
                cls_id = int(box.cls[0].item() if hasattr(box.cls[0], "item") else box.cls[0])
                conf = float(box.conf[0].item() if hasattr(box.conf[0], "item") else box.conf[0]) * 100
                cls_name = names.get(cls_id, f"class_{cls_id}") if isinstance(names, dict) else names[cls_id]
                waste_type, color, guide = classify_waste_type(cls_name)
                vn_name = settings.VIETNAMESE_NAMES.get(cls_name, cls_name)

                xyxy: List[float] = []
                if hasattr(box, "xyxy") and len(box.xyxy) > 0:
                    raw_xyxy = box.xyxy[0].tolist() if hasattr(box.xyxy[0], "tolist") else []
                    xyxy = [round(float(c), 1) for c in raw_xyxy]

                detections.append(
                    {
                        "class": cls_name,
                        "vietnamese_name": vn_name,
                        "type": waste_type,
                        "confidence": round(conf, 2),
                        "color": color,
                        "guide": guide,
                        "box": xyxy,
                    }
                )

    # Sắp xếp giảm dần theo độ tin cậy
    detections.sort(key=lambda item: item["confidence"], reverse=True)

    if not detections:
        return {
            "class": "Không nhận diện được",
            "vietnamese_name": "Không nhận diện được",
            "type": "UNKNOWN",
            "confidence": 0.0,
            "color": "#64748b",
            "guide": "Vui lòng chụp lại ảnh rõ nét hơn, đưa vật thể vào trung tâm khung hình và đảm bảo đủ ánh sáng.",
            "total_detected": 0,
            "inference_time_ms": elapsed_ms,
            "detections": [],
        }

    primary = detections[0]
    return {
        "class": primary["class"],
        "vietnamese_name": primary["vietnamese_name"],
        "type": primary["type"],
        "confidence": primary["confidence"],
        "color": primary["color"],
        "guide": primary["guide"],
        "total_detected": len(detections),
        "inference_time_ms": elapsed_ms,
        "detections": detections,
    }
