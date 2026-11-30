# KẾT QUẢ BENCHMARK SUY LUẬN THỰC TẾ – TUẦN 6 (CHƯƠNG 6)

- **Người thực hiện:** Member A (`quyen` – `tuquyen1512nguyen`)
- **Script chạy:** `python backend/scripts/benchmark_inference.py`
- **Ngày đo thực nghiệm:** 2026-11-30

## 1. Cấu hình phần cứng & môi trường đo
- **Hệ điều hành:** Windows 10 (AMD64)
- **Python:** 3.10.11 | **PyTorch:** `2.12.0+cpu` | **Ultralytics:** `8.4.51`
- **Mô hình:** `backend/weights/best.pt` (5.97 MB, 22 lớp nhận diện)
- **Quy trình đo:** 2 lần warm-up + 12 lần chạy suy luận tuần tự (`conf=0.5`) trên ảnh 640×640 tại `frontend/public/samples/*.jpg`.

## 2. Số liệu đo thực tế

| Chỉ số | Giá trị đo thực tế (CPU) | So sánh với tuyên bố cũ trong README (`< 50ms`) & PRD (`<= 80ms`) |
| :--- | :---: | :--- |
| **Min Latency** | **73.42 ms** | Cao hơn mức `< 50ms` trên CPU |
| **Median (P50)** | **75.90 ms** | Đạt mục tiêu PRD KR 1.2 (`<= 80ms`) |
| **Mean Latency** | **76.82 ms** | Đạt mục tiêu PRD KR 1.2 (`<= 80ms`) |
| **P95 Latency** | **84.29 ms** | Chấp nhận được cho CPU, cao hơn `< 50ms` |
| **Max Latency** | **84.29 ms** | Ổn định, không có spike bất thường |

## 3. Kết luận kiểm chứng (CLO3)
- Tuyên bố cũ `< 50ms` trong `README.md` **không đạt được trên CPU thông thường** (chỉ có thể đạt khi chạy GPU CUDA hoặc ONNX tối ưu).
- Nhóm cập nhật trung thực vào `README.md` ở Tuần 9: **~76.8 ms trung bình trên CPU (P50: 75.9 ms, P95: 84.3 ms)**.
