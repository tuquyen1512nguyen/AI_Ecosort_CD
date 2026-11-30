# USER FLOWS, WIREFRAMES & AI DESIGN REVIEW – CHƯƠNG 4

- **Thực hiện:** Member B (`huong`) & Member A (`quyen`) review chéo.

## 1. User Flow 4 luồng chính (Bao gồm trạng thái lỗi & RBAC)

```mermaid
flowchart TD
    Start(["Người dùng mở EcoSort AI"]) --> Home["Trang Chủ /"]
    Home --> Scan["Quét Rác /scan"]
    Home --> Guide["Cẩm Nang /guide"]
    Home --> Map["EcoMap /map"]
    Home --> Login["Đăng Nhập /login"]

    Scan --> Choose{"Upload hay Webcam?"}
    Choose -->|"Upload"| Validate{"Đúng định dạng &\n<= 10MB?"}
    Validate -->|"Sai"| Err400["Cảnh báo đỏ:\nSai định dạng / >10MB (413)"]
    Validate -->|"Hợp lệ"| Predict["POST /api/predict"]
    Choose -->|"Webcam"| CamPerm{"Cấp quyền Camera?"}
    CamPerm -->|"Từ chối"| CamErr["Hiển thị hướng dẫn bật quyền\nhoặc chuyển sang Upload"]
    CamPerm -->|"Cho phép"| Predict

    Predict -->|"200 OK"| Result["ResultCard: Mã màu + ms thật +\nĐa vật thể + Hướng dẫn"]
    Predict -->|"Offline / 500"| NetErr["Thông báo Backend Offline"]
    Result -->|"Báo sai"| Report["ReportModal -> Firestore\nmisclassifications"]

    Login --> Auth{"Firebase Auth +\nFirestore role"}
    Auth -->|"role == user"| UserPages["/history, /statistics, /profile"]
    Auth -->|"role == admin"| AdminPages["/admin/* (Active Learning &\nModelSandbox)"]
    UserPages -.->|"Thử truy cập /admin"| Forbidden["403 – Không có quyền truy cập"]
```

## 2. Kết quả AI Design Review (Nielsen's 10 Heuristics) & So sánh Trước – Sau

| Hạng mục UI/UX | Trước cải thiện (As-Is `1cf72c6`) | Đề xuất từ AI Design Review | Quyết định của nhóm & Kết quả Sau cải thiện (To-Be) |
| :--- | :--- | :--- | :--- |
| **Truy cập EcoMap** | Crash `ReferenceError` khi mở ứng dụng; không có link trên Navbar | Vá import và đưa EcoMap lên thanh điều hướng chính | **Chấp nhận:** Đã vá `import EcoMap` trong `App.jsx` và thêm link `/map` trên `Navbar.jsx`. |
| **Visibility of System Status** | Không hiển thị thời gian suy luận thật; chỉ hiển thị 1 vật thể | Hiển thị `inference_time_ms` từ API và danh sách phụ khi `total_detected > 1` | **Chấp nhận:** API trả `inference_time_ms` thật + mảng `detections[]`. |
| **Error Prevention** | Không kiểm tra giới hạn 10MB trước khi gửi; 4 nút ảnh mẫu gửi SVG hỏng | Validate dung lượng ≤10MB ngay ở client & backend; dùng ảnh raster thật | **Chấp nhận:** Đã tạo 4 ảnh JPEG thật tại `public/samples/` và chặn >10MB ở cả FE & BE. |
| **Access Control UX** | Mở `/statistics` bằng `localStorage.currentUser`; mất trang `/admin` & `/profile` | Dùng `ProtectedRoute` hiển thị màn hình 403 rõ ràng khi user thường vào `/admin` | **Chấp nhận:** Đã tạo `ProtectedRoute.jsx` với màn hình 403 rõ ràng. |
| **Đề xuất AI bị nhóm TỪ CHỐI** | Dark Glassmorphism theme | AI gợi ý đổi toàn bộ sang Light Mode Material Design | **Từ chối:** Phá vỡ nhận diện thiết kế hiện có và gây tốn công viết lại toàn bộ `App.css` không cần thiết. |
