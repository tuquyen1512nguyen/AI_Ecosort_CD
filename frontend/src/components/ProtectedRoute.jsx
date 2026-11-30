import { Navigate } from "react-router-dom";

/**
 * Route Guard bảo vệ trang yêu cầu đăng nhập hoặc quyền quản trị viên (RBAC).
 * Không đọc role từ localStorage mà nhận user đã xác thực qua Firebase Auth + Firestore.
 */
export default function ProtectedRoute({
  user,
  authChecking = false,
  requireAdmin = false,
  children,
}) {
  if (authChecking) {
    return (
      <div style={{ textAlign: "center", padding: "4rem 1rem", color: "#94a3b8" }}>
        Đang xác thực phiên đăng nhập...
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  if (requireAdmin && user.role !== "admin") {
    return (
      <div
        className="container"
        style={{
          maxWidth: "560px",
          margin: "4rem auto",
          padding: "2rem",
          textAlign: "center",
          borderRadius: "16px",
          background: "rgba(239, 68, 68, 0.08)",
          border: "1px solid rgba(239, 68, 68, 0.35)",
          color: "#fca5a5",
        }}
      >
        <h2 style={{ marginBottom: "0.75rem", color: "#f87171" }}>
          403 – Không có quyền truy cập
        </h2>
        <p style={{ color: "#cbd5e1", lineHeight: 1.6 }}>
          Trang này chỉ dành cho tài khoản Quản trị viên (Admin) đã được xác thực trên hệ thống Firestore.
        </p>
      </div>
    );
  }

  return children;
}
