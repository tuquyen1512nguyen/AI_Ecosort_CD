# NHẬT KÝ CẢI TIẾN PROMPT (v1 → v2 → v3) – CHƯƠNG 2

Tài liệu ghi nhận quá trình thử nghiệm và cải tiến có hệ thống 4 chuỗi prompt cốt lõi (2 chuỗi của Member A, 2 chuỗi của Member B).

---

## Chuỗi 1 (Member A): Debug & Tối ưu `backend/services/ai_service.py`
- **v1 (Thô, thiếu ngữ cảnh):** *"Sửa lỗi file ai_service.py cho nhanh hơn."*
  - *Kết quả & Lỗi:* AI gợi ý đổi sang ONNX/TensorRT chung chung, không phát hiện lỗi ghi file xuống `uploads/` không xóa (disk leak) và không biết `test_api.py` đang test những gì.
- **v2 (Bổ sung ngữ cảnh file):** *"Đọc `ai_service.py` và sửa lỗi ghi file tạm + blocking async."*
  - *Kết quả & Lỗi:* AI sửa sang `io.BytesIO` và `run_in_threadpool`, nhưng đổi luôn tên key JSON trả về (`label` thay vì `class`) làm hỏng hợp đồng với Frontend.
- **v3 (Đủ Role + Context + Contract Constraint):** *"Vai trò Senior FastAPI Engineer. Đính kèm `ai_service.py`, `models/prediction.py`, `tests/test_api.py`. Chuyển decode sang RAM, chạy `model.predict` qua `run_in_threadpool`, đo `inference_time_ms` bằng `time.perf_counter()`, giữ nguyên key JSON (`class`, `type`, `confidence`, `color`, `guide`) để tương thích Frontend & pass toàn bộ test cũ."*
  - *Kết quả:* Chính xác 100%, giữ nguyên contract và pass toàn bộ test.

## Chuỗi 2 (Member A): Sinh Integration Test `pytest` cho `/api/predict`
- **v1:** *"Viết unit test cho API predict."* → AI viết test dùng `requests.post` tới server sống (flaky), thiếu case 413 và SVG giả `.jpg`.
- **v2:** *"Dùng FastAPI TestClient viết test cho `/api/predict`."* → Tốt hơn nhưng gọi trực tiếp `best.pt` thật trong mọi test gây chậm và không mock được lỗi.
- **v3:** *"Dùng `unittest.mock.patch` tách biệt unit test (mock `get_model()`) với 1 integration test chạy `best.pt` thật; phủ đủ HTTP 200, 400 (file rỗng, text giả .jpg), 413 (>10MB), 422 (`confidence=-0.1`, `1.5`)."* → Bao phủ toàn diện, chạy nhanh <1s.

## Chuỗi 3 (Member B): Thiết kế `firestore.rules` chống leo thang đặc quyền
- **v1:** *"Viết firestore rules cho EcoSort AI."* → AI cho phép `allow read, write: if request.auth != null;` (quá lỏng, ai đăng nhập cũng đọc/sửa được dữ liệu người khác và tự sửa `role: "admin"`!).
- **v2:** *"Chỉ cho user đọc/ghi dữ liệu của mình."* → Tốt hơn nhưng vẫn cho phép user update trường `role` trong chính document `users/{uid}` của mình.
- **v3:** *"Viết rules cho `users`, `history`, `misclassifications` sao cho khi user update `users/{uid}` thì `request.resource.data.role == resource.data.role` (chặn tự nâng quyền admin), chỉ admin (đọc từ `get(...users/$(request.auth.uid)).data.role == 'admin'`) mới được cập nhật `misclassifications`."* → Vá triệt để lỗ hổng bảo mật.

## Chuỗi 4 (Member B): Gom Single Source of Truth `wasteCatalog.js` & `ecoRank.js`
- **v1:** *"Tạo file hằng số rác cho React."* → AI tự bịa ra danh sách 10 loại rác chung chung, sai tên class YOLOv8 (`bottle` thay vì `plastic_bottle`, thiếu `plastic_cultery`).
- **v2:** *"Tạo `wasteCatalog.js` cho 22 lớp rác EcoSort AI."* → Đúng số lượng nhưng thiếu hàm chuẩn hóa tên (`replace("_", " ")` vs `plastic_bottle`).
- **v3:** *"Đính kèm 22 nhãn chính xác từ `backend/settings.py`. Xuất `WASTE_CATALOG`, `VIETNAMESE_NAMES`, `getWasteByClass(className)` (chuẩn hóa khoảng trắng/gạch dưới) và `ecoRank.js` với `calculateEcoPoints`, `calculateCo2Saved`, `getEcoRank` (xử lý biên điểm âm/0/50/150/350)."* → Khớp 100% Backend và test được bằng `vitest`.
