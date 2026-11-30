# BIÊN BẢN KIỂM TOÁN BASELINE – TUẦN 1 (CHƯƠNG 1)

- **Baseline Commit:** `1cf72c6` (`origin/main`, ngày 17/11/2026)
- **Ngày chạy kiểm chứng:** 2026-11-30
- **Người thực hiện phần Backend/AI:** Member A (`quyen` – `tuquyen1512nguyen`)
- **Người thực hiện phần Frontend/Firebase:** Member B (`huong` – `huongdthwvai81@gmail.com`) *(chờ bổ sung ở PR của Member B)*

---

## 1. Kết quả kiểm tra môi trường Backend & AI (Member A)

### 1.1. Kết quả chạy `python scripts/verify_env.py`
```text
Python Runtime: 3.10.11 [OK]
  + torch          : 2.12.0+cpu [OK]
  + ultralytics    : 8.4.51 [OK]
  + fastapi        : 0.136.1 [OK]
  + uvicorn        : 0.47.0 [OK]
  + PIL            : 12.2.0 [OK]
  + Found: best.pt (5.97 MB) [OK]
RESULT: All core checks passed! Environment is ready.
```

### 1.2. Kiểm chứng danh sách lớp thực tế trong `backend/weights/best.pt`
- **Tổng số lớp thực tế (`len(model.names)`):** `22` (khớp với `settings.py` và `README.md`).
- **Phát hiện quan trọng:** Thứ tự ID lớp trong `best.pt` được sắp xếp theo bảng chữ cái (`0: 'battery'`, `1: 'can'`, ..., `21: 'straw'`), khác thứ tự trong `backend/train/data.yaml` (`0: cardboard_box`, ...). Việc ánh xạ trong `ai_service.py` dùng tên chuỗi (`names[cls_id]`) nên vẫn khớp 22/22 nhãn với `settings.py` (`RECYCLABLE_SET`, `NON_RECYCLABLE_SET`, `HAZARDOUS_SET`).

### 1.3. Kết quả chạy bộ Unit Test gốc (`python -m unittest discover -s backend/tests -v`)
- **Kết quả:** `Ran 9 tests in 0.110s — OK` (4 tests trong `test_api.py`, 5 tests trong `test_settings.py`).

### 1.4. Các vấn đề Backend phát hiện ở Baseline `1cf72c6` (đưa vào lộ trình Tuần 2–8)
1. `backend/services/ai_service.py` ghi mọi ảnh upload xuống `uploads/{uuid}_{filename}` và không xóa (**disk leak**) — xử lý Tuần 3.
2. `backend/api/predict.py` chưa kiểm tra loại file ảnh, chưa giới hạn 10MB, chưa có tham số `confidence` — xử lý Tuần 3–4.
3. `ai_service.py` load `YOLO()` ở top-level và gọi `model.predict()` đồng bộ trong `async def` — xử lý Tuần 5.
4. Còn tồn tại dead code `backend/helper.py`, `backend/firebase_config.py` (lộ API key), stub `api/history.py` & `api/auth.py` — xử lý Tuần 7.
5. Chưa có bằng chứng thực nghiệm trong repo cho `mAP@0.5 = 89.4%` và độ trễ `< 50ms` — đo thực tế ở Tuần 6 & Tuần 8.

---

## 2. Kết quả kiểm tra môi trường Frontend & Firebase (Member B)
- **Phát hiện lỗi crash nghiêm trọng trên `origin/main` (`1cf72c6`):** `frontend/src/App.jsx` dòng 42 render `<EcoMap user={user} />` nhưng thiếu câu lệnh `import EcoMap from "./pages/EcoMap"` → gây lỗi `ReferenceError` ngay khi chạy ứng dụng. Đã khắc phục trong Tuần 1.
- **Bảo mật cấu hình Firebase:** `frontend/src/firebase.js` trên `origin/main` hardcode trực tiếp `apiKey` và thông số project trong source code. Đã chuyển sang đọc từ `import.meta.env.VITE_FIREBASE_*`, tạo `frontend/.env.example` và xuất cờ `isFirebaseConfigured` cảnh báo rõ khi thiếu `.env.local`.
- **Các vấn đề Frontend còn lại chuyển sang Tuần 2–8:**
  1. Trùng lặp danh mục 22 lớp rác và công thức Eco-Rank ở nhiều file (xử lý Tuần 2 & Tuần 4).
  2. `App.jsx` dùng `localStorage.getItem("currentUser")` cho phân quyền `admin` (dễ giả mạo) và thiếu route `/profile`, `/admin/*` (xử lý Tuần 5).
  3. 3 God Components: `AdminDashboard.jsx` (3.472 dòng), `Profile.jsx` (1.448 dòng), `EcoMap.jsx` (1.149 dòng) (tách module ở Tuần 7).
  4. Chưa có kiểm thử tự động Frontend (`vitest`) (triển khai ở Tuần 8).
