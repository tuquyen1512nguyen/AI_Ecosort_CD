# QUY TRÌNH LÀM VIỆC VỚI GENERATIVE AI (AI WORKFLOW) – CHƯƠNG 2

```mermaid
flowchart LR
    A["1. Chuẩn bị Context\n(Đọc file thật trên origin/main)"] --> B["2. Chọn & Tinh chỉnh Prompt\n(Từ PROMPT_LIBRARY.md)"]
    B --> C["3. Nhận đề xuất từ AI\n(Code / UML / Test / Docs)"]
    C --> D["4. Kiểm chứng Thực nghiệm\n(Chạy server, build, test, rà bảo mật)"]
    D -->|"Phát hiện lỗi / Hallucination"| E["5a. Thành viên tự sửa\n& ghi log lỗi vào evidence/"]
    E --> D
    D -->|"Đạt 7/7 tiêu chí Checklist"| F["5b. Mở PR Review chéo\n& Merge vào develop"]
```

## Nguyên tắc bắt buộc cho Member A (`quyen`) và Member B (`huong`)
1. Không bao giờ gửi thông tin nhạy cảm (API key thật, mật khẩu GitHub, `.env`) vào prompt.
2. Luôn đính kèm đúng file nguồn thực tế thay vì để AI đoán tên biến/endpoint.
3. Mọi kết quả AI phải chạy qua kiểm chứng thực tế trước khi commit và lưu bằng chứng 8 mục tại `evidence/week-XX/`.
