# MINH CHỨNG AI – EV-W1-02

- **Tuần / Chương:** Tuần 1 – Chương 1 (AI Fundamentals)
- **Task ID:** W1-T02, W1-T03
- **Người thực hiện:** Member B (`huong` – `huongdthwvai81@gmail.com`)
- **Người review chéo:** Member A (`quyen` – `tuquyen1512nguyen`)
- **Công cụ AI sử dụng:** Antigravity (Gemini)
- **Ngày thực hiện:** 2026-11-30

---

## 1. Vấn đề ban đầu
- `frontend/src/App.jsx` dòng 42 dùng `<EcoMap user={user} />` nhưng không import `EcoMap`, gây crash runtime.
- `frontend/src/firebase.js` hardcode trực tiếp thông tin dự án Firebase thay vì đọc biến môi trường Vite.

## 2. Prompt đã sử dụng
```text
Kiểm tra frontend/src/App.jsx và frontend/src/firebase.js trên nhánh origin/main:
1. Vá lỗi thiếu import EcoMap trong App.jsx.
2. Tạo frontend/.env.example và refactor firebase.js đọc từ import.meta.env.VITE_FIREBASE_* kèm cờ isFirebaseConfigured để không crash ứng dụng khi thiếu .env.local.
```

## 3. Kết quả AI đề xuất
- Thêm `import EcoMap from "./pages/EcoMap";` vào `App.jsx`.
- Tạo `frontend/.env.example` và cập nhật `firebase.js` với fallback an toàn + cảnh báo `console.warn`.

## 4. Đánh giá của thành viên
Giải quyết triệt để lỗi crash khởi chạy và loại bỏ việc lưu khóa cấu hình cứng trong source code Frontend.

## 5. Lỗi hoặc thiếu sót phát hiện trong kết quả AI
- Nếu `initializeApp({})` nhận object rỗng hoàn toàn, Firebase SDK có thể ném lỗi ngay khi tải trang; đã kiểm chứng và truyền cấu hình fallback `demo-unconfigured` kèm cờ `isFirebaseConfigured = false` để UI vẫn mở được các trang công khai (`/`, `/guide`, `/map`).

## 6. Cách chỉnh sửa của thành viên
Bổ sung cấu hình fallback an toàn trong `firebase.js` và kiểm chứng bằng `npm run build`.

## 7. Kết quả sau khi kiểm chứng
- Chạy `npm run build` tại `frontend/` thành công không lỗi import/syntax.

## 8. File code hoặc tài liệu liên quan
- `frontend/src/App.jsx`
- `frontend/src/firebase.js`
- `frontend/.env.example`
- `docs/chapter-01/BASELINE_AUDIT_LOG.md`
