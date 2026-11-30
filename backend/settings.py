"""
EcoSort AI Backend - Global Settings & Waste Taxonomy Configuration
Defines detection model path, confidence threshold, and mapping of 22 YOLO classes
into 3 regulatory waste categories (Recyclable, Non-Recyclable, Hazardous).
"""

import os
from pathlib import Path
from typing import Final, List, Set

# Thư mục gốc của backend module
BASE_DIR: Final[Path] = Path(__file__).resolve().parent

# Đường dẫn file trọng số mô hình YOLOv8 (hỗ trợ override qua biến môi trường DETECTION_MODEL)
_default_weights_path = BASE_DIR / "weights" / "best.pt"
_env_model = os.getenv("DETECTION_MODEL", "").strip()
if _env_model:
    _resolved_env_model = Path(_env_model)
    if not _resolved_env_model.is_absolute():
        _resolved_env_model = BASE_DIR / _resolved_env_model
    DETECTION_MODEL: Final[str] = str(_resolved_env_model)
else:
    DETECTION_MODEL: Final[str] = (
        str(_default_weights_path) if _default_weights_path.exists() else "weights/best.pt"
    )

# Ngưỡng tin cậy tối thiểu để chấp nhận bounding box phát hiện (0.0 -> 1.0)
CONFIDENCE_THRESHOLD: Final[float] = float(os.getenv("CONFIDENCE_THRESHOLD", "0.5"))

# Danh sách origins được phép gọi API qua CORS (phân tách bằng dấu phẩy)
_default_origins = "http://localhost:5173,http://127.0.0.1:5173"
ALLOWED_ORIGINS: Final[List[str]] = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", _default_origins).split(",")
    if origin.strip()
]

# ==============================================================================
# DANH MỤC 22 LỚP RÁC THẢI THEO QUY CHUẨN MÔI TRƯỜNG
# ==============================================================================

# 1. Rác Tái Chế (RECYCLABLE) - 5 classes
RECYCLABLE: Final[List[str]] = [
    "cardboard_box",        # Thùng bìa carton
    "can",                  # Lon kim loại (nhôm, sắt)
    "plastic_bottle_cap",   # Nắp chai nhựa
    "plastic_bottle",       # Chai nhựa PET/HDPE
    "reuseable_paper",      # Giấy in, giấy tập sạch
]

# 2. Rác Không Tái Chế / Rác Sinh Hoạt (NON-RECYCLABLE) - 11 classes
NON_RECYCLABLE: Final[List[str]] = [
    "plastic_bag",          # Túi nilon sinh hoạt
    "scrap_paper",          # Giấy dơ, khăn giấy ăn dính dầu
    "stick",                # Que gỗ, que kem
    "plastic_cup",          # Cốc nhựa dùng một lần
    "snack_bag",            # Vỏ bánh kẹo, bao bì bim bim
    "plastic_box",          # Hộp xốp, hộp nhựa định hình
    "straw",                # Ống hút nhựa
    "plastic_cup_lid",      # Nắp cốc trà sữa, cà phê
    "scrap_plastic",        # Mảnh nhựa vụn
    "cardboard_bowl",       # Tô giấy thức ăn tráng màng
    "plastic_cultery",      # Dao, thìa, dĩa nhựa
]

# 3. Rác Nguy Hại (HAZARDOUS) - 6 classes
HAZARDOUS: Final[List[str]] = [
    "battery",                  # Pin tiểu, pin sạc, pin cúc áo
    "chemical_spray_can",       # Bình xịt hóa chất, bình nén khí
    "chemical_plastic_bottle",  # Chai lọ đựng hóa chất tẩy rửa
    "chemical_plastic_gallon",  # Can nhựa hóa chất lớn
    "light_bulb",               # Bóng đèn huỳnh quang, bóng LED
    "paint_bucket",             # Thùng vỏ sơn tường
]

# Sets hỗ trợ tra cứu nhanh O(1) phục vụ xử lý hiệu năng cao
RECYCLABLE_SET: Final[Set[str]] = set(RECYCLABLE)
NON_RECYCLABLE_SET: Final[Set[str]] = set(NON_RECYCLABLE)
HAZARDOUS_SET: Final[Set[str]] = set(HAZARDOUS)

# Giới hạn dung lượng tệp ảnh tải lên tối đa (10MB theo FR-1.1)
MAX_UPLOAD_SIZE_BYTES: Final[int] = int(os.getenv("MAX_UPLOAD_SIZE_BYTES", str(10 * 1024 * 1024)))

# Từ điển tên tiếng Việt chuẩn hóa cho 22 nhãn YOLOv8
VIETNAMESE_NAMES: Final[dict] = {
    "cardboard_box": "Thùng Carton",
    "can": "Lon Kim Loại (Nhôm/Sắt)",
    "plastic_bottle_cap": "Nắp Chai Nhựa",
    "plastic_bottle": "Chai Nhựa (PET/HDPE)",
    "reuseable_paper": "Giấy Vở / Giấy In Tái Chế",
    "plastic_bag": "Túi Nilon Sinh Hoạt",
    "scrap_paper": "Giấy Dơ / Khăn Ăn Dính Dầu",
    "stick": "Que Gỗ / Que Kem",
    "plastic_cup": "Cốc Nhựa Dùng 1 Lần",
    "snack_bag": "Vỏ Bánh Kẹo / Bao Bì Màng",
    "plastic_box": "Hộp Xốp / Hộp Cơm",
    "straw": "Ống Hút Nhựa",
    "plastic_cup_lid": "Nắp Cốc Mang Đi",
    "scrap_plastic": "Mảnh Nhựa Vỡ Vụn",
    "cardboard_bowl": "Tô Giấy Đựng Thức Ăn",
    "plastic_cultery": "Muỗng Đũa Dao Nhựa",
    "battery": "Pin Gia Dụng (AA/AAA)",
    "chemical_spray_can": "Bình Xịt Khí Nén / Côn Trùng",
    "chemical_plastic_bottle": "Chai Lọ Hóa Chất Tẩy Rửa",
    "chemical_plastic_gallon": "Can Nhựa Hóa Chất",
    "light_bulb": "Bóng Đèn Huỳnh Quang / LED",
    "paint_bucket": "Thùng Vỏ Sơn Tường",
}

# Hướng dẫn xử lý chi tiết theo từng loại vật thể cụ thể
CLASS_SPECIFIC_GUIDES: Final[dict] = {
    "cardboard_box": "Tháo gỡ băng dính kim loại/nilon, gấp phẳng thùng carton để tiết kiệm diện tích và bỏ vào thùng tái chế.",
    "can": "Rửa sạch cặn đồ uống hoặc thực phẩm thừa, bóp dẹp để tiết kiệm diện tích và bỏ vào thùng rác tái chế.",
    "plastic_bottle": "Đổ sạch chất lỏng thừa, tháo nhãn nilon nếu có, bóp dẹp thân chai và bỏ vào thùng rác tái chế.",
    "plastic_bottle_cap": "Tháo rời khỏi thân chai, gom chung cùng các nắp nhựa nhỏ để tái chế hiệu quả.",
    "reuseable_paper": "Giữ giấy khô ráo, không để dính dầu mỡ, xếp phẳng và đưa vào thùng rác tái chế.",
    "plastic_bag": "Gom gọn, bỏ vào thùng rác sinh hoạt. Khuyến khích tái sử dụng hoặc hạn chế dùng túi nilon một lần.",
    "scrap_paper": "Giấy đã dính dầu mỡ/thực phẩm không thể tái chế, vui lòng bỏ vào thùng rác sinh hoạt.",
    "stick": "Que kem/que gỗ dùng một lần, bỏ vào thùng rác hữu cơ hoặc rác sinh hoạt thông thường.",
    "plastic_cup": "Cốc nhựa dùng một lần khó phân hủy, đổ sạch chất lỏng thừa và bỏ vào thùng rác sinh hoạt.",
    "snack_bag": "Bao bì snack/bánh kẹo là màng nhôm phức hợp không tái chế được, bỏ vào thùng rác sinh hoạt.",
    "plastic_box": "Hộp xốp/hộp cơm dính dầu mỡ, cạo sạch cặn thức ăn và bỏ vào thùng rác sinh hoạt.",
    "straw": "Ống hút nhựa kích thước nhỏ khó thu gom tái chế, bỏ vào thùng rác sinh hoạt.",
    "plastic_cup_lid": "Nắp cốc trà sữa/cà phê mang đi, bỏ vào thùng rác sinh hoạt.",
    "scrap_plastic": "Mảnh nhựa vỡ vụn, mảnh sắc nhọn gói cẩn thận và bỏ vào thùng rác sinh hoạt.",
    "cardboard_bowl": "Tô giấy có tráng màng chống thấm nước/dầu mỡ, bỏ vào thùng rác sinh hoạt.",
    "plastic_cultery": "Muỗng đũa nĩa nhựa dùng một lần, bỏ vào thùng rác sinh hoạt.",
    "battery": "Pin chứa kim loại nặng độc hại. Dán băng dính 2 cực, tuyệt đối không vứt vào thùng rác thường; mang tới điểm thu gom pin chuyên dụng.",
    "chemical_spray_can": "Bình xịt khí nén/thuốc xịt côn trùng có nguy cơ cháy nổ. Không đục thủng, cách ly và giao điểm thu gom chất thải nguy hại.",
    "chemical_plastic_bottle": "Chai chứa chất tẩy rửa độc hại, đậy chặt nắp, không xả ra nguồn nước, chuyển giao điểm thu gom nguy hại.",
    "chemical_plastic_gallon": "Can hóa chất độc hại/công nghiệp, cách ly an toàn và bàn giao đơn vị xử lý rác nguy hại.",
    "light_bulb": "Bóng đèn huỳnh quang/LED chứa thủy ngân và mảnh thủy tinh nguy hiểm, bọc giấy dày chống vỡ và gửi điểm thu gom rác nguy hại.",
    "paint_bucket": "Thùng sơn chứa hợp chất bay hơi độc hại. Đậy kín hoặc để khô hoàn toàn, mang đến điểm xử lý chất thải nguy hại.",
}
