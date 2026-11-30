# THƯ VIỆN PROMPT CHUẨN – DỰ ÁN ECOSORT AI (CHƯƠNG 2)

Bộ prompt chuẩn hóa theo kỹ thuật **Role + Context Injection + Constraints + Structured Output**, sử dụng xuyên suốt Tuần 2 đến Tuần 9.

---

## 1. Prompt Phân tích Yêu cầu & Gap Analysis (Requirement)
```text
Vai trò: Senior Business Analyst.
Ngữ cảnh: Đính kèm document/3.2_Tai_Lieu_Yeu_Cau_San_Pham_PRD.md và danh sách routes trong frontend/src/App.jsx.
Nhiệm vụ: Đối chiếu FR-1..FR-7 với các trang thực tế (bao gồm EcoMap, Quiz, Profile, AdminDashboard).
Đầu ra: Bảng Markdown [Tính năng | Có trong code? | Có trong PRD? | Đề xuất FR mới | 2 Gherkin AC (Happy + Edge)].
Ràng buộc: Không bịa đặt số liệu khảo sát hoặc hiệu năng không có trong file đính kèm.
```

## 2. Prompt Đánh giá Thiết kế UI/UX (Design Review)
```text
Vai trò: Principal UI/UX Designer.
Ngữ cảnh: Ảnh chụp màn hình thật trang /scan, /map, /admin ở kích thước Desktop (1440px) và Mobile (390px).
Nhiệm vụ: Chấm điểm theo 10 nguyên lý Nielsen và tương phản màu WCAG AA.
Đầu ra: Bảng [Màn hình | Vấn đề | Nguyên lý vi phạm | Mức độ | Đề xuất cải thiện giữ nguyên Dark Glassmorphism].
```

## 3. Prompt Hỗ trợ Coding & Debugging Backend (Coding / Debug)
```text
Vai trò: Senior Python FastAPI & CV Engineer.
Ngữ cảnh: Đính kèm backend/api/predict.py và backend/services/ai_service.py.
Nhiệm vụ: Chuyển xử lý ảnh sang giải mã trong RAM (loại bỏ disk leak uploads/), thêm giới hạn 10MB (HTTP 413), chạy YOLO trong run_in_threadpool và đo inference_time_ms bằng time.perf_counter().
Ràng buộc: Giữ nguyên tương thích với backend/tests/test_api.py và test_settings.py.
```

## 4. Prompt Thiết kế Bảo mật Firestore Rules (Architecture / Security)
```text
Vai trò: Firebase Security Architect.
Ngữ cảnh: 3 collections Firestore (users, history, misclassifications) của EcoSort AI.
Nhiệm vụ: Viết firestore.rules đảm bảo user chỉ đọc/ghi history của chính mình, có thể tạo misclassifications, và KHÔNG ĐƯỢC tự sửa trường role trong users/{uid} lên admin.
```

## 5. Prompt Refactoring God Component (Refactoring / Code Review)
```text
Vai trò: Principal React Engineer.
Ngữ cảnh: Cấu trúc state và tabs của frontend/src/pages/AdminDashboard.jsx (3.472 dòng).
Nhiệm vụ: Đề xuất kế hoạch tách thành các component độc lập <=500 dòng, dùng chung wasteCatalog.js, xóa các số mAP50 hardcode giả.
```

## 6. Prompt Sinh Test Tự Động & Biên (Testing)
```text
Vai trò: QA Automation Engineer.
Ngữ cảnh: Đính kèm backend/api/predict.py và frontend/src/utils/ecoRank.js.
Nhiệm vụ: Sinh unit/integration test bằng pytest (BE) và vitest (FE) theo kỹ thuật phân hoạch tương đương và giá trị biên (file rỗng, SVG giả .jpg, >10MB, confidence = 0/1/1.5, điểm âm/0/50/150/350).
```

## 7. Prompt Biên tập Tài liệu Kỹ thuật Trung thực (Documentation)
```text
Vai trò: Technical Writer.
Ngữ cảnh: Đính kèm docs/chapter-06/BENCHMARK_RESULTS.md và docs/chapter-08/TEST_REPORT.md.
Nhiệm vụ: Cập nhật README.md và User Guide.
Ràng buộc TUYỆT ĐỐI: Chỉ sử dụng số liệu có mặt trong 2 file đính kèm; mọi thông số không có bằng chứng phải xóa hoặc ghi chú "chưa đo đạc".
```
