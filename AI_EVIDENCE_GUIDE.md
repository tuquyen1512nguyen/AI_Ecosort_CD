# HƯỚNG DẪN LƯU TRỮ VÀ TRÌNH BÀY MINH CHỨNG SỬ DỤNG AI (AI EVIDENCE GUIDE)

> Tài liệu này hướng dẫn **Member A** và **Member B** cách ghi nhận, tổ chức, kiểm chứng và trình bày minh chứng ứng dụng Generative AI trong suốt 9 tuần triển khai dự án **EcoSort AI**, nhằm đáp ứng trực tiếp tiêu chí **CLO2 (30%)** và **CLO3 (35%)** của rubric môn học.

---

## 1. NGUYÊN TẮC CỐT LÕI (BẮT BUỘC TUÂN THỦ)

1. **Trung thực tuyệt đối:**
   - **KHÔNG** tạo ảnh chụp màn hình giả, không tạo đoạn hội thoại AI giả, không chỉnh sửa ngày giờ.
   - **KHÔNG** ghi nhận kết quả kiểm thử hoặc benchmark chưa từng chạy thực tế.
2. **AI là trợ lý, con người chịu trách nhiệm cuối cùng (Human-in-the-Loop):**
   - Minh chứng đạt điểm cao (mức A) **không phải** là việc AI sinh ra đoạn code dài hay văn bản hay, mà là **bằng chứng thành viên đã kiểm tra, phát hiện lỗi/hallucination của AI và tự tay chỉnh sửa trước khi tích hợp**.
3. **Gắn chặt với sản phẩm thực tế:**
   - Mọi minh chứng phải liên kết ngược lại được với **Task ID** (trong `TASK_TRACKER.md`), **File code/tài liệu thực tế** và **Commit Hash** tương ứng.

---

## 2. CẤU TRÚC THƯ MỤC LƯU MINH CHỨNG

Tạo thư mục `evidence/` tại thư mục gốc repository và tổ chức theo đúng 9 tuần:

```text
evidence/
├── README.md                  # Bảng tổng hợp chỉ mục minh chứng toàn dự án (cập nhật ở Tuần 9)
├── week-01/                   # Chương 1: AI Fundamentals & Baseline Audit
│   ├── 01_ai_sdlc_analysis.md
│   └── screenshots/           # Ảnh chụp terminal chạy thử baseline thật (nếu có)
├── week-02/                   # Chương 2: Prompt Engineering (so sánh v1 -> v2 -> v3)
│   ├── 01_be_debug_prompt_iteration.md
│   ├── 02_fe_refactor_prompt_iteration.md
│   └── ...
├── week-03/                   # Chương 3: Requirement Analysis & Product
│   ├── 01_prd_gap_analysis.md
│   └── 02_gherkin_ac_verification.md
├── week-04/                   # Chương 4: Product Design & AI Design Review
│   ├── 01_ai_design_review_scan_admin.md
│   └── screenshots/           # Ảnh chụp UI hiện tại (Desktop & Mobile)
├── week-05/                   # Chương 5: Software Design, UML & Firestore Rules
│   ├── 01_uml_generation_verification.md
│   └── 02_firestore_rules_security_audit.md
├── week-06/                   # Chương 6: AI Coding, Debugging & Real Benchmark
│   ├── 01_fix_svg_sample_bug.md
│   ├── 02_fix_backend_threadpool_limit.md
│   ├── 03_fix_ecopoints_sync.md
│   ├── 04_admin_rbac_guard.md
│   └── benchmark_terminal_output.txt
├── week-07/                   # Chương 7: Refactoring & AI Code Review
│   ├── 01_refactor_admin_god_component.md
│   ├── 02_backend_deadcode_cleanup.md
│   ├── 03_ai_code_review_cross_check.md
│   └── lint_before_after.txt
├── week-08/                   # Chương 8: AI in Software Testing
│   ├── 01_pytest_generation_and_fixes.md
│   ├── 02_vitest_generation_and_fixes.md
│   ├── 03_real_image_eval_log.md
│   └── test_run_output.txt
└── week-09/                   # Chương 9: AI Technical Documentation & Final Review
    ├── 01_readme_fact_check.md
    └── 02_clean_install_verification.md
```

---

## 3. MẪU BIỂU CHUẨN CHO MỖI TỆP MINH CHỨNG (8 MỤC BẮT BUỘC)

Mỗi tệp `.md` trong `evidence/week-XX/` phải sao chép và điền đầy đủ **8 mục** dưới đây:

```markdown
# MINH CHỨNG AI – [MÃ MINH CHỨNG, VD: EV-W6-01]

- **Tuần / Chương:** Tuần X – Chương X
- **Task ID:** Wx-Txx (khớp `TASK_TRACKER.md`)
- **Người thực hiện:** Member A / Member B
- **Người review chéo:** Member B / Member A
- **Công cụ AI sử dụng:** [Tên công cụ & model, VD: Gemini / ChatGPT / Claude / GitHub Copilot]
- **Ngày thực hiện:** YYYY-MM-DD (chỉ điền ngày thực tế khi làm)

---

## 1. Vấn đề ban đầu
> Mô tả cụ thể lỗi, yêu cầu hoặc bài toán thực tế gặp phải trong EcoSort AI (kèm tên file, dòng code hoặc màn hình liên quan).

## 2. Prompt đã sử dụng
> Dán nguyên văn prompt (ghi rõ phiên bản v1 / v2 / v3 nếu có lặp lại để cải thiện).
```text
[Nội dung prompt nguyên văn]
```

## 3. Kết quả AI đề xuất
> Tóm tắt chính xác hoặc trích đoạn phản hồi gốc của AI (có thể đính kèm ảnh chụp thật trong thư mục `screenshots/`).

## 4. Đánh giá của thành viên
> Nhận xét khách quan: phần nào AI làm đúng, phần nào giúp tiết kiệm thời gian, phần nào chưa phù hợp với kiến trúc EcoSort AI.

## 5. Lỗi hoặc thiếu sót phát hiện trong kết quả AI
> **Mục quan trọng nhất cho CLO3.** Liệt kê cụ thể:
> - Hallucination (nhắc hàm/thư viện/collection không tồn tại, bịa số liệu)?
> - Lỗi bảo mật (mở quyền admin, không kiểm tra kích thước file)?
> - Lỗi logic hoặc làm hỏng tính năng cũ?
> - Thiếu edge case?

## 6. Cách chỉnh sửa của thành viên
> Mô tả rõ thành viên đã sửa đổi gì so với đề xuất ban đầu của AI (kèm đoạn diff hoặc tóm tắt thay đổi).

## 7. Kết quả sau khi kiểm chứng
> Bằng chứng chạy thật sau khi tích hợp: lệnh đã chạy (`pytest`, `vitest`, `npm run build`, `curl`, kiểm tra UI) và kết quả đạt được.

## 8. File code hoặc tài liệu liên quan
- File đã tạo/chỉnh sửa: `đường/dẫn/tới/file`
- Commit / Pull Request: `[Link PR hoặc Commit Hash sau khi commit]`
```

---

## 4. HƯỚNG DẪN ĐẶC THÙ THEO TỪNG TUẦN (GỢI Ý CÁC CA MINH CHỨNG GIÁ TRỊ CAO)

| Tuần | Minh chứng trọng tâm cần có | Điểm cộng lớn cho CLO2 & CLO3 |
| :---: | :--- | :--- |
| **Tuần 1** | Phân tích rủi ro Hallucination trên các con số trong `README.md` (`89.4%`, `< 50ms`) + log vá crash `import EcoMap` & chạy `scripts/verify_env.py` | Chứng minh nhóm kiểm chứng baseline thật thay vì tin tài liệu cũ |
| **Tuần 2** | Chuỗi cải tiến prompt **v1 → v2 → v3** (v1 chung chung bị AI đoán mò; v3 có Context Engineering + Structured Output cho kết quả sát code `origin/main`) | Đạt trọn điểm Prompt Engineering (CLO2) |
| **Tuần 3** | AI phát hiện chênh lệch giữa `document/3.2` với `origin/main` (thiếu `EcoMap`, `Quiz`, `Profile`, `Admin`) + sửa lỗi disk leak `uploads/` & SVG sample bug | Kết nối phân tích yêu cầu & xử lý lỗi thật (CLO3) |
| **Tuần 4** | AI Design Review ảnh chụp `/scan`, `/map` & `/admin` (Desktop + Mobile); nhóm ghi rõ đề xuất nào của AI **chấp nhận** và đề xuất nào **từ chối** | Phản biện thiết kế thay vì làm theo AI máy móc (CLO3) |
| **Tuần 5** | AI sinh `firestore.rules` & `ProtectedRoute` thay thế `localStorage.currentUser` (dễ giả mạo quyền admin); thành viên phát hiện và vá lỗi leo thang `role` | Minh chứng kiểm chứng bảo mật cực kỳ thuyết phục (CLO3) |
| **Tuần 6** | AI Debugging đồng bộ Eco-points qua Firestore, nối `confidence` Sandbox & chạy `benchmark_inference.py` lấy số liệu ms thật | Giải quyết bug thật có kiểm chứng runtime (CLO2, CLO3, CLO4) |
| **Tuần 7** | AI hỗ trợ tách 3 God Components (`AdminDashboard`, `Profile`, `EcoMap`), xóa dead code (`helper.py`, `firebase_config.py`) + log AI Code Review lọc **false positives** | Đạt chuẩn Refactoring & Code Review có kiểm chứng (CLO3) |
| **Tuần 8** | Mở rộng `backend/tests/` sang `pytest` (≥18 tests) & viết mới `vitest` (≥14 tests); thành viên sửa các test case AI mock sai + chạy test 30–50 ảnh thật | Kiểm thử tự động thực chất (CLO3, CLO4) |
| **Tuần 9** | AI biên tập `README.md` & Technical Report; thành viên rà soát xóa mọi con số AI tự suy diễn không có trong `BENCHMARK_RESULTS.md` / `TEST_REPORT.md` | Trung thực kỹ thuật & bàn giao chuẩn (CLO4) |

---

## 5. CÁCH TRÌNH BÀY MINH CHỨNG KHI NỘP BÁO CÁO & BẢO VỆ

1. **Trong `docs/chapter-09/TECHNICAL_REPORT.md`:**
   - Dành riêng một mục **"Tổng hợp Minh chứng Ứng dụng & Kiểm chứng AI"** gồm bảng tóm tắt các mã minh chứng (`EV-W1-01` đến `EV-W9-02`), nêu rõ **số lượng lỗi AI đã phát hiện & khắc phục** theo từng chương.
2. **Trong Slide thuyết trình (2–3 slide dành riêng cho AI Process):**
   - Chọn **2–3 ví dụ tiêu biểu nhất** để trình bày trực quan theo cấu trúc 4 bước: *Prompt → Kết quả AI → Lỗi nhóm phát hiện → Bản sửa & Kết quả kiểm chứng*.
   - Gợi ý 3 ca ấn tượng nhất của EcoSort AI:
     1. Cải tiến Prompt v1 → v3 (Tuần 2).
     2. Sửa lỗi bảo mật `firestore.rules` / Admin RBAC hoặc sửa bug SVG sample (Tuần 5–6).
     3. Tách God Component `AdminDashboard.jsx` & loại bỏ false positive trong AI Code Review (Tuần 7).
3. **Phân vai trả lời câu hỏi phản biện:**
   - **Member A** trình bày và bảo vệ các minh chứng về Backend, YOLOv8 Benchmark, `pytest`, và Code Review Frontend.
   - **Member B** trình bày và bảo vệ các minh chứng về Requirement/PRD, AI Design Review, Refactoring Frontend, `vitest`, và Code Review Backend.
