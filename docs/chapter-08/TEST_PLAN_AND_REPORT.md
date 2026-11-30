# KẾ HOẠCH, BÁO CÁO KIỂM THỬ & BUG REPORT – CHƯƠNG 8

- **Thực hiện:** Member A (`quyen` – Backend/AI Testing) & Member B (`huong` – Frontend/System Testing).
- **Ngày chạy kiểm thử:** 2026-11-30

---

## 1. Tổng hợp kết quả Kiểm thử Tự động (Chạy thực tế)

| Bộ kiểm thử | Lệnh thực thi | Số lượng Test | Pass | Fail | Thời gian |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Backend (`test_api`, `test_settings`, `test_image_service`, `test_ai_service`, `test_predict_api`)** | `python -m unittest discover -s backend/tests -v` | **22** | **22** | **0** | 4.25s |
| **Frontend (`wasteCatalog.test.mjs`, `ecoRank.test.mjs`)** | `node --test src/__tests__/*.test.mjs` | **8** | **8** | **0** | 0.12s |
| **Tổng cộng** | — | **30** | **30** | **0** | **100% Pass** |

## 2. Danh sách Bug Report (Phát hiện trên `origin/main` `1cf72c6` & Trạng thái xử lý)

| Bug ID | Mức độ | Mô tả lỗi phát hiện | File liên quan | Trạng thái |
| :---: | :---: | :--- | :--- | :---: |
| **BUG-01** | Critical | Crash `ReferenceError: EcoMap is not defined` khi chạy app | `frontend/src/App.jsx` | **Fixed & Verified** |
| **BUG-02** | Critical | Disk leak: mọi ảnh upload bị ghi ra `backend/uploads/` và không xóa | `backend/services/ai_service.py` | **Fixed & Verified** |
| **BUG-03** | Critical | Phân quyền `admin` đọc từ `localStorage.currentUser` (dễ giả mạo) | `frontend/src/App.jsx`, `firestore.rules` | **Fixed & Verified** |
| **BUG-04** | High | Hardcoded Firebase API key trong repo (`backend/firebase_config.py`, `frontend/src/firebase.js`) | `firebase_config.py`, `firebase.js` | **Fixed & Verified** |
| **BUG-05** | High | Không chặn file >10MB và file SVG giả `.jpg` ở `/api/predict` | `backend/api/predict.py`, `frontend/src/api/wasteAPI.js` | **Fixed & Verified** |
| **BUG-06** | Medium | `model.predict()` chạy đồng bộ trong `async def` gây nghẽn event loop | `backend/services/ai_service.py` | **Fixed & Verified** |
| **BUG-07** | Medium | Tuyên bố `< 50ms` chưa có bằng chứng (đo thực tế trên CPU là ~76.8 ms) | `README.md`, `BENCHMARK_RESULTS.md` | **Fixed & Verified** |
