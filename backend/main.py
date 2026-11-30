"""
EcoSort AI Backend - Application Entry Point
FastAPI server serving waste classification API with YOLOv8 inference.
"""

from contextlib import asynccontextmanager
import logging
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import settings
from api.predict import router as predict_router
from services.ai_service import get_model

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("ecosort.main")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Tải trước mô hình YOLOv8 khi khởi động server để giảm độ trễ request đầu tiên."""
    logger.info("Starting EcoSort AI Backend API Server...")
    model = get_model()
    if model is not None:
        logger.info("YOLOv8 model preloaded successfully (%d classes).", len(model.names))
    else:
        logger.warning("YOLOv8 model could not be preloaded; will retry on request.")
    yield
    logger.info("Shutting down EcoSort AI Backend API Server...")


# Khởi tạo FastAPI application với metadata rõ ràng
app = FastAPI(
    title="EcoSort AI Backend",
    description="API nhận diện và phân loại rác thải sinh hoạt thông minh sử dụng YOLOv8",
    version="1.0.0",
    lifespan=lifespan,
)

# Cấu hình CORS middleware từ settings (hỗ trợ override qua biến môi trường ALLOWED_ORIGINS)
ALLOWED_ORIGINS = settings.ALLOWED_ORIGINS

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Đăng ký các router chức năng
app.include_router(predict_router, prefix="/api")


def _detect_compute_device() -> str:
    """Xác định thiết bị tính toán hiện có (cuda/cpu) phục vụ health diagnostics."""
    try:
        import torch

        return "cuda" if torch.cuda.is_available() else "cpu"
    except Exception:
        return "unknown"


@app.get("/api/health", tags=["System"])
async def health_check() -> dict:
    """Endpoint kiểm tra trạng thái hoạt động của Backend server và mô hình AI."""
    model_path = Path(settings.DETECTION_MODEL)
    total_classes = (
        len(settings.RECYCLABLE)
        + len(settings.NON_RECYCLABLE)
        + len(settings.HAZARDOUS)
    )
    return {
        "status": "healthy",
        "service": "EcoSort AI Backend",
        "version": "1.0.0",
        "model_file": model_path.name,
        "model_exists": model_path.exists(),
        "confidence_threshold": settings.CONFIDENCE_THRESHOLD,
        "classes_count": total_classes,
        "device": _detect_compute_device(),
    }


@app.get("/", tags=["System"])
async def root() -> dict:
    """Root endpoint cung cấp thông tin chào mừng và điều hướng."""
    return {
        "message": "EcoSort AI Backend API is running.",
        "docs": "/docs",
    }
