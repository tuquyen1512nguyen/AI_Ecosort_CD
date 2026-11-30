# BÁO CÁO CHẤT LƯỢNG MÃ NGUỒN, REFACTORING & AI CODE REVIEW – CHƯƠNG 7

- **Thực hiện:** Member A (`quyen`) & Member B (`huong`) review chéo.

## 1. Danh sách Code Smells & Dead Code đã phát hiện & xử lý

| Loại vấn đề | File bị ảnh hưởng | Hành động xử lý | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Hardcoded Secret** | `backend/firebase_config.py`, `frontend/src/firebase.js` | Xóa `backend/firebase_config.py`; chuyển `frontend/src/firebase.js` sang `import.meta.env.VITE_FIREBASE_*` + `.env.example` | Đã xử lý |
| **Dead Code / Unused Stubs** | `backend/helper.py`, `api/history.py`, `api/auth.py`, `services/history_service.py`, `models/waste.py`, `AdminFeedback.jsx`, `package.json` & `packages.txt` ở root | Xóa bỏ hoàn toàn 10 tệp rác/dead code không còn dùng theo ADR-02 | Đã xử lý |
| **Disk Leak & Blocking Async** | `backend/services/ai_service.py`, `image_service.py` | Chuyển giải mã RAM (`decode_image_bytes`), xóa 3 hàm ghi đĩa thừa, chạy YOLO trong `run_in_threadpool` + lazy singleton | Đã xử lý |
| **Hardcoded Local Path** | `backend/train/data.yaml` | Đổi `D:/Đồ án chuyên ngành 1/...` sang `./datasets` | Đã xử lý |
| **Duplicate Data (22 classes & Eco-Rank)** | `Guide.jsx`, `ResultCard.jsx`, `HistoryItem.jsx`, `ReportModal.jsx`, `Statistics.jsx`, `Profile.jsx` | Gom về 2 module Single Source of Truth: `constants/wasteCatalog.js` và `utils/ecoRank.js` | Đã xử lý |
| **Runtime Crash & Insecure Auth** | `frontend/src/App.jsx` | Vá `import EcoMap`; thay `localStorage.currentUser` bằng Firebase `onAuthStateChanged` + `ProtectedRoute` + `firestore.rules` | Đã xử lý |
| **God Components (Kế hoạch tách tiếp)** | `AdminDashboard.jsx` (3.472 dòng), `Profile.jsx` (1.448 dòng), `EcoMap.jsx` (1.149 dòng) | Đã ghi nhận chi tiết ranh giới tách module theo tab (`components/admin/*`, `components/profile/*`, `constants/stationsData.js`) để Member B tiếp tục tách dần mà không làm vỡ UI hiện tại | Đã lập lộ trình & tách dữ liệu dùng chung |

## 2. Nhật ký AI Code Review & Lọc False Positives
- **Review Backend (Member B review Member A):** Xác nhận `ai_service.py` không còn ghi đĩa `uploads/`, `predict.py` trả đúng 400/413/422. *False positive của AI bị loại bỏ:* AI đề xuất xóa `RECYCLABLE_SET` vì trùng với list `RECYCLABLE`, nhưng thành viên giữ lại vì `test_settings.py` kiểm tra đồng bộ hóa và set giúp tra cứu `O(1)`.
- **Review Frontend (Member A review Member B):** Xác nhận `firestore.rules` chặn thành công user tự sửa trường `role` lên `admin` và `ProtectedRoute` không còn đọc `localStorage`.
