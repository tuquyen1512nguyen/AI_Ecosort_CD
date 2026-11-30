# KIẾN TRÚC PHẦN MỀM, UML, DATABASE SCHEMA & API SPECIFICATION – CHƯƠNG 5

- **Thực hiện:** Member A (`quyen` – Kiến trúc BE, ADR, OpenAPI) & Member B (`huong` – UML hành vi, Firestore Schema & Rules).

---

## 1. Kiến trúc 3 tầng & Component Diagram (Khớp source code sau cải tiến)

```mermaid
flowchart TB
    subgraph Client["Tầng Trình Diễn (React 18 + Vite)"]
        App["App.jsx (Firebase Auth Observer + ProtectedRoute)"]
        Scan["Scan.jsx + UploadCard + ResultCard"]
        Pages["Guide, EcoMap, Quiz, History, Statistics, Profile"]
        Admin["AdminDashboard + ModelSandbox (AdminRoute)"]
        API_Client["wasteAPI.js (MAX 10MB + ?confidence=)"]
        Shared["constants/wasteCatalog.js + utils/ecoRank.js"]
    end

    subgraph Backend["Tầng Suy Luận AI (FastAPI + Uvicorn)"]
        Main["main.py (Lifespan Preload + /api/health)"]
        Router["api/predict.py (Validate Format/10MB -> HTTP 400/413/422)"]
        AIService["services/ai_service.py (Lazy Singleton + run_in_threadpool + perf_counter)"]
        ImgService["services/image_service.py (decode_image_bytes RAM)"]
        Weights[("weights/best.pt (22 classes)")]
    end

    subgraph Firebase["Tầng Dữ Liệu Đám Mây (Firebase)"]
        Auth["Firebase Authentication"]
        FS[("Cloud Firestore\n- users\n- history\n- misclassifications\n(firestore.rules + indexes)")]
    end

    App --> Scan & Pages & Admin
    Scan --> API_Client
    Admin --> API_Client
    API_Client -->|"POST /api/predict"| Router
    Router --> AIService
    AIService --> ImgService
    AIService --> Weights
    App <--> Auth
    Pages <--> FS
    Admin <--> FS
```

## 2. Architecture Decision Records (ADR)
- **ADR-01 (In-memory Decoding + Threadpool):** Loại bỏ ghi đĩa `uploads/` (xóa disk leak) và bọc `model.predict()` trong `fastapi.concurrency.run_in_threadpool` để không nghẽn async event loop.
- **ADR-02 (Direct Firebase Client SDK + Strict Firestore Rules):** Dự án dùng Firebase Web SDK trực tiếp từ Frontend cho Auth/Firestore; do đó loại bỏ các stub giả `api/history.py` & `api/auth.py` ở Backend để giữ Backend tập trung vào AI Inference Service sạch, đồng thời bảo vệ dữ liệu bằng `firestore.rules` và `ProtectedRoute.jsx`.
- **ADR-03 (Single Source of Truth):** Gom 22 lớp rác vào `wasteCatalog.js` và công thức điểm vào `ecoRank.js`; đồng bộ Eco-points về Firestore.

## 3. Sequence Diagram: Quét ảnh AI & Ghi Lịch sử

```mermaid
sequenceDiagram
    actor User
    participant UI as Scan.jsx / wasteAPI.js
    participant API as FastAPI /api/predict
    participant AI as ai_service.py (Threadpool)
    participant FS as Cloud Firestore

    User->>UI: Chọn ảnh (<=10MB) & nhấn Phân loại
    UI->>API: POST /api/predict?confidence=0.5 (multipart/form-data)
    API->>API: Validate MIME/Extension & Size <= 10MB
    API->>AI: predict_waste_image(content, conf)
    AI->>AI: decode_image_bytes(RAM) -> run_in_threadpool(YOLO)
    AI-->>API: PredictionResponse (class, type, confidence, inference_time_ms, detections[])
    API-->>UI: HTTP 200 JSON
    UI->>User: Hiển thị ResultCard + độ trễ ms thật
    opt User đã đăng nhập Firebase
        UI->>FS: addDoc(history, {...})
    end
```

## 4. Firestore Database Schema & Bảo mật (`firestore.rules` + `firestore.indexes.json`)
- **`users/{uid}`:** `uid`, `email`, `displayName`, `role` (`"user" | "admin"`), `ecoPoints` (number), `createdAt`. *Rule:* User chỉ sửa profile của mình và **không được đổi trường `role`**.
- **`history/{docId}`:** `userId`, `userEmail`, `className`, `wasteType`, `confidence`, `guide`, `color`, `createdAt`. *Index:* `(userId ASC, createdAt DESC)`.
- **`misclassifications/{reportId}`:** `userId`, `originalPrediction`, `reason`, `suggestedClassId`, `status`, `serverTimestamp`. *Rule:* User đăng nhập được `create`, chỉ `admin` được `read/update/delete`.

## 5. OpenAPI Specification (FastAPI)
- `GET /api/health` → `200 OK`: `{ status, service, version, model_file, model_exists, confidence_threshold, classes_count, device }`.
- `POST /api/predict?confidence={0.0..1.0}` (`multipart/form-data`, field `file`):
  - `200 OK`: `PredictionResponse` (`class`, `vietnamese_name`, `type`, `confidence`, `color`, `guide`, `total_detected`, `inference_time_ms`, `detections[]`).
  - `400 Bad Request`: Thiếu file, file SVG/text giả `.jpg`, file rỗng hoặc ảnh hỏng.
  - `413 Payload Too Large`: Kích thước file > 10MB.
  - `422 Unprocessable Entity`: `confidence` ngoài `[0.0, 1.0]`.
