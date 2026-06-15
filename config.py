import os
from dotenv import load_dotenv

# Tự động tìm và nạp các biến từ file ẩn .env
load_dotenv()

# Lấy API Key từ biến môi trường của hệ thống máy tính
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Hồ sơ sức khỏe người dùng (Giữ nguyên độ thông minh cá nhân hóa)
USER_PROFILE = {
    "allergies": [],
    "diet": "Supplement-Safe",
    "health_conditions": ["immune support need"]
}

# Tên file nhật ký lưu lịch sử
LOG_FILE = "history_log.csv"
