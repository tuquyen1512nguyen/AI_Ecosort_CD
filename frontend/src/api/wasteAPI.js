/**
 * EcoSort AI - Frontend API Service
 * Handles communication with the FastAPI backend for waste prediction and health diagnostics.
 */

const API_URL =
  (typeof import.meta !== "undefined" && import.meta.env?.VITE_API_URL) ||
  "http://127.0.0.1:8000/api";

export const MAX_IMAGE_SIZE_BYTES = 10 * 1024 * 1024; // 10MB

/**
 * Gửi file ảnh lên Backend FastAPI để nhận diện và phân loại rác thải.
 *
 * @param {File|Blob} file - Đối tượng hình ảnh từ Input File hoặc Webcam Capture.
 * @param {number|null} confidence - Ngưỡng độ tin cậy tùy chọn (0.0 -> 1.0).
 */
export async function predictWasteImage(file, confidence = null) {
  if (!file) {
    throw new Error("Không có tệp hình ảnh nào được chọn.");
  }

  if (file.size && file.size > MAX_IMAGE_SIZE_BYTES) {
    throw new Error("Kích thước ảnh vượt quá giới hạn tối đa 10MB.");
  }

  const formData = new FormData();
  formData.append("file", file);

  const query =
    typeof confidence === "number" && confidence >= 0 && confidence <= 1
      ? `?confidence=${encodeURIComponent(confidence)}`
      : "";

  const response = await fetch(`${API_URL}/predict${query}`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    const errorText = await response.text().catch(() => "");
    throw new Error(
      errorText || `Không thể nhận diện ảnh (Mã lỗi HTTP ${response.status})`
    );
  }

  return await response.json();
}

/**
 * Kiểm tra trạng thái hoạt động của máy chủ Backend API.
 * @returns {Promise<boolean>}
 */
export async function checkApiHealth() {
  try {
    const response = await fetch(`${API_URL}/health`, { method: "GET" });
    return response.ok;
  } catch {
    return false;
  }
}

export const checkServerHealth = checkApiHealth;

/**
 * Lấy thông tin chẩn đoán chi tiết từ GET /api/health.
 */
export async function getApiHealthDetails() {
  try {
    const response = await fetch(`${API_URL}/health`, { method: "GET" });
    if (!response.ok) return { status: "offline" };
    return await response.json();
  } catch {
    return { status: "offline" };
  }
}
