/**
 * EcoSort AI - Single Source of Truth cho công thức Eco-points, CO2 và Eco-Rank.
 */

export const ECO_POINTS_WEIGHTS = {
  RECYCLABLE: 10,
  NON_RECYCLABLE: 2,
  HAZARDOUS: 15,
  FEEDBACK_BONUS: 5,
  QUIZ_CORRECT: 10,
};

export const CO2_WEIGHTS_KG = {
  RECYCLABLE: 0.15,
  HAZARDOUS: 0.5,
};

/**
 * Tính tổng điểm Eco-points thống nhất từ lịch sử quét + điểm thưởng Firestore (Quiz/Feedback).
 */
export function calculateEcoPoints({
  recyclable = 0,
  nonRecyclable = 0,
  hazardous = 0,
  bonusPoints = 0,
} = {}) {
  const safe = (n) => Math.max(0, Number(n) || 0);
  return (
    safe(recyclable) * ECO_POINTS_WEIGHTS.RECYCLABLE +
    safe(nonRecyclable) * ECO_POINTS_WEIGHTS.NON_RECYCLABLE +
    safe(hazardous) * ECO_POINTS_WEIGHTS.HAZARDOUS +
    safe(bonusPoints)
  );
}

/**
 * Ước tính lượng CO2 giảm phát thải (kg) dựa trên số lượt phân loại Tái chế và Nguy hại.
 */
export function calculateCo2Saved({ recyclable = 0, hazardous = 0 } = {}) {
  const safe = (n) => Math.max(0, Number(n) || 0);
  const total =
    safe(recyclable) * CO2_WEIGHTS_KG.RECYCLABLE +
    safe(hazardous) * CO2_WEIGHTS_KG.HAZARDOUS;
  return total.toFixed(2);
}

/**
 * Xác định danh hiệu Eco-Rank theo tổng điểm Eco-points.
 */
export function getEcoRank(rawPoints = 0) {
  const points = Math.max(0, Number(rawPoints) || 0);

  if (points >= 350) {
    return {
      title: "Đại Sứ Hành Tinh Xanh",
      tier: "Rank Kim Cương",
      badgeColor: "#10b981",
      icon: "🌍",
      nextTier: 500,
      pointsNeeded: Math.max(0, 500 - points),
      progress: Math.min(100, Math.round((points / 500) * 100)),
      desc: "Thành viên nòng cốt dẫn đầu chiến dịch phân loại rác đô thị thông minh.",
    };
  }
  if (points >= 150) {
    return {
      title: "Hiệp Sĩ Môi Trường",
      tier: "Rank Vàng",
      badgeColor: "#06b6d4",
      icon: "🛡️",
      nextTier: 350,
      pointsNeeded: Math.max(0, 350 - points),
      progress: Math.round(((points - 150) / 200) * 100),
      desc: "Thói quen phân loại rác đã trở thành nếp sống sinh hoạt chuẩn mực.",
    };
  }
  if (points >= 50) {
    return {
      title: "Người Bảo Vệ Xanh",
      tier: "Rank Bạc",
      badgeColor: "#f59e0b",
      icon: "🌱",
      nextTier: 150,
      pointsNeeded: Math.max(0, 150 - points),
      progress: Math.round(((points - 50) / 100) * 100),
      desc: "Đang duy trì rất tốt việc phân loại rác và giảm phát thải mỗi ngày.",
    };
  }
  return {
    title: "Mầm Xanh Tập Sự",
    tier: "Rank Đồng",
    badgeColor: "#94a3b8",
    icon: "🌾",
    nextTier: 50,
    pointsNeeded: Math.max(0, 50 - points),
    progress: Math.round((points / 50) * 100),
    desc: "Khởi đầu hành trình sống xanh với ứng dụng phân loại rác EcoSort AI.",
  };
}
