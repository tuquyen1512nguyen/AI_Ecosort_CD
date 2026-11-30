# PHÂN TÍCH VAI TRÒ & GIỚI HẠN CỦA GENERATIVE AI TRONG SDLC – ECOSORT AI (CHƯƠNG 1)

- **Dự án:** EcoSort AI (React 18 + Vite + FastAPI + YOLOv8 + Firebase Cloud)
- **Phiên bản tài liệu:** 1.0 (Tuần 1 – Baseline `origin/main` `1cf72c6`)
- **Nhóm thực hiện:** Member A (`quyen`) & Member B (`huong`)

---

## 1. Phân biệt AI-Assisted Development vs AI-Native Development trong EcoSort AI

- **AI trong sản phẩm (Product AI):** Mô hình Computer Vision **YOLOv8 Nano** (`backend/weights/best.pt`, 22 lớp rác) thực hiện bài toán phát hiện & phân loại vật thể.
- **AI trong quy trình phát triển phần mềm (Generative AI-Assisted SDLC):** Nhóm áp dụng mô hình **AI-Assisted Development** (con người làm chủ kiến trúc, thiết kế, kiểm chứng và quyết định tích hợp; LLM chỉ đóng vai trò trợ lý sinh bản nháp, phát hiện lỗi, gợi ý refactor và sinh test case), không dùng kiểu giao phó hoàn toàn không kiểm soát.

---

## 2. Bản đồ ứng dụng Generative AI theo 9 công đoạn SDLC

| Giai đoạn SDLC | Công cụ AI dự kiến | Đầu vào ngữ cảnh (Context) | Đầu ra hỗ trợ bởi AI | Rủi ro chính | Biện pháp kiểm chứng bắt buộc |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ch.1–2: Phân tích & Prompting** | Gemini / ChatGPT / Claude | Cấu trúc repo `origin/main`, `settings.py`, `App.jsx` | Khung phân tích rủi ro, thư viện Prompt v1→v3 | Suy diễn nhầm file/nhánh cũ | Đối chiếu trực tiếp từng file và kết quả chạy `verify_env.py` |
| **Ch.3: Requirement & PRD** | ChatGPT / Claude | `document/3.1`–`3.5`, danh sách trang thực tế | Bảng chênh lệch yêu cầu (Gap), User Stories Gherkin | Tự bịa số liệu khảo sát/mAP | Chỉ giữ số liệu có bằng chứng; gắn nhãn giả định rõ ràng |
| **Ch.4: Product Design** | Gemini Multimodal / Figma | Ảnh chụp UI Desktop & Mobile thật | AI Design Review theo 10 nguyên lý Nielsen | Đề xuất phá vỡ design system hiện có | Tự kiểm tra trên DevTools (390px) và lọc bỏ gợi ý không phù hợp |
| **Ch.5: Architecture & Security** | Claude / ChatGPT | `backend/`, `frontend/src/`, Firestore collections | Sơ đồ Mermaid UML, `firestore.rules`, OpenAPI Spec | Lỗ hổng phân quyền (leo thang `role: admin`) | Kiểm thử tay quy tắc bảo mật & đối chiếu 100% tên hàm/field |
| **Ch.6: AI Coding & Debugging** | Copilot / Cursor / Claude | File nguồn cụ thể (`ai_service.py`, `Scan.jsx`, `UploadCard.jsx`) | Vá disk leak, 10MB limit, threadpool, đồng bộ Eco-points | Sinh code dùng thư viện chưa cài hoặc phá test cũ | Chạy thật `uvicorn`, `npm run dev`, `unittest`/`pytest` |
| **Ch.7: Refactoring & Review** | Claude / Copilot + `ruff`/`eslint` | God Components (`AdminDashboard`, `Profile`, `EcoMap`) | Kế hoạch tách module, danh sách Code Smells | False positives khi review hoặc làm hỏng props/routing | `npm run build` 0 lỗi + test tay đủ 12 trang + PR cross-review |
| **Ch.8: Software Testing** | ChatGPT / Copilot | `api/predict.py`, `ecoRank.js`, `wasteCatalog.js` | Khung `pytest` & `vitest`, test cases giá trị biên | Test assertion yếu (`assert True`) hoặc mock sai thực tế | Chạy `pytest --cov`, `npm test` và đánh giá 30–50 ảnh thật |
| **Ch.9: Technical Docs** | Gemini / Claude | `BENCHMARK_RESULTS.md`, `TEST_REPORT.md` | Biên tập `README.md`, Install/User/Handover Guides | AI tự chèn số liệu cũ (`89.4%`, `< 50ms`) | Clean Install Test trên `venv` mới + kiểm tra toàn bộ link |

---

## 3. Phân tích giới hạn của LLM: Hallucination & Context Window

### 3.1. Rủi ro Hallucination thực tế ghi nhận trên EcoSort AI
1. **Ảo giác số liệu hiệu năng (`mAP@0.5 = 89.4%`, `< 50ms`):** Các con số này xuất hiện trong `README.md` và `Home.jsx` nhưng không có `results.csv` hay log benchmark chứng minh trong repo. Nếu yêu cầu AI viết báo cáo mà không ràng buộc, AI sẽ tiếp tục lặp lại chúng như sự thật.
2. **Ảo giác về nhánh & tính năng:** Repo có nhiều nhánh (`main`, `feature/admin-active-learning`, `feature/ai-model-yolov8` 10 lớp). Nếu không cung cấp đúng nhánh `origin/main` (`1cf72c6`), AI dễ nhầm giữa mô hình 10 lớp và 22 lớp, hoặc bỏ sót `EcoMap.jsx`.
3. **Ảo giác bảo mật:** AI có thể sinh rule Firestore cho phép user cập nhật toàn bộ document `users/{uid}` mà quên chặn trường `role`, dẫn tới lỗ hổng leo thang đặc quyền.

### 3.2. Chiến lược quản lý Context Window
- Các file God Component trong repo rất lớn (`AdminDashboard.jsx` 3.472 dòng ~144 KB, `Profile.jsx` 1.448 dòng ~60 KB, `EcoMap.jsx` 1.149 dòng). Đưa toàn bộ nhiều file lớn vào một prompt duy nhất dễ làm loãng ngữ cảnh và khiến AI quên chi tiết ở giữa file.
- **Giải pháp của nhóm:** Chỉ đính kèm đúng các file liên quan trực tiếp đến từng task, sử dụng cấu trúc Prompt chia nhỏ từng bước (Tuần 2), và ưu tiên tách God Components thành module ≤500 dòng (Tuần 7).

---

## 4. Quy trình kiểm chứng 5 bước (Human-in-the-Loop)
1. **Chuẩn bị Context sạch** (trích đúng đường dẫn & dòng code trên `origin/main`).
2. **Gọi AI với Prompt có ràng buộc đầu ra** (không suy diễn file ngoài ngữ cảnh).
3. **Tự kiểm tra & chạy thực nghiệm** (chạy code, chạy test, đo đạc thực tế).
4. **Chỉnh sửa & mở Pull Request** để thành viên còn lại review chéo.
5. **Lưu minh chứng đầy đủ 8 mục** vào `evidence/week-XX/` theo `AI_EVIDENCE_GUIDE.md`.
