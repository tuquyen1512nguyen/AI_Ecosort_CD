# HƯỚNG DẪN SỬ DỤNG & BÁO CÁO KỸ THUẬT TỔNG KẾT 9 CHƯƠNG – ECOSORT AI

## 1. Hướng dẫn sử dụng (User Guide)
- **Khách (Guest):** Truy cập `/` (Trang chủ), `/scan` (Quét ảnh rác tải lên ≤10MB hoặc qua Webcam), `/guide` (Cẩm nang 22 loại rác), `/map` (EcoMap điểm thu gom), `/quiz` (Trắc nghiệm Sống Xanh).
- **Thành viên đã đăng nhập (User):** Toàn bộ tính năng khách + lưu tự động `/history` (Lịch sử cá nhân), `/statistics` (Thống kê Eco-points & CO2), `/profile` (Hồ sơ cá nhân), gửi báo lỗi AI (`ReportModal`).
- **Quản trị viên (`role == "admin"` trên Firestore):** Truy cập `/admin` (Active Learning Dashboard & `ModelSandbox` điều chỉnh ngưỡng `confidence` trực tiếp tới `/api/predict?confidence=...`). User thường cố truy cập `/admin` sẽ nhận màn hình `403 – Không có quyền truy cập`.

## 2. Tổng kết Kỹ thuật 9 Chương & Đáp ứng CLO2 / CLO3 / CLO4
- **CLO2 (30% – Prompt Engineering & AI Tools):** Xây dựng bộ `docs/chapter-02/PROMPT_LIBRARY.md`, `PROMPT_ITERATION_LOG.md` (4 chuỗi v1→v3), `AI_WORKFLOW.md` và lưu minh chứng tại `evidence/`.
- **CLO3 (35% – Phân tích, Thiết kế & Kiểm chứng hệ thống):**
  - Phát hiện và vá 7 lỗi thực tế nghiêm trọng trên `origin/main` (`1cf72c6`): crash `import EcoMap`, disk leak `backend/uploads/`, lỗ hổng phân quyền `localStorage`, lộ API key `firebase_config.py`, thiếu giới hạn 10MB & chặn SVG, async blocking, và số liệu `< 50ms` chưa kiểm chứng.
  - Đo thực tế hiệu năng `best.pt` trên CPU (`Mean: 76.82 ms`, `P50: 75.90 ms`, `P95: 84.29 ms`).
  - Xác minh bằng **30/30 automated tests PASS** (22 Backend + 8 Frontend).
- **CLO4 (35% – Sản phẩm, Báo cáo & Phối hợp nhóm):**
  - **Member A (`quyen`):** Phụ trách `backend/**` (env, `/api/health`, giải mã RAM, giới hạn 10MB, threadpool, latency, benchmark, dọn dead code, 22 backend tests, Install/Operations Guide).
  - **Member B (`huong`):** Phụ trách `frontend/**` & Firebase (`import EcoMap` fix, `firebase.js` env, `wasteCatalog.js`, `ecoRank.js`, 4 ảnh mẫu JPEG thật, `ProtectedRoute` RBAC, `firestore.rules`, `firestore.indexes.json`, 8 frontend tests, User Guide & README).
