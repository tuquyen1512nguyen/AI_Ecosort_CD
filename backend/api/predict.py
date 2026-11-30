"""
Prediction API Router
Handles incoming image uploads, enforces format and 10MB size limits,
and interfaces with the YOLOv8 AI inference service.
"""

from typing import Optional
from fastapi import APIRouter, File, HTTPException, Query, UploadFile, status

import settings
from models.prediction import PredictionResponse
from services.ai_service import predict_waste_image

router = APIRouter(tags=["Waste Prediction"])

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


@router.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Dự đoán và phân loại loại rác từ hình ảnh",
    response_description="Kết quả nhận diện gồm tên lớp, nhóm rác, độ tin cậy, độ trễ (ms) và danh sách đa vật thể",
    responses={
        400: {"description": "Thiếu tệp, sai định dạng hoặc ảnh bị hỏng"},
        413: {"description": "Kích thước tệp vượt quá giới hạn 10MB"},
        422: {"description": "Tham số confidence ngoài khoảng [0.0, 1.0]"},
    },
)
async def predict(
    file: UploadFile = File(..., description="Tệp hình ảnh hợp lệ (JPG, PNG, WebP, BMP, tối đa 10MB)"),
    confidence: Optional[float] = Query(
        None,
        ge=0.0,
        le=1.0,
        description="Ngưỡng độ tin cậy tùy chọn (0.0 đến 1.0). Mặc định 0.50",
    ),
):
    """
    Tiếp nhận file ảnh từ người dùng (Upload file hoặc khung hình Webcam),
    kiểm tra định dạng & dung lượng ≤ 10MB và trả về kết quả phân loại YOLOv8.
    """
    if not file or not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vui lòng cung cấp một tệp hình ảnh hợp lệ để phân tích.",
        )

    filename_lower = file.filename.lower()
    content_type = (file.content_type or "").lower()
    has_valid_ext = any(filename_lower.endswith(ext) for ext in ALLOWED_EXTENSIONS)
    is_raster_mime = content_type.startswith("image/") and "svg" not in content_type

    if not (has_valid_ext or is_raster_mime) or "svg" in content_type or filename_lower.endswith(".svg"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Định dạng tệp không hợp lệ. Vui lòng chọn ảnh JPEG, PNG, WebP hoặc BMP.",
        )

    content = await file.read()
    if not content:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tệp hình ảnh rỗng. Vui lòng chọn tệp hợp lệ.",
        )

    if len(content) > settings.MAX_UPLOAD_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail="Kích thước tệp vượt quá giới hạn tối đa 10MB.",
        )

    try:
        conf_val = confidence if isinstance(confidence, (int, float)) else None
        return await predict_waste_image(file, conf_threshold=conf_val, file_content=content)
    except ValueError as ve:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ve),
        ) from ve
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống trong quá trình phân tích ảnh: {exc}",
        ) from exc
