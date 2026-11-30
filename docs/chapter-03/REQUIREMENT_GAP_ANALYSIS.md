# BÁO CÁO ĐỐI CHIẾU YÊU CẦU & SOURCE CODE (REQUIREMENT GAP ANALYSIS) – CHƯƠNG 3

- **Baseline đối chiếu:** `document/3.1`–`3.5` (v1.0.0) vs nhánh `origin/main` (`1cf72c6`) + cải tiến Tuần 1–3.
- **Thực hiện:** Member A (`quyen`) & Member B (`huong`).

## 1. Bảng đối chiếu chênh lệch giữa Tài liệu cũ và Code thực tế

| Tính năng | Có trong code `origin/main`? | Có trong PRD `3.2` v1.0.0? | Khoảng trống & Hành động khắc phục |
| :--- | :---: | :---: | :--- |
| FR-1: Tải ảnh & Webcam | Có (`Scan.jsx`, `UploadCard.jsx`) | Có | Đã bổ sung giới hạn 10MB (HTTP 413) ở `api/predict.py` & `wasteAPI.js`, thay thế giải mã RAM xóa disk leak `uploads/`, tạo 4 ảnh `.jpg` mẫu thật tại `public/samples/`. |
| FR-2: Suy luận YOLOv8 22 lớp | Có (`ai_service.py`, `best.pt`) | Có | Khôi phục `VIETNAMESE_NAMES`, `CLASS_SPECIFIC_GUIDES`, đa vật thể `detections[]`, `inference_time_ms` và tham số `confidence`. |
| FR-3..FR-7: Hướng dẫn, Auth, Lịch sử, Thống kê, Cẩm nang | Có | Có | Chuyển Auth từ `localStorage` sang Firebase `onAuthStateChanged` + Firestore RBAC; bổ sung `firestore.rules` & `firestore.indexes.json`. |
| **FR-8: Bản đồ điểm thu gom (EcoMap)** | Có (`pages/EcoMap.jsx`) | **Thiếu** | Bổ sung đặc tả FR-8 + vá lỗi crash thiếu `import EcoMap` trong `App.jsx`. |
| **FR-9: Trắc nghiệm Sống Xanh (Quiz)** | Có (`pages/Quiz.jsx`) | **Thiếu** | Bổ sung đặc tả FR-9 + đồng bộ điểm thưởng Quiz vào công thức Eco-points. |
| **FR-10: Hồ sơ cá nhân (Profile)** | Có (`pages/Profile.jsx`) | **Thiếu** | Bổ sung đặc tả FR-10 + khôi phục route `/profile` có `ProtectedRoute`. |
| **FR-11: Báo lỗi nhận diện & Quản trị AI (Active Learning)** | Có (`ReportModal.jsx`, `AdminDashboard.jsx`, `ModelSandbox.jsx`) | **Thiếu** | Bổ sung đặc tả FR-11 + bảo vệ `/admin/*` bằng `AdminRoute` & `firestore.rules`. |

## 2. Xử lý các số liệu chưa kiểm chứng trong tài liệu v1.0.0
- `mAP@0.5 = 89.4%` và độ trễ `< 50ms` trong `3.1`, `3.2`, `3.5`: Đánh dấu là **Mục tiêu thiết kế / Chưa kiểm chứng** do repo không chứa dataset/log huấn luyện gốc; thay bằng số liệu đo thực nghiệm ở Tuần 6 (`BENCHMARK_RESULTS.md`) và Tuần 8 (`TEST_REPORT.md`).
- Khảo sát `N = 350` trong `3.1`: Gắn nhãn là **số liệu giả định/tham khảo ban đầu** (chưa kèm dữ liệu khảo sát gốc).
