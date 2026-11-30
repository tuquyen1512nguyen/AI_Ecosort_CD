# HƯỚNG DẪN CÀI ĐẶT, VẬN HÀNH & BÀN GIAO – CHƯƠNG 9

- **Phụ trách:** Member A (`quyen` – Backend/DevOps) & Member B (`huong` – Frontend/Firebase).

## 1. Yêu cầu hệ thống
- Python 3.10+ (đã kiểm chứng trên Python `3.10.11`, PyTorch `2.12.0+cpu`, Ultralytics `8.4.51`).
- Node.js 18+ & npm 9+.

## 2. Cài đặt & Chạy Backend (FastAPI + YOLOv8)
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
# Kiểm tra môi trường & trọng số best.pt
python ..\scripts\verify_env.py
# Khởi chạy API server
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health Diagnostics: `http://127.0.0.1:8000/api/health`

## 3. Cài đặt & Chạy Frontend (React 18 + Vite)
```powershell
cd frontend
npm install
Copy-Item .env.example .env.local
# Điền cấu hình Firebase project thật vào frontend/.env.local
npm run dev
```
- Web App: `http://localhost:5173`

## 4. Triển khai Bảo mật Firebase
- Deploy `firestore.rules` và `firestore.indexes.json` lên Firebase Console (Firestore Rules & Indexes) để kích hoạt bảo vệ chống leo thang `role` và chỉ mục lịch sử `(userId, createdAt desc)`.

## 5. Chạy Kiểm thử Tự động & Benchmark Thực tế
```powershell
# Backend: 22 unit & integration tests
python -m unittest discover -s backend/tests -v

# Backend: Benchmark suy luận thực tế trên máy chủ
python backend/scripts/benchmark_inference.py

# Frontend: 8 unit tests (wasteCatalog & ecoRank)
cd frontend
npm test
```
