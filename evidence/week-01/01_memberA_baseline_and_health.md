# MINH CHỨNG AI – EV-W1-01

- **Tuần / Chương:** Tuần 1 – Chương 1 (AI Fundamentals)
- **Task ID:** W1-T01, W1-T03
- **Người thực hiện:** Member A (`quyen` – `tuquyen1512nguyen`)
- **Người review chéo:** Member B (`huong` – `huongdthwvai81@gmail.com`) *(chờ review khi mở PR)*
- **Công cụ AI sử dụng:** Antigravity (Gemini)
- **Ngày thực hiện:** 2026-11-30

---

## 1. Vấn đề ban đầu
Trên nhánh `origin/main` (`1cf72c6`):
- `backend/settings.py` cố định `DETECTION_MODEL`, `CONFIDENCE_THRESHOLD` và `backend/main.py` cố định `ALLOWED_ORIGINS` trong code, chưa có file `backend/.env.example`.
- Endpoint `GET /api/health` chỉ trả 3 trường tĩnh (`status`, `service`, `version`), không phản ánh trạng thái file weights `best.pt`, số lớp hay thiết bị chạy (`cpu`/`cuda`).
- Cần kiểm chứng thực tế danh sách 22 lớp trong `best.pt` và chạy bộ unit test gốc trước khi phát triển tiếp.

## 2. Prompt đã sử dụng
```text
Dựa trên backend/main.py, backend/settings.py và backend/tests/test_api.py trên nhánh origin/main:
1. Tạo backend/.env.example với DETECTION_MODEL, CONFIDENCE_THRESHOLD, ALLOWED_ORIGINS.
2. Cập nhật settings.py đọc biến môi trường nhưng giữ nguyên giá trị mặc định để 9 unit test gốc vẫn pass.
3. Nâng cấp GET /api/health trong main.py trả thêm model_file, model_exists, confidence_threshold, classes_count, device.
4. Bổ sung assertion tương ứng vào test_api.py và chạy kiểm chứng.
```

## 3. Kết quả AI đề xuất
- Tạo `backend/.env.example`.
- Cập nhật `backend/settings.py` hỗ trợ `os.getenv("DETECTION_MODEL")`, `os.getenv("CONFIDENCE_THRESHOLD")`, `os.getenv("ALLOWED_ORIGINS")`.
- Cập nhật `backend/main.py` dùng `settings.ALLOWED_ORIGINS` và mở rộng JSON trả về của `GET /api/health` với hàm `_detect_compute_device()`.
- Mở rộng `test_health_check_endpoint` trong `backend/tests/test_api.py`.

## 4. Đánh giá của thành viên
Giải pháp gọn, không phá vỡ backward compatibility với các test hiện có và giúp Frontend (Member B) có thể đọc trực tiếp thông tin chẩn đoán server từ `/api/health`.

## 5. Lỗi hoặc thiếu sót phát hiện trong kết quả AI
- Cần lưu ý không gọi `YOLO()` trong `/api/health` để tránh làm chậm health check khi chạy unit test; giải pháp kiểm tra `Path(settings.DETECTION_MODEL).exists()` và tổng số lớp từ `settings` là hợp lý ở Tuần 1 (trước khi chuyển sang lazy singleton ở Tuần 5).
- Khi kiểm chứng thực tế `best.pt` bằng script Python, phát hiện thứ tự ID lớp trong `best.pt` xếp theo bảng chữ cái (khác `data.yaml`), đã ghi nhận cụ thể vào `BASELINE_AUDIT_LOG.md`.

## 6. Cách chỉnh sửa của thành viên
Giữ nguyên thiết kế nhẹ cho `_detect_compute_device()` (bọc `try/except` để không crash nếu môi trường thiếu `torch`), và ghi rõ kết quả kiểm chứng thực tế `best.pt` (5.97 MB, 22 lớp, `torch 2.12.0+cpu`) vào tài liệu Chương 1.

## 7. Kết quả sau khi kiểm chứng
- `python scripts/verify_env.py`: PASS (`Python 3.10.11`, `torch 2.12.0+cpu`, `ultralytics 8.4.51`, `fastapi 0.136.1`, `best.pt 5.97 MB`).
- `python -m unittest discover -s backend/tests -v`: PASS 9/9 tests (bao gồm các assertion mới cho `/api/health`).

## 8. File code hoặc tài liệu liên quan
- `backend/.env.example`
- `backend/settings.py`
- `backend/main.py`
- `backend/tests/test_api.py`
- `docs/chapter-01/BASELINE_AUDIT_LOG.md`
- `docs/chapter-01/AI_IN_SDLC_ANALYSIS.md`
- Commit / Pull Request: *(Điền sau khi Member A chạy `git commit` & mở PR vào `develop`)*
