# KẾ HOẠCH PHÁT TRIỂN CODE 9 TUẦN CHO 2 THÀNH VIÊN – DỰ ÁN ECOSORT AI (`origin/main` `1cf72c6`)

> **Baseline thực tế:** Đã kiểm toán trực tiếp trên nhánh `origin/main` (`commit 1cf72c6`, 17/11/2026) tại `D:\AI_Ecosort-CD\AI_Ecosort` (clone từ `https://github.com/tuquyen1512nguyen/AI_Ecosort.git`).
> **Hai thành viên:**
> - **Member A:** nhánh `quyen` (`tuquyen1512nguyen`)
> - **Member B:** nhánh `huong` (`huongdthwvai81@gmail.com`)
>
> **Lưu ý bảo mật & Git:** Không lưu mật khẩu GitHub vào file hay lệnh Git (đăng nhập bằng Git Credential Manager / PAT). Không backdate, không sửa commit gốc `1cf72c6` trở về trước.

---

## 1. PHÂN TÍCH KHẢ NĂNG CHIA CODE (TRÊN `origin/main` `1cf72c6`)

### 1.1. Phân loại các module thực tế

| Nhóm chức năng | Đường dẫn thực tế trên `origin/main` | Tình trạng đã xác minh |
| :--- | :--- | :--- |
| **Backend App & Config** | `backend/main.py` (52 dòng), `backend/settings.py` (62 dòng, 22 lớp + 3 `*_SET`), `backend/requirements.txt`, `scripts/verify_env.py`, dead code: `helper.py`, `firebase_config.py` (lộ API key) | `main.py` chỉ đăng ký `predict_router`, `/api/health`, `/`. `settings.py` thiếu `VIETNAMESE_NAMES` & `CLASS_SPECIFIC_GUIDES`. |
| **API Layer** | `backend/api/predict.py` (39 dòng), `models/prediction.py`; unused stubs: `api/history.py`, `api/auth.py`, `models/user.py`, `models/waste.py` | `predict.py` chưa kiểm tra loại file ảnh, chưa có giới hạn 10MB, chưa có tham số `confidence`, chưa gắn `response_model=PredictionResponse`. |
| **AI & Computer Vision** | `backend/services/ai_service.py` (113 dòng), `services/image_service.py`, `weights/best.pt`, `best.onnx`, `train/data.yaml`, `train.py` | **3 lỗi lớn:** (1) ghi ảnh upload ra `uploads/{uuid}_{filename}` và không xóa (**disk leak**); (2) load `YOLO()` ở top-level lúc import; (3) chạy `model.predict()` đồng bộ trong `async def`, chỉ trả 1 vật thể đầu tiên. |
| **Database & Auth (Firebase)** | Phía Frontend: `frontend/src/firebase.js` (dummy key), `App.jsx` (dùng `localStorage.currentUser`!), `Login.jsx`, `Register.jsx`, `Scan.jsx`, `History.jsx`, `Statistics.jsx`, `Quiz.jsx`, `Profile.jsx`, `ReportModal.jsx`, `AdminDashboard.jsx` | **Lỗ hổng bảo mật:** `App.jsx` kiểm tra `user?.role === "admin"` từ `localStorage.currentUser` (dễ sửa trong DevTools). Thiếu `.env.example`, `firestore.rules`, `firestore.indexes.json`. |
| **Frontend UI** | `App.jsx`, `App.css`, `api/wasteAPI.js`, `components/Navbar.jsx`, `Footer.jsx`, `UploadCard.jsx`, `ResultCard.jsx`, `HistoryItem.jsx`, `GuideCard.jsx`, `ReportModal.jsx`, `ModelSandbox.jsx`, `pages/*` (12 trang gồm `EcoMap.jsx`) | **CRASH BUG:** `App.jsx` dòng 42 dùng `<EcoMap user={user} />` nhưng **quên `import EcoMap`**. Mất route `/profile`, `/admin/*`. Còn 3 God Components: `AdminDashboard.jsx` (3.472 dòng), `Profile.jsx` (1.448 dòng), `EcoMap.jsx` (1.149 dòng). `UploadCard.jsx` gửi SVG giả `.jpg`. |
| **Testing** | `backend/tests/test_api.py` (4 unittest), `backend/tests/test_settings.py` (5 unittest); Frontend: **0 test** | Backend mới có 9 test cơ bản, chưa test `ai_service` hay HTTP 400/413/422; Frontend chưa cài `vitest`. |

### 1.2. Phân tách Độc lập vs Phối hợp & File dễ Conflict
- **Phát triển độc lập:** Member A (`backend/**`, `scripts/verify_env.py`) ↔ Member B (`frontend/**`, `firestore.rules`, `firestore.indexes.json`).
- **Phối hợp theo API Contract:** `POST /api/predict?confidence=...` + `PredictionResponse` (`inference_time_ms`, `detections[]`, HTTP 413/400/422) giữa `backend/api/predict.py` (A) và `frontend/src/api/wasteAPI.js` / `ResultCard.jsx` / `ModelSandbox.jsx` (B); review chéo `firestore.rules` & `ProtectedRoute.jsx`.
- **File dễ conflict:** `README.md`, `document/3.3`, `document/3.5`, `TASK_TRACKER.md`. Quy tắc: Member A không sửa `frontend/src/*`, Member B không sửa `backend/*`; luôn `git pull` từ `develop` trước khi tạo nhánh tuần mới.

---

## 2. PHÂN CHIA TRÁCH NHIỆM HAI THÀNH VIÊN

- **Member A (`quyen` – `tuquyen1512nguyen`):** Làm chủ toàn bộ Backend FastAPI, AI YOLOv8, sửa disk leak & async threadpool, API Contract, Benchmark thực tế, mở rộng `pytest` & đánh giá 30–50 ảnh thật; review chéo mọi PR Frontend & `firestore.rules` của Member B.
- **Member B (`huong` – `huongdthwvai81@gmail.com`):** Làm chủ toàn bộ Frontend React/Vite, sửa crash `import EcoMap`, khôi phục Firebase Auth + RBAC (bỏ `localStorage` auth), `firestore.rules` & `firestore.indexes.json`, sửa lỗi SVG sample, đồng bộ Eco-points, tách 3 God Components (`AdminDashboard`, `Profile`, `EcoMap`), viết `vitest` & E2E Mobile; review chéo mọi PR Backend của Member A.

---

## 3. PHÂN CHIA NHIỆM VỤ CODE CHI TIẾT THEO 9 TUẦN (ĐỦ 10 CỘT)

| Tuần & Chương (Barem) | Mục tiêu phát triển | Nhiệm vụ code Member A (`quyen` – `tuquyen1512nguyen`) | Nhiệm vụ code Member B (`huong` – `huongdthwvai81@gmail.com`) | Đường dẫn file/module cần làm | Quan hệ phụ thuộc | Kết quả cần đạt | Cách kiểm tra kết quả | Commit dự kiến Member A | Commit dự kiến Member B |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Tuần 1**<br>Ch.1: AI Fundamentals | Sửa lỗi crash khởi chạy, thiết lập nhánh `develop` chuẩn & cấu hình `.env` an toàn | 1. Tạo nhánh `develop` từ `origin/main` (`1cf72c6`).<br>2. Chạy `python scripts/verify_env.py` kiểm tra môi trường.<br>3. Tạo `backend/.env.example` (`DETECTION_MODEL`, `CONFIDENCE_THRESHOLD`, `ALLOWED_ORIGINS`).<br>4. Nâng cấp `GET /api/health` trong `backend/main.py` trả thêm tên weights & trạng thái nạp model. | 1. Mở `frontend/src/App.jsx` (dòng 42): **vá lỗi crash thiếu `import EcoMap from "./pages/EcoMap"`**.<br>2. Tạo `frontend/.env.example` và cập nhật `frontend/src/firebase.js` xuất thêm cờ `isFirebaseConfigured` cảnh báo rõ khi chưa cấu hình `.env`.<br>3. Kiểm tra `checkServerHealth()` trong `wasteAPI.js` và gắn badge trạng thái Backend trên `Scan.jsx`. | **A:** `backend/main.py`, `backend/.env.example`, `scripts/verify_env.py`<br>**B:** `frontend/src/App.jsx`, `frontend/src/firebase.js`, `frontend/.env.example`, `frontend/src/api/wasteAPI.js`, `frontend/src/pages/Scan.jsx` | Member B gọi `/api/health` do Member A nâng cấp để hiển thị trạng thái Online/Offline. | Ứng dụng Frontend chạy lên không crash (`EcoMap` mở được tại `/map`); Backend trả health diagnostics đầy đủ; có `.env.example` cho cả 2 phía. | Chạy `python scripts/verify_env.py` & `uvicorn main:app` → gọi `/api/health`; chạy `npm run dev` → truy cập `/` và `/map` không lỗi console. | `feat(ch1-be): add backend env template and enrich /api/health diagnostics` | `fix(ch1-fe): fix missing EcoMap import crash and add Firebase env validation` |
| **Tuần 2**<br>Ch.2: Prompt Engineering | Chuẩn hóa Data Contract Backend và tạo Single Source of Truth 22 lớp rác ở Frontend | 1. Mở `backend/settings.py`: khôi phục từ điển `VIETNAMESE_NAMES` & `CLASS_SPECIFIC_GUIDES` cho đủ 22 lớp (đang bị thiếu trên `main`).<br>2. Mở `backend/models/prediction.py`: bổ sung trường `inference_time_ms: float` vào `PredictionResponse`. | 1. Tạo `frontend/src/constants/wasteCatalog.js` gom toàn bộ 22 lớp rác (id, name, type, color, guide, decomposition, tip) vào 1 nguồn duy nhất.<br>2. Tạo `frontend/src/utils/ecoRank.js` gom công thức tính Eco-points, CO2 và 4 cấp Eco-Rank dùng chung. | **A:** `backend/settings.py`, `backend/models/prediction.py`<br>**B:** `frontend/src/constants/wasteCatalog.js`, `frontend/src/utils/ecoRank.js` | Member A chốt schema `PredictionResponse` & 22 tên VN để Member B đồng bộ 1-1 trong `wasteCatalog.js`. | Backend có đủ hướng dẫn chi tiết 22 lớp & schema mới; Frontend có 2 module dùng chung sạch, sẵn sàng tích hợp. | Chạy `python -m unittest discover -s backend/tests` (9 tests cũ vẫn pass); chạy `npm run build` tại `frontend/` không lỗi. | `feat(ch2-be): restore 22-class Vietnamese guides and extend PredictionResponse schema` | `feat(ch2-fe): create shared wasteCatalog and ecoRank single-source-of-truth modules` |
| **Tuần 3**<br>Ch.3: Requirement Analysis & Product | Xóa lỗ hổng disk leak Backend, áp đặt ràng buộc 10MB & sửa lỗi ảnh mẫu SVG | 1. Sửa `backend/services/ai_service.py`: thay việc ghi file xuống `uploads/{uuid}_{filename}` (disk leak) bằng giải mã ảnh trực tiếp trong RAM (`decode_image_bytes` từ `image_service.py`).<br>2. Sửa `backend/api/predict.py`: thêm validate định dạng ảnh (JPG/PNG/WebP), chặn file > **10MB** (HTTP `413`), gắn `response_model=PredictionResponse`. | 1. Sửa `frontend/src/components/UploadCard.jsx`: thay 4 ảnh mẫu SVG giả `.jpg` bằng **4 ảnh rác thật** lưu tại `frontend/public/samples/`.<br>2. Sửa `frontend/src/pages/Scan.jsx`: thêm validate kích thước ≤10MB phía client, gọi `URL.revokeObjectURL()` tránh rò rỉ RAM, thêm `onUserMediaError` hiển thị thông báo khi bị chặn quyền camera. | **A:** `backend/services/ai_service.py`, `backend/api/predict.py`, `backend/services/image_service.py`<br>**B:** `frontend/public/samples/*`, `frontend/src/components/UploadCard.jsx`, `frontend/src/pages/Scan.jsx` | Member B test 4 ảnh mẫu thật và file >10MB trực tiếp với `POST /api/predict` của Member A. | Thư mục `backend/uploads/` không bị phình file rác; 4 ảnh mẫu quét thành công HTTP 200; file >10MB trả 413; từ chối camera hiện cảnh báo rõ. | Gửi ảnh thật qua `/scan` kiểm tra `backend/uploads/` vẫn trống; thử bấm 4 ảnh mẫu; thử upload file >10MB và file `.txt` đổi đuôi `.jpg`. | `fix(ch3-be): switch to in-memory image decoding, fix disk leak, and enforce 10MB limit` | `fix(ch3-fe): replace broken SVG samples with real images and handle camera/size validation` |
| **Tuần 4**<br>Ch.4: Product Design | Hỗ trợ trả đa vật thể + độ trễ thật & cải thiện UI/UX theo AI Design Review | 1. Cập nhật `backend/services/ai_service.py`: đo `inference_time_ms` bằng `time.perf_counter()`, trích xuất toàn bộ vật thể phát hiện vào mảng `detections[]` (sắp xếp giảm dần theo `confidence`), gắn `vietnamese_name` & `CLASS_SPECIFIC_GUIDES` từ `settings.py`.<br>2. Mở query param `confidence: Optional[float]` (`0.0`–`1.0`) trên `api/predict.py`. | 1. Nâng cấp `ResultCard.jsx`: hiển thị `inference_time_ms` thật và danh sách các vật thể phụ khi `total_detected > 1`.<br>2. Cập nhật `Navbar.jsx`: thêm link điều hướng tới `/map` (EcoMap) và `/profile`, tối ưu mobile drawer.<br>3. Áp dụng `wasteCatalog.js` vào `Guide.jsx`, `ResultCard.jsx`, `HistoryItem.jsx`, `ReportModal.jsx`. | **A:** `backend/services/ai_service.py`, `backend/api/predict.py`<br>**B:** `frontend/src/components/ResultCard.jsx`, `Navbar.jsx`, `ReportModal.jsx`, `HistoryItem.jsx`, `pages/Guide.jsx`, `App.css` | `ResultCard.jsx` (B) đọc `inference_time_ms`, `vietnamese_name`, `detections[]` từ `ai_service.py` (A). | UI hiển thị độ trễ suy luận thật & đa vật thể; điều hướng tới EcoMap/Profile mượt trên Desktop & Mobile (390px). | Quét ảnh nhiều vật thể (vd: chai + lon) → xem `ResultCard` hiện đầy đủ & ms thật; kiểm tra responsive 390px trên DevTools. | `feat(ch4-be): return multi-object detections, confidence param, and real latency` | `feat(ch4-fe): upgrade ResultCard multi-detection UX, Navbar EcoMap link, and shared catalog` |
| **Tuần 5**<br>Ch.5: Software Design & Architecture | Tối ưu kiến trúc non-blocking Backend & vá lỗ hổng bảo mật phân quyền `localStorage` | 1. Refactor `backend/services/ai_service.py`: bỏ load `YOLO()` ở top-level (dùng lazy singleton `get_model()`), chạy `model.predict()` qua `fastapi.concurrency.run_in_threadpool`.<br>2. Cập nhật `backend/main.py`: dùng `lifespan` preload model và cấu hình CORS từ biến môi trường; hoàn thiện OpenAPI docs. | 1. Tạo `firestore.rules` (chặn user thường đọc/sửa dữ liệu người khác và **chặn tự sửa `role` thành `admin`**) & `firestore.indexes.json` cho query `History.jsx`.<br>2. Tạo `frontend/src/components/ProtectedRoute.jsx` (hỗ trợ `requireAdmin`).<br>3. Refactor `App.jsx` & `Login.jsx`: bỏ tin vào `localStorage.currentUser`, dùng Firebase `onAuthStateChanged` + đọc `users/{uid}.role` từ Firestore; khôi phục route `/profile` và `/admin/*` có bảo vệ `AdminRoute`. | **A:** `backend/main.py`, `backend/services/ai_service.py`<br>**B:** `firestore.rules`, `firestore.indexes.json`, `frontend/src/components/ProtectedRoute.jsx`, `frontend/src/App.jsx`, `frontend/src/pages/Login.jsx`, `Navbar.jsx` | Member A review `firestore.rules` và `ProtectedRoute.jsx` của Member B để đảm bảo không còn lỗ hổng leo thang đặc quyền. | Backend không chặn event loop & dễ import chạy test; sửa `localStorage` trong DevTools không còn vào được `/admin` hay `/statistics`. | Gửi 5 request `/api/predict` đồng thời; thử sửa `localStorage` bằng user thường rồi mở `/admin` → bị chặn ngay. | `refactor(ch5-be): use lazy model loader, lifespan preload, and threadpool inference` | `feat(ch5-fe): replace localStorage auth with Firebase RBAC, AdminRoute, and Firestore rules` |
| **Tuần 6**<br>Ch.6: AI Coding | Benchmark hiệu năng AI thực tế, nối `confidence` Sandbox & đồng bộ Eco-points | 1. Viết `backend/scripts/benchmark_inference.py` chạy đo thực tế `weights/best.pt` (mean/P50/P95 ms) và thử đối chiếu `best.onnx`, ghi kết quả vào `docs/chapter-06/BENCHMARK_RESULTS.md`.<br>2. Chuẩn hóa `logging` chuẩn Python thay cho `print()` trong `backend/main.py` & `ai_service.py`. | 1. Sửa `frontend/src/api/wasteAPI.js`: hỗ trợ truyền `confidence` vào `predictWasteImage(file, confidence)` và nối với thanh trượt `ModelSandbox.jsx` (hiển thị độ trễ thật thay vì `42ms` cứng).<br>2. Đồng bộ **Eco-points** thống nhất qua Firestore (dùng `ecoRank.js`) cho `Scan.jsx`, `Quiz.jsx`, `ReportModal.jsx`, `Statistics.jsx`, `Profile.jsx`. | **A:** `backend/scripts/benchmark_inference.py`, `backend/main.py`, `backend/services/ai_service.py`<br>**B:** `frontend/src/api/wasteAPI.js`, `components/ModelSandbox.jsx`, `pages/Scan.jsx`, `Quiz.jsx`, `Statistics.jsx`, `Profile.jsx`, `components/ReportModal.jsx` | Member B truyền `?confidence=...` vào endpoint của Member A; cả 2 chạy E2E luồng Scan → Quiz → Feedback → Statistics. | Có số liệu benchmark đo thật trên máy; làm Quiz xong điểm trên `Statistics.jsx` & `Profile.jsx` tăng đúng; Sandbox lọc ngưỡng thật. | Chạy `python backend/scripts/benchmark_inference.py`; làm Quiz +50 pts → mở `/statistics` kiểm tra khớp; kiểm tra Network tab Sandbox gửi `?confidence=0.9`. | `feat(ch6-be): add real YOLOv8 benchmark script and structured Python logging` | `fix(ch6-fe): unify Eco-points Firestore sync and connect ModelSandbox confidence API` |
| **Tuần 7**<br>Ch.7: Refactoring & Code Review | Xóa dead code/hardcoded secrets Backend & tách 3 God Components Frontend | 1. Xóa dead code & lộ key: xóa `backend/helper.py`, `backend/firebase_config.py`, `api/history.py`, `api/auth.py`, `services/history_service.py`, `models/waste.py`, và 3 hàm thừa trong `image_service.py`.<br>2. Sửa `backend/train/data.yaml` dùng đường dẫn tương đối; dọn `requirements.txt`; chạy `ruff check backend/` đạt 0 lỗi. | 1. Tách 3 God Components thành module ≤500 dòng:<br>  - `AdminDashboard.jsx` → `components/admin/*` (xóa các số `mAP50` giả hardcode).<br>  - `Profile.jsx` → `components/profile/*`.<br>  - `EcoMap.jsx` → `constants/stationsData.js` + `components/ecomap/*`.<br>2. Xóa `AdminFeedback.jsx` và file rác thư mục gốc (`package.json`, `package-lock.json`, `packages.txt`). | **A:** `backend/` (dọn dead code, `image_service.py`, `train/data.yaml`, `requirements.txt`)<br>**B:** `frontend/src/pages/AdminDashboard.jsx`, `Profile.jsx`, `EcoMap.jsx`, `components/admin/*`, `components/profile/*`, `components/ecomap/*`, `constants/stationsData.js`, rác root | 2 nhánh refactor độc lập hoàn toàn; sau khi xong, A review PR Frontend của B và B review PR Backend của A. | Không còn file component >500 dòng; không còn dead code Streamlit hay API key cứng; `npm run build` và `uvicorn` chạy sạch 0 lỗi. | Đo LOC trước–sau bằng PowerShell; chạy `ruff check backend/`; chạy `npm run build` và test đủ 12 trang. | `refactor(ch7-be): remove legacy dead code, hardcoded Firebase key, and fix data.yaml` | `refactor(ch7-fe): split AdminDashboard, Profile, and EcoMap god components` |
| **Tuần 8**<br>Ch.8: Software Testing | Mở rộng `pytest` Backend, thêm `vitest` Frontend, đánh giá 30–50 ảnh thật & Mobile E2E | 1. Tạo `backend/requirements-dev.txt` (`pytest`, `pytest-cov`, `httpx`).<br>2. Nâng cấp `backend/tests/test_api.py` & `test_settings.py`, thêm `test_ai_service.py`, `test_image_service.py`, `test_predict_api.py` (≥18 tests: 22 lớp + `UNKNOWN`, HTTP 200/400/413/422, mock + real `best.pt`).<br>3. Đánh giá thực nghiệm trên 30–50 ảnh rác thật cho `TEST_REPORT.md`. | 1. Cài `vitest`, `@testing-library/react`, `jsdom` vào `frontend/package.json`.<br>2. Viết ≥14 unit/component tests tại `frontend/src/__tests__/` (`ecoRank`, `wasteCatalog`, `Guide`, `ResultCard`, `UploadCard`, `EcoMap`).<br>3. Chạy System/E2E & Mobile Responsive Testing, ghi lỗi vào `BUG_REPORT.md`. | **A:** `backend/tests/*`, `backend/requirements-dev.txt`, `docs/chapter-08/TEST_REPORT.md`<br>**B:** `frontend/src/__tests__/*`, `frontend/package.json`, `frontend/vite.config.js`, `docs/chapter-08/TEST_CASES.md`, `BUG_REPORT.md` | Cả hai phối hợp chạy E2E (Frontend + Backend + Firebase) và sửa toàn bộ Critical/High bug phát hiện được. | `pytest -v` pass 100% (≥18 tests); `npm test` pass 100% (≥14 tests); có báo cáo ảnh thật & tương thích di động thật. | Chạy `pytest -v --cov=backend` tại `backend/`; chạy `npm test` tại `frontend/`; kiểm tra 0 bug Critical/High còn mở. | `test(ch8-be): expand pytest unit/integration suites and real-image evaluation` | `test(ch8-fe): add vitest unit/component tests and E2E mobile bug report` |
| **Tuần 9**<br>Ch.9: AI Technical Docs & Release | Vá bug tồn đọng, xác minh Clean Install, cập nhật `README.md` trung thực & Release | 1. Vá bug Backend tồn đọng từ `BUG_REPORT.md` (nếu có).<br>2. Chạy Clean Install Test trên `venv` mới theo đúng tài liệu.<br>3. Hoàn thiện `INSTALLATION_AND_OPERATIONS_GUIDE.md`, `HANDOVER_GUIDE.md` và phần Backend trong `TECHNICAL_REPORT.md`. | 1. Vá bug UI/UX tồn đọng từ `BUG_REPORT.md` (nếu có), kiểm tra `npm run build`.<br>2. Cập nhật `README.md` gốc theo số liệu đo thật từ Tuần 6 & Tuần 8.<br>3. Hoàn thiện `USER_GUIDE.md` (ảnh chụp thật) và phần Frontend trong `TECHNICAL_REPORT.md`. | **A:** `docs/chapter-09/INSTALLATION_AND_OPERATIONS_GUIDE.md`, `HANDOVER_GUIDE.md`, `TECHNICAL_REPORT.md`<br>**B:** `README.md`, `docs/chapter-09/USER_GUIDE.md`, `docs/chapter-09/TECHNICAL_REPORT.md` | Member B lấy số liệu benchmark & test thật từ Member A cập nhật vào `README.md`; cả hai review Release PR `develop` → `main`. | Cài sạch chạy được 100%; `README.md` trung thực 100%; merge Release PR vào `main` và gắn tag `v2.0.0`. | Chạy `pytest`, `npm test`, `npm run build`, diễn tập Demo 5–7 phút và chạy `git shortlog -sn develop`. | `docs(ch9-be): finalize install/handover guides and verify clean backend install` | `docs(ch9-fe): update README with verified metrics and finalize user/technical docs` |

---

## 4. HƯỚNG DẪN LÀM VIỆC GIT TRÊN HAI MÁY TÍNH (POWERSHELL)

> **Lưu ý với các nhánh đã có sẵn trên GitHub:** Repo hiện đã có `origin/main` (`1cf72c6`), `origin/quyen` (`70d2098`), `origin/huong` (`e98d720`). Để tránh xung đột với các nhánh cũ và thể hiện mạch lạc 9 tuần phát triển mới, nhóm tạo nhánh tích hợp chung **`develop`** từ `origin/main` (`1cf72c6`), sau đó mỗi tuần tạo nhánh con theo mẫu `quyen/week-XX-...` và `huong/week-XX-...`.

### 4.1. Thiết lập ban đầu (Chạy 1 lần ở Tuần 1)

#### Máy Member A (`quyen` – `tuquyen1512nguyen`)
```powershell
git clone https://github.com/tuquyen1512nguyen/AI_Ecosort.git
cd AI_Ecosort

# Cấu hình danh tính Git (bắt buộc để commit hiện đúng tên Member A thay vì 'myapp')
git config user.name "tuquyen1512nguyen"
git config user.email "<email-github-cua-quyen>"

# Tạo nhánh tích hợp chung develop từ origin/main mới nhất (1cf72c6)
git checkout main
git pull origin main
git checkout -b develop
git push -u origin develop

# Tạo nhánh làm việc Tuần 1
git checkout -b quyen/week-01-env-health
```

#### Máy Member B (`huong` – `huongdthwvai81@gmail.com`)
```powershell
git clone https://github.com/tuquyen1512nguyen/AI_Ecosort.git
cd AI_Ecosort

# Cấu hình danh tính Git (bắt buộc để commit hiện đúng tên Member B)
git config user.name "huong"
git config user.email "huongdthwvai81@gmail.com"

# Kéo nhánh develop từ GitHub và tạo nhánh làm việc Tuần 1
git fetch origin
git checkout -b develop origin/develop
git checkout -b huong/week-01-fix-ecomap-env
```

### 4.2. Quy trình làm việc hàng tuần (Tuần 1 → Tuần 9)
```powershell
# 1. Đầu tuần: đồng bộ develop mới nhất và tạo nhánh tuần
git checkout develop
git pull origin develop
git checkout -b quyen/week-03-ram-decode-limit   # hoặc huong/week-03-real-samples

# 2. Sau khi code & chạy test pass: kiểm tra và commit
git status
git add <danh-sach-file-thuc-te>
git commit -m "fix(ch3-be): switch to in-memory image decoding, fix disk leak, and enforce 10MB limit"
git push -u origin quyen/week-03-ram-decode-limit

# 3. Mở Pull Request trên GitHub (base: develop) -> gán thành viên kia Review -> Approve -> Merge
```

### 4.3. Thống kê đóng góp thật cuối Tuần 9 (cho CLO4)
```powershell
git shortlog -sn --no-merges 1cf72c6..develop
git log --graph --oneline --decorate --date=short --pretty=format:"%h %ad | %an | %s" 1cf72c6..develop
```
> Lệnh `1cf72c6..develop` giúp giảng viên thấy rõ **100% các commit mới trong giai đoạn 9 tuần** tách biệt hoàn toàn với lịch sử cũ (`myapp`) trước ngày 17/11/2026!
