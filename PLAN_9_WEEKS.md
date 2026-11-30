# KẾ HOẠCH TRIỂN KHAI 9 TUẦN DỰ ÁN ECOSORT AI THEO RUBRIC PHÁT TRIỂN PHẦN MỀM ỨNG DỤNG GENERATIVE AI

> **Baseline kiểm toán:** Toàn bộ nội dung trong tài liệu này được xây dựng dựa trên kết quả kiểm toán trực tiếp **nhánh `origin/main` mới nhất** (`commit 1cf72c6`, ngày 17/11/2026) tại `D:\AI_Ecosort-CD\AI_Ecosort` (clone từ `https://github.com/tuquyen1512nguyen/AI_Ecosort.git`). Mọi thông số chưa có bằng chứng thực nghiệm (`mAP@0.5 = 89.4%`, độ trễ `< 50ms`, khảo sát `N = 350`, tương thích di động `100%`) đều được đánh dấu là **Chưa kiểm chứng**. Không tạo commit giả, không backdate lịch sử Git, không đánh dấu hoàn thành khi chưa có minh chứng.

---

## 1. Project Overview

- **Tên dự án:** EcoSort AI — Hệ thống phân loại rác thải thông minh ứng dụng Thị giác máy tính (YOLOv8) và AI.
- **Repository GitHub:** `https://github.com/tuquyen1512nguyen/AI_Ecosort.git`
- **Nhánh Baseline:** `origin/main` (`1cf72c6` — `Merge pull request #3 from tuquyen1512nguyen/quyen`).
- **Công nghệ thực tế trên `origin/main`:**
  - **Frontend:** React 18.2, Vite 5.1.4, React Router DOM v6, `react-webcam`, `lucide-react`, Firebase Web SDK v10.8 (`firebase/auth`, `firebase/firestore`).
  - **Backend:** Python, FastAPI, Uvicorn, Pydantic v2, Ultralytics YOLOv8, OpenCV (`opencv-python-headless`), Pillow, NumPy.
  - **AI Model:** `backend/weights/best.pt` (~6.25 MB), `last.pt`, `best.onnx` (chưa dùng trong code suy luận). Cấu hình **22 lớp rác** ánh xạ sang 3 nhóm (`RECYCLABLE`: 5 lớp, `NON_RECYCLABLE`: 11 lớp, `HAZARDOUS`: 6 lớp) kèm `RECYCLABLE_SET`, `NON_RECYCLABLE_SET`, `HAZARDOUS_SET`.
  - **Database & Auth:** Firebase Authentication + Cloud Firestore (tích hợp trực tiếp phía Frontend; phiên đăng nhập hiện lưu `localStorage.currentUser`).
- **Quy mô nhóm:** 2 thành viên — **Member A (`quyen` / `tuquyen1512nguyen`)** và **Member B (`huong` / `huongdthwvai81@gmail.com`)**.

---

## 2. Current Project Status (Trên `origin/main` – `1cf72c6`)

| Hạng mục | Trạng thái hiện tại trên `origin/main` | Ghi chú thực tế từ kiểm toán |
| :--- | :--- | :--- |
| **Git Repository & Branches** | Đã có lịch sử Git thật & sẵn nhánh `main`, `quyen`, `huong` | Ngoài `main` (`1cf72c6`), remote còn có `quyen` (`70d2098`), `huong` (`e98d720`), 6 nhánh `feature/*` chưa merge (gồm `feature/ai-model-yolov8`, `feature/role-based-menu` tại `3236596`) và 1 nhánh lỗi tên `origin/quyen`. Nhiều commit cũ mang tên tác giả `myapp`. |
| **Backend (`backend/`)** | Đã có FastAPI + 9 unit test cơ bản, nhưng **có hồi quy (regression) nghiêm trọng** | `ai_service.py` ghi mọi ảnh upload ra đĩa `uploads/{uuid}_{filename}` và **không bao giờ xóa (disk leak)**, tải YOLO ngay lúc import module, chạy đồng bộ trong `async def`, chỉ trả 1 vật thể (mất `detections[]`, `vietnamese_name`, `confidence` param). `predict.py` thiếu kiểm tra loại file & giới hạn 10MB. Còn dead code `helper.py`, `firebase_config.py`, stub `api/history.py`, `api/auth.py`. |
| **Frontend (`frontend/`)** | Có 12 trang + 9 components (gồm `EcoMap.jsx` & `Footer.jsx`), nhưng **bị lỗi crash ngay khi chạy** | **CRASH BUG:** `App.jsx` dòng 42 dùng `<EcoMap user={user} />` nhưng **quên import `EcoMap`** (`ReferenceError`). `firebase.js` vẫn dùng key giả placeholder. `App.jsx` kiểm tra admin bằng `localStorage.currentUser` (dễ giả mạo trong DevTools) và bị mất route `/profile`, `/admin/*`. Còn 3 God Components (`AdminDashboard` 3.472 dòng, `Profile` 1.448 dòng, `EcoMap` 1.149 dòng). |
| **AI Model & Dataset** | Có `best.pt`, `scripts/verify_env.py`; **thiếu dataset & kết quả đánh giá** | `data.yaml` cứng đường dẫn Windows `D:/Đồ án chuyên ngành 1/...`; không có `results.csv` hay benchmark thực tế → `mAP@0.5 = 89.4%` và `< 50ms` **chưa được kiểm chứng**. |
| **Kiểm thử (Testing)** | **Backend có 9 unittest cơ bản; Frontend có 0 test** | Đã có `backend/tests/test_api.py` (4 test) và `test_settings.py` (5 test), nhưng chưa test `predict_waste_image`, `classify_waste_type`, HTTP 413/422, ảnh lỗi; Frontend chưa cài `vitest`. |
| **Tài liệu (`document/`)** | Có `document/3.1`–`3.5` + `README.md` (Chương 3) | Chưa cập nhật cho `EcoMap`, `Quiz`, `Profile`, `AdminDashboard`; thiếu hoàn toàn tài liệu Chương 1, 2, 4, 5 (UML đầy đủ), 6, 7, 8, 9. |
| **Minh chứng AI (`evidence/`)** | **Chưa có** | Chưa có thư mục `evidence/week-01/`..`week-09/`. |

---

## 3. Source Code Audit (Chi tiết nhánh `origin/main`)

### 3.1. Các tệp & vấn đề kỹ thuật đã xác minh
1. **Backend (`backend/`):**
   - `main.py` (52 dòng): Khởi tạo FastAPI, CORS `localhost:5173`, đăng ký duy nhất `predict_router` (`/api/predict`), `/api/health`, `/`. Không dùng `lifespan` preload.
   - `settings.py` (62 dòng): 22 lớp rác + `RECYCLABLE_SET`, `NON_RECYCLABLE_SET`, `HAZARDOUS_SET`, `CONFIDENCE_THRESHOLD = 0.5`. Thiếu từ điển `VIETNAMESE_NAMES` & `CLASS_SPECIFIC_GUIDES`.
   - `api/predict.py` (39 dòng): Chỉ kiểm tra `if not file or not file.filename`, **không kiểm tra định dạng ảnh**, **không giới hạn 10MB**, **không có tham số `confidence`**, không dùng `response_model=PredictionResponse`.
   - `services/ai_service.py` (113 dòng):
     - **Disk leak:** Ghi file vào `uploads/{uuid}_{file.filename}` bằng `open(file_path, "wb")` và không xóa sau khi suy luận.
     - **Import-time blocking:** `model = YOLO(settings.DETECTION_MODEL)` ở top-level gây chậm/lỗi khi import chạy unit test.
     - **Async blocking:** Gọi `model.predict()` đồng bộ trong `async def`.
     - Chỉ trả 1 vật thể đầu tiên, không có `detections[]`, không có `inference_time_ms`.
   - **Dead code & Secrets:** `helper.py` (Streamlit cũ), `firebase_config.py` (hardcode API key project `waste-detection-1868e`), `api/history.py` (stub), `api/auth.py` (in-memory mock), `services/history_service.py` (stub), `models/waste.py` (unused).
   - **Tests & Scripts:** `backend/tests/test_api.py` (4 unittest), `backend/tests/test_settings.py` (5 unittest), `scripts/verify_env.py` (kiểm tra Python, packages, `best.pt`).
2. **Frontend (`frontend/`):**
   - `src/App.jsx` (61 dòng):
     - **CRITICAL CRASH:** Dòng 42 render `<EcoMap user={user} />` nhưng **không có dòng `import EcoMap from "./pages/EcoMap"`**.
     - **Lỗ hổng bảo mật:** Đọc `localStorage.getItem("currentUser")` thay vì đồng bộ `onAuthStateChanged` + Firestore role → người dùng có thể tự sửa `role: "admin"` trong DevTools để vào `/statistics` (hoặc `/admin`).
     - Chưa gắn route `/profile` và `/admin/*` dù file `Profile.jsx` và `AdminDashboard.jsx` đã tồn tại.
   - `src/firebase.js` (25 dòng): Vẫn dùng dummy placeholder keys (`AIzaSyDummyKeyPlaceholder`), thiếu `.env.example`.
   - `src/components/Navbar.jsx` (299 dòng): Chưa có link tới `/map` (EcoMap) và `/profile` dù `EcoMap.jsx` đã có route `/map`.
   - `src/components/UploadCard.jsx`: 4 ảnh mẫu thử vẫn tạo `Blob` SVG đặt đuôi `.jpg` (gây lỗi Pillow ở Backend).
   - `src/pages/EcoMap.jsx` (1.149 dòng): God Component chứa dữ liệu cứng `DROP_OFF_STATIONS`.
   - `src/pages/AdminDashboard.jsx` (3.472 dòng) & `src/pages/Profile.jsx` (1.448 dòng): God Components; `AdminDashboard.jsx` chứa số `mAP50` giả hardcode và `backendLatency = 42` cố định.
   - `src/pages/Statistics.jsx` & `Quiz.jsx` & `ReportModal.jsx`: Lệch nguồn tính điểm Eco-points giữa Firestore `users/{uid}.ecoPoints`, `history` và `localStorage`.
   - **File rác:** `frontend/src/pages/AdminFeedback.jsx` (unused), `package.json` + `package-lock.json` + `packages.txt` dư ở thư mục gốc.

### 3.2. Kiểm chứng các thông số tuyên bố trong README

| Tuyên bố trong README | Kết quả đối chiếu `origin/main` | Trạng thái |
| :--- | :--- | :--- |
| **22 lớp nhận diện** | Khớp giữa `settings.py` (5+11+6), `data.yaml` (0–21), `Guide.jsx`. | **Đã xác nhận trong cấu hình** (cần test runtime với `best.pt`) |
| **mAP@0.5 = 89.4%** | Không có dataset, `results.csv` hay log validation trong repo. | **Chưa kiểm chứng / Không có bằng chứng** |
| **Thời gian suy luận < 50ms** | Chưa có script benchmark thực tế. | **Chưa kiểm chứng / Không có bằng chứng** |
| **Eco-points & CO2** | Có công thức ở Frontend nhưng lệch nguồn dữ liệu giữa `Quiz`, `ReportModal`, `Statistics`. | **Có lỗi logic đồng bộ** |
| **Tương thích 100% di động** | Có `@media` trong `App.css`, chưa có báo cáo test trên thiết bị thật. | **Chưa kiểm chứng** |

---

## 4. Existing Features (Trên `origin/main`)

| Chức năng | Vị trí code | Trạng thái đánh giá | Ghi chú cụ thể |
| :--- | :--- | :--- | :--- |
| Quét ảnh & Webcam phân loại 22 lớp | `Scan.jsx`, `UploadCard.jsx`, `api/predict.py`, `ai_service.py` | **Đã triển khai nhưng có lỗi** | Backend ghi đĩa không xóa (`uploads/`), không validate định dạng/10MB; Frontend gửi SVG giả `.jpg` ở 4 ảnh mẫu. |
| Bản đồ điểm thu gom (EcoMap) | `pages/EcoMap.jsx`, `App.jsx` | **Đã triển khai nhưng bị lỗi Crash** | `App.jsx` quên `import EcoMap` gây crash ứng dụng; chưa có link trên `Navbar.jsx`. |
| Cẩm nang 22 loại rác | `pages/Guide.jsx`, `GuideCard.jsx` | **Đã triển khai (client-side)** | Tìm kiếm & lọc 3 nhóm hoạt động độc lập; dữ liệu hardcode trùng lặp nhiều file. |
| Đăng nhập / Đăng ký & Phân quyền | `Login.jsx`, `Register.jsx`, `App.jsx`, `firebase.js` | **Đã triển khai nhưng có lỗi cấu hình & bảo mật** | `firebase.js` dùng key giả; `App.jsx` tin vào `localStorage.currentUser` dễ sửa role admin. |
| Lịch sử & Thống kê Eco-points/CO2 | `History.jsx`, `Statistics.jsx` | **Đã triển khai nhưng có lỗi** | Thiếu `firestore.indexes.json` cho `History.jsx`; lệch đồng bộ điểm với `Quiz.jsx` & `ReportModal.jsx`. |
| Trắc nghiệm Sống Xanh (Quiz) | `pages/Quiz.jsx` | **Đã triển khai nhưng chưa đồng bộ** | Điểm cộng vào `users/{uid}.ecoPoints` chưa hiển thị trên `Statistics.jsx`; chưa có trong PRD/README. |
| Hồ sơ (Profile) & Quản trị AI (Admin) | `pages/Profile.jsx`, `AdminDashboard.jsx`, `ModelSandbox.jsx` | **Đã có code nhưng chưa gắn route & nợ kỹ thuật cao** | Mất route trong `App.jsx` sau merge; file 1.448 & 3.472 dòng; dùng nhiều mock/hardcoded `mAP50`. |
| Kiểm thử cơ bản Backend | `backend/tests/test_api.py`, `test_settings.py`, `scripts/verify_env.py` | **Đã có khung cơ bản (9 tests)** | Cần mở rộng sang `pytest` test thực tế `predict_waste_image`, `classify_waste_type`, HTTP 400/413/422. |

---

## 5. Missing Features & Missing Course Deliverables

- **Kỹ thuật:** Sửa crash `import EcoMap`; phục hồi & chuẩn hóa giải mã ảnh trong RAM (xóa disk leak `uploads/`) + `run_in_threadpool` + giới hạn 10MB + `inference_time_ms` + `detections[]`; kết nối Firebase thật qua `.env.example`, `firestore.rules`, `firestore.indexes.json`; khôi phục & bảo vệ route `/profile`, `/admin/*` bằng Firebase Auth thật (không tin `localStorage`); đồng bộ Eco-points; tách 3 God Components (`AdminDashboard`, `Profile`, `EcoMap`); mở rộng `pytest` Backend & thêm mới `vitest` Frontend; script benchmark thực tế.
- **Tài liệu & Minh chứng Rubric:** Thiếu Chương 1, Chương 2 (Prompt Library + v1→v3), Chương 4 (User Flow, Wireframe, AI Design Review), Chương 5 (UML khớp code + Firestore Rules + OpenAPI), Chương 6 (AI Coding & Debugging Log), Chương 7 (Code Quality & AI Code Review), Chương 8 (Test Plan/Cases/Report/Bug Report), Chương 9 (README cập nhật số liệu thật, Install/User/API/Architecture/Handover Guides, Technical Report) và toàn bộ `evidence/week-01/`..`week-09/`.

---

## 6. Issues and Risks

| Mã | Mức độ | Vấn đề thực tế trên `origin/main` | Tuần xử lý |
| :---: | :---: | :--- | :---: |
| **RSK-01** | **Rất cao** | `App.jsx` dòng 42 thiếu `import EcoMap` → ứng dụng Frontend crash ngay khi khởi chạy. | Tuần 1 |
| **RSK-02** | **Rất cao** | `firebase.js` dùng dummy key + `App.jsx` dùng `localStorage.currentUser` cho quyền `admin` (dễ giả mạo). | Tuần 1 & Tuần 5 |
| **RSK-03** | **Cao** | `ai_service.py` ghi mọi ảnh upload ra `uploads/` không xóa (disk leak), chạy sync blocking, mất `detections[]` & `confidence` param. | Tuần 1, 2, 4, 5 |
| **RSK-04** | **Cao** | Số liệu `mAP@0.5 = 89.4%`, `< 50ms`, `N=350` không có bằng chứng gốc trong repo. | Tuần 1, 3, 6, 8 |
| **RSK-05** | **Cao** | `UploadCard.jsx` gửi SVG giả `.jpg` gây lỗi 400/500 ở Backend; thiếu giới hạn 10MB cả FE & BE. | Tuần 3 |
| **RSK-06** | **Trung bình** | Sai lệch đồng bộ Eco-points giữa `Quiz.jsx`, `ReportModal.jsx`, `Statistics.jsx`, `Profile.jsx`. | Tuần 6 |
| **RSK-07** | **Trung bình** | 3 God Components (`AdminDashboard` 3.472 dòng, `Profile` 1.448 dòng, `EcoMap` 1.149 dòng) + dead code (`helper.py`, `firebase_config.py` lộ key, stub `history.py`/`auth.py`). | Tuần 7 |
| **RSK-08** | **Trung bình** | 0 test Frontend; Backend mới có 9 unittest sơ khai; nhiều commit cũ trên `main` đứng tên `myapp` chưa thể hiện rõ đóng góp riêng của `quyen` và `huong`. | Tuần 1–9 |

---

## 7. Rubric Mapping (9 Chương ↔ `origin/main`)

| Tuần | Chương học | Hiện có trên `origin/main` | Cần kiểm tra / chỉnh sửa | Cần làm mới / bổ sung |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Ch.1 – AI Fundamentals** | Có `scripts/verify_env.py`, nhánh `main`/`quyen`/`huong` | Vá lỗi crash `import EcoMap` trong `App.jsx`, đồng bộ `develop` từ `main`, sửa cấu hình `.env` & nâng cấp `/api/health` | `docs/chapter-01/AI_IN_SDLC_ANALYSIS.md`, `BASELINE_AUDIT_LOG.md`, `evidence/week-01/` |
| **2** | **Ch.2 – Prompt Engineering** | Chưa có tài liệu Prompt | Chuẩn hóa `PredictionResponse` & `settings.py` (khôi phục `VIETNAMESE_NAMES`, `CLASS_SPECIFIC_GUIDES`) | Tạo `wasteCatalog.js`, `ecoRank.js`; `PROMPT_LIBRARY.md`, `PROMPT_ITERATION_LOG.md` (v1→v3), `AI_WORKFLOW.md` |
| **3** | **Ch.3 – Requirement Analysis** | Có `document/3.1`–`3.5` | Cập nhật `3.1`–`3.5` thêm `EcoMap`, `Quiz`, `Profile`, `Admin`; sửa `ai_service.py` (decode RAM xóa disk leak), giới hạn 10MB, thay 4 ảnh SVG bằng ảnh thật | `REQUIREMENT_GAP_ANALYSIS.md`, cập nhật RTM, `evidence/week-03/` |
| **4** | **Ch.4 – Product Design** | Có UI 12 trang + `EcoMap` + `Footer` | Đo `inference_time_ms` + trả `detections[]`; nâng cấp `ResultCard`, `Navbar` (thêm `/map`, `/profile`), tối ưu mobile | `USER_FLOWS.md`, `WIREFRAMES_AND_PROTOTYPE.md`, `AI_DESIGN_REVIEW.md` (Trước–Sau) |
| **5** | **Ch.5 – Software Design** | Có DFD & 1 Sequence trong `3.3` | Đưa YOLO vào `run_in_threadpool` + `lifespan` preload; thay auth `localStorage` bằng Firebase `onAuthStateChanged` + `ProtectedRoute`/`AdminRoute` | `firestore.rules`, `firestore.indexes.json`, `ARCHITECTURE_AND_UML.md`, `DATABASE_SCHEMA.md`, `API_SPECIFICATION.md` |
| **6** | **Ch.6 – AI Coding** | Có `ModelSandbox`, `Quiz`, `Statistics`, `Profile` | Nối `confidence` param FE↔BE; đồng bộ Eco-points qua Firestore; chuẩn hóa `logging` Python | `backend/scripts/benchmark_inference.py`, `BENCHMARK_RESULTS.md`, `AI_CODING_AND_DEBUGGING_LOG.md` |
| **7** | **Ch.7 – Refactoring & Review** | 3 God Components + dead code + lộ API key | Xóa `helper.py`, `firebase_config.py`, stub `history.py`/`auth.py`, `AdminFeedback.jsx`, rác root; tách `AdminDashboard`, `Profile`, `EcoMap` | `CODE_QUALITY_AND_REFACTORING_REPORT.md`, `AI_CODE_REVIEW_LOG.md` |
| **8** | **Ch.8 – Software Testing** | Có 9 unittest BE (`test_api.py`, `test_settings.py`) | Mở rộng `pytest` Backend (≥18 tests, test `ai_service` + HTTP 400/413/422) | Cài & viết `vitest` Frontend (≥14 tests), test 30–50 ảnh thật & Mobile; `TEST_PLAN`, `TEST_CASES`, `TEST_REPORT`, `BUG_REPORT` |
| **9** | **Ch.9 – Technical Docs** | Có `README.md` cũ | Cập nhật `README.md` đúng số liệu đo thật; vá bug tồn đọng từ Tuần 8; Clean Install Test | `INSTALLATION_AND_OPERATIONS_GUIDE.md`, `USER_GUIDE.md`, `TECHNICAL_REPORT.md`, `HANDOVER_GUIDE.md`, Slide bảo vệ |

---

## 8. CLO2 / CLO3 / CLO4 Mapping

- **CLO2 (30%):** Prompt Library + nhật ký cải tiến v1→v3 (Tuần 2) và minh chứng sử dụng AI xuyên suốt 9 tuần tại `evidence/week-01/`..`week-09/`.
- **CLO3 (35%):** Phát hiện và khắc phục có hệ thống các lỗi thật trên `origin/main` (crash `EcoMap`, disk leak `uploads/`, lỗ hổng `localStorage` admin, SVG sample bug, fake `mAP50`, lệch Eco-points), xác minh bằng benchmark thật, `pytest`, `vitest` và AI Verification Checklist.
- **CLO4 (35%):** Sản phẩm chạy ổn định từ bản cài sạch, báo cáo 9 chương trung thực, lịch sử Git minh bạch (tách rõ đóng góp của `quyen` và `huong` qua nhánh riêng & PR review chéo, giữ nguyên commit gốc).

---

## 9. Member A Responsibilities (`quyen` – `tuquyen1512nguyen`)

- **Code sở hữu:** Toàn bộ `backend/**` (`main.py`, `settings.py`, `api/predict.py`, `services/ai_service.py`, `services/image_service.py`, `models/prediction.py`, `scripts/benchmark_inference.py`, `backend/tests/*`, `train/data.yaml`) và `scripts/verify_env.py`.
- **Tài liệu & Review:** Phần Backend/AI Chương 1, 2, 3 (`3.3`/`3.5`), 5 (Architecture, UML BE, OpenAPI), 6 (Benchmark & Coding Log), 7 (Refactoring BE), 8 (`pytest` & đánh giá 30–50 ảnh thật), 9 (Install/Operations/Handover Guides); review chéo PR Frontend & `firestore.rules` của Member B.

---

## 10. Member B Responsibilities (`huong` – `huongdthwvai81@gmail.com`)

- **Code sở hữu:** Toàn bộ `frontend/**` (`App.jsx`, `firebase.js`, `api/wasteAPI.js`, `constants/wasteCatalog.js`, `utils/ecoRank.js`, `components/*`, `pages/*`, `public/samples/*`, `src/__tests__/*`), `firestore.rules`, `firestore.indexes.json`.
- **Tài liệu & Review:** Phần Product/UI/FE Chương 1, 2, 3 (`3.1`/`3.2`/`3.4`), 4 (User Flows, Wireframes, AI Design Review), 5 (UML hành vi & Firestore Schema), 6 (Coding/Debug Log FE), 7 (Tách 3 God Components & Code Quality FE), 8 (`vitest` & E2E/Mobile Bug Report), 9 (`README.md`, `USER_GUIDE.md`, `TECHNICAL_REPORT.md`); review chéo PR Backend của Member A.

---

## 11. Detailed 9-Week Plan (Tóm tắt mục tiêu, sản phẩm & kiểm chứng từng tuần)

> Bảng phân chia nhiệm vụ code chi tiết từng file, phụ thuộc chéo, cách kiểm tra và lệnh Git PowerShell cho 2 máy nằm tại [`DEVELOPMENT_TASKS_9_WEEKS.md`](./DEVELOPMENT_TASKS_9_WEEKS.md). Danh sách Task ID & trạng thái nằm tại [`TASK_TRACKER.md`](./TASK_TRACKER.md).

- **Tuần 1 (Ch.1 – AI Fundamentals):** Tạo nhánh `develop` từ `origin/main` (`1cf72c6`); Member A sửa `backend/main.py` (preload + enrich `/api/health`) & tạo `backend/.env.example`, chạy `scripts/verify_env.py`; Member B vá lỗi crash `import EcoMap` trong `App.jsx`, tạo `frontend/.env.example`, cập nhật `firebase.js` cảnh báo thiếu `.env`; cùng viết `AI_IN_SDLC_ANALYSIS.md` & `BASELINE_AUDIT_LOG.md`.
- **Tuần 2 (Ch.2 – Prompt Engineering):** Member A khôi phục `VIETNAMESE_NAMES` & `CLASS_SPECIFIC_GUIDES` trong `settings.py`, mở rộng `PredictionResponse` (`inference_time_ms`, `detections[]`); Member B tạo `frontend/src/constants/wasteCatalog.js` & `utils/ecoRank.js`; cùng xây dựng `PROMPT_LIBRARY.md`, `PROMPT_ITERATION_LOG.md` (≥6 chuỗi v1→v3) và `AI_WORKFLOW.md`.
- **Tuần 3 (Ch.3 – Requirement Analysis & Product):** Member A sửa `ai_service.py` dùng giải mã RAM (`decode_image_bytes`) **xóa hoàn toàn disk leak `uploads/`**, thêm giới hạn 10MB (HTTP 413) & validate ảnh thật trong `api/predict.py`; Member B thay 4 ảnh mẫu SVG trong `UploadCard.jsx` bằng 4 ảnh `.jpg` thật, sửa `Scan.jsx` (`URL.revokeObjectURL`, validate 10MB, `onUserMediaError`); cùng cập nhật `document/3.1`–`3.5` (v1.1.0, bổ sung `EcoMap`, `Quiz`, `Profile`, `Admin`) & `REQUIREMENT_GAP_ANALYSIS.md`.
- **Tuần 4 (Ch.4 – Product Design):** Member A đo `inference_time_ms` thật bằng `time.perf_counter()` và trả đầy đủ mảng `detections[]` sắp xếp giảm dần; Member B nâng cấp `ResultCard.jsx` (hiển thị ms thật & đa vật thể), cập nhật `Navbar.jsx` (thêm `/map`, `/profile`), áp dụng `wasteCatalog.js` và lập `USER_FLOWS.md`, `WIREFRAMES_AND_PROTOTYPE.md`, `AI_DESIGN_REVIEW.md` (Trước–Sau).
- **Tuần 5 (Ch.5 – Software Design & Architecture):** Member A đưa `model.predict()` vào `run_in_threadpool`, khôi phục `lifespan` preload trong `main.py`, hoàn thiện `ARCHITECTURE_AND_UML.md` (BE/ADR) & `API_SPECIFICATION.md`; Member B viết `firestore.rules` (chặn leo thang `role`) + `firestore.indexes.json`, thay xác thực `localStorage` trong `App.jsx` bằng Firebase `onAuthStateChanged` + `ProtectedRoute`/`AdminRoute` bảo vệ `/profile`, `/statistics`, `/admin/*`, hoàn thiện `DATABASE_SCHEMA.md` & UML hành vi.
- **Tuần 6 (Ch.6 – AI Coding):** Member A viết `backend/scripts/benchmark_inference.py` chạy đo độ trễ thật (`BENCHMARK_RESULTS.md`), chuẩn hóa `logging` Python; Member B nối `confidence` query param trong `wasteAPI.js` & `ModelSandbox.jsx`, đồng bộ **Eco-points** thống nhất qua Firestore cho `Scan`, `Quiz`, `ReportModal`, `Statistics`, `Profile`; cùng viết `AI_CODING_AND_DEBUGGING_LOG.md`.
- **Tuần 7 (Ch.7 – Refactoring & Code Review):** Member A xóa `backend/helper.py`, `firebase_config.py`, stub `api/history.py`, `api/auth.py`, `services/history_service.py`, `models/waste.py`, sửa đường dẫn cứng `train/data.yaml`, chạy `ruff`; Member B tách 3 God Components (`AdminDashboard.jsx`, `Profile.jsx`, `EcoMap.jsx` thành các module ≤500 dòng, tách `stationsData.js`), xóa `mAP50` giả, xóa `AdminFeedback.jsx` & rác thư mục gốc (`package.json`, `packages.txt`); cùng review chéo PR và viết `CODE_QUALITY_AND_REFACTORING_REPORT.md`, `AI_CODE_REVIEW_LOG.md`.
- **Tuần 8 (Ch.8 – Software Testing):** Member A nâng cấp `backend/tests/` sang `pytest` (≥18 tests: `test_ai_service.py`, `test_image_service.py`, `test_predict_api.py`, `test_settings.py`) và test thực tế trên 30–50 ảnh thật; Member B cài `vitest` + React Testing Library viết ≥14 unit/component tests (`ecoRank`, `wasteCatalog`, `Guide`, `ResultCard`, `UploadCard`, `EcoMap`), chạy System/Mobile E2E; cùng hoàn thiện `TEST_PLAN.md`, `TEST_CASES.md`, `TEST_REPORT.md`, `BUG_REPORT.md`.
- **Tuần 9 (Ch.9 – AI Technical Documentation & Release):** Vá bug tồn đọng từ Tuần 8; Member A chạy Clean Install Test và viết `INSTALLATION_AND_OPERATIONS_GUIDE.md`, `HANDOVER_GUIDE.md`; Member B cập nhật `README.md` theo số liệu đo thật và viết `USER_GUIDE.md`; cùng hoàn thiện `TECHNICAL_REPORT.md`, rà soát `evidence/week-01..09`, mở Release PR `develop` → `main` và diễn tập bảo vệ.

---

## 12. Weekly Tasks & 13. Weekly Deliverables

- Chi tiết toàn bộ 35 Task ID, Assignee, Priority, Status và Deliverable xem tại [`TASK_TRACKER.md`](./TASK_TRACKER.md).
- Chi tiết file code, phụ thuộc chéo và kiểm chứng từng tuần xem tại [`DEVELOPMENT_TASKS_9_WEEKS.md`](./DEVELOPMENT_TASKS_9_WEEKS.md).

---

## 14. AI Prompt Examples & 15. AI Verification Checklist

- **Bộ Prompt mẫu:** Tập trung giải quyết đúng lỗi thực tế trên `origin/main` (vá `import EcoMap` & Firebase auth sync, xóa disk leak `uploads/`, viết `firestore.rules` chống leo thang `role`, tách `AdminDashboard`/`Profile`/`EcoMap`, mở rộng `pytest` & `vitest`).
- **AI Verification Checklist (7 bước bắt buộc trước mọi commit):**
  - [ ] Đúng file/hàm/collection thực tế trên `origin/main`.
  - [ ] Không có số liệu bịa đặt (No Hallucinated Metrics).
  - [ ] Chạy thực nghiệm thành công (`uvicorn`, `npm run dev`, `npm run build`, `pytest`, `vitest`).
  - [ ] Không lộ API key/mật khẩu; không tin `localStorage` cho phân quyền admin.
  - [ ] Nhất quán với UML, Firestore Schema và OpenAPI Spec.
  - [ ] Đã được thành viên còn lại Review & Approve trên Pull Request.
  - [ ] Đã lưu đủ 8 mục minh chứng tại `evidence/week-XX/`.

---

## 16. Git Commit Plan (Tương thích với nhánh sẵn có trên GitHub)

- **Giữ nguyên 100% lịch sử gốc** (`1cf72c6` trở về trước); không backdate, không force-push.
- **Tạo nhánh `develop` từ `origin/main` (`1cf72c6`)**. Mỗi tuần Member A tạo nhánh `quyen/week-XX-...`, Member B tạo nhánh `huong/week-XX-...` từ `develop`, mở PR vào `develop` để review chéo. (Có thể dọn nhánh đặt nhầm tên `origin/origin/quyen` nếu nhóm đồng ý, nhưng không xóa lịch sử trên `main`).
- **Quy chuẩn commit:** `<type>(ch<1..9>-<be|fe|docs>): <mô tả cụ thể>`. Bảng theo dõi commit mặc định `NOT STARTED` nằm trong [`TASK_TRACKER.md`](./TASK_TRACKER.md) và [`DEVELOPMENT_TASKS_9_WEEKS.md`](./DEVELOPMENT_TASKS_9_WEEKS.md).

---

## 17. Evidence Management & 18. Testing Plan

- Quản lý minh chứng theo cấu trúc `evidence/week-01/`..`week-09/` xem chi tiết tại [`AI_EVIDENCE_GUIDE.md`](./AI_EVIDENCE_GUIDE.md).
- Chiến lược kiểm thử: nâng cấp từ 9 unittest có sẵn ở `backend/tests/` lên ≥18 `pytest` (Unit + Integration + real `best.pt`), thêm mới ≥14 `vitest` + React Testing Library ở Frontend, kết hợp đánh giá 30–50 ảnh thật và kiểm thử Mobile E2E.

---

## 19. Final Acceptance Criteria & 20. Final Submission Checklist

- [ ] Ứng dụng chạy sạch không crash (`EcoMap`, `Profile`, `AdminDashboard` đều hoạt động); không còn disk leak ở `backend/uploads/`.
- [ ] Phân quyền Admin xác thực qua Firebase Auth + Firestore + `firestore.rules` (không dựa vào `localStorage.currentUser`); không còn hardcoded API key (`firebase_config.py` đã xóa).
- [ ] 4 ảnh mẫu trong `UploadCard.jsx` là ảnh thật; Eco-points đồng bộ chính xác toàn hệ thống; 3 God Components đã được tách module ≤500 dòng.
- [ ] `pytest` (Backend) và `vitest` (Frontend) pass 100%; có `BENCHMARK_RESULTS.md` và `TEST_REPORT.md` đo thật.
- [ ] Đủ tài liệu 9 chương (`docs/chapter-01/`..`chapter-09/` + `document/3.1`–`3.5` v1.1.0), `README.md` trung thực 100%, và đủ minh chứng `evidence/week-01/`..`week-09/`.
- [ ] Lịch sử Git trên `develop` → `main` thể hiện rõ đóng góp cân bằng của `quyen` và `huong` qua Pull Request cross-review thật.
