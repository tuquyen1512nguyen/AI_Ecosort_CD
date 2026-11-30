# MINH CHỨNG AI – EV-W2-01

- **Tuần / Chương:** Tuần 2 – Chương 2 (Prompt Engineering)
- **Task ID:** W2-T01, W2-T02, W2-T03
- **Người thực hiện:** Member A (`quyen`) & Member B (`huong`)
- **Công cụ AI sử dụng:** Antigravity (Gemini)
- **Ngày thực hiện:** 2026-11-30

---

## 1. Vấn đề ban đầu
- `backend/settings.py` trên `origin/main` thiếu từ điển `VIETNAMESE_NAMES` & `CLASS_SPECIFIC_GUIDES`; `models/prediction.py` chưa có trường `inference_time_ms`.
- Frontend lặp lại danh mục 22 lớp rác ở 5 file khác nhau và công thức Eco-Rank ở 2 file (`Statistics.jsx`, `Profile.jsx`).

## 2. Prompt đã sử dụng
Xem đầy đủ 4 chuỗi cải tiến v1 → v2 → v3 trong `docs/chapter-02/PROMPT_ITERATION_LOG.md` và bộ chuẩn trong `docs/chapter-02/PROMPT_LIBRARY.md`.

## 3. Kết quả AI đề xuất
- Khôi phục 22 tên tiếng Việt và 22 hướng dẫn xử lý chi tiết trong `backend/settings.py`.
- Mở rộng `PredictionResponse` thêm `inference_time_ms: Optional[float]`.
- Tạo `frontend/src/constants/wasteCatalog.js` và `frontend/src/utils/ecoRank.js`.

## 4. Đánh giá của thành viên
Cách tiếp cận Single Source of Truth giúp giảm trùng lặp dữ liệu và đảm bảo 22 nhãn YOLOv8 (kể cả tên gốc `reuseable_paper`, `plastic_cultery`) khớp tuyệt đối giữa Backend và Frontend.

## 5. Lỗi hoặc thiếu sót phát hiện trong kết quả AI
- Ở prompt v1, AI tự sửa chính tả `plastic_cultery` thành `plastic_cutlery` và `reuseable_paper` thành `reusable_paper`, điều này sẽ làm **lệch khớp với `model.names` trong `best.pt`**! Thành viên đã phát hiện và bắt buộc giữ nguyên đúng tên nhãn đã huấn luyện trong `best.pt`.

## 6. Cách chỉnh sửa của thành viên
Khóa chính xác 22 chuỗi nhãn theo kết quả inspect `best.pt` ở Tuần 1, đồng thời bổ sung hàm chuẩn hóa `getWasteByClass()` xử lý cả dạng `plastic bottle` lẫn `plastic_bottle`.

## 7. Kết quả sau khi kiểm chứng
- Đối chiếu 22/22 nhãn khớp giữa `best.pt`, `backend/settings.py` và `frontend/src/constants/wasteCatalog.js`.

## 8. File code hoặc tài liệu liên quan
- `backend/settings.py`, `backend/models/prediction.py`
- `frontend/src/constants/wasteCatalog.js`, `frontend/src/utils/ecoRank.js`
- `docs/chapter-02/PROMPT_LIBRARY.md`, `PROMPT_ITERATION_LOG.md`, `AI_WORKFLOW.md`
