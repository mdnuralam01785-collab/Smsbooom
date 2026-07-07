# config.py

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# ===========================
# Telegram Bot Configuration
# ===========================

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# Admin IDs
# Example:
# ADMIN_IDS=123456789,987654321

ADMIN_IDS = [
    int(admin_id)
    for admin_id in os.getenv("ADMIN_IDS", "").split(",")
    if admin_id.strip().isdigit()
]

# ===========================
# Database
# ===========================

DATABASE_NAME = os.getenv("DATABASE_NAME", "database.db")

# ===========================
# Bot Information
# ===========================

BOT_NAME = os.getenv("BOT_NAME", "My Telegram Bot")

BOT_VERSION = "1.0"

# ===========================
# Point System
# ===========================

START_BONUS = int(os.getenv("START_BONUS", "20"))

REFERRAL_BONUS = int(os.getenv("REFERRAL_BONUS", "10"))

POINT_NAME = os.getenv("POINT_NAME", "Points")

# ===========================
# Force Subscribe
# ===========================

FORCE_CHANNEL = os.getenv("FORCE_CHANNEL", "")

# Example:
# @YourChannel

# ===========================
# Coupon System
# ===========================

MAX_COUPON_USE = int(os.getenv("MAX_COUPON_USE", "100"))

# ===========================
# Broadcast
# ===========================

BROADCAST_DELAY = float(os.getenv("BROADCAST_DELAY", "0.08"))

# ===========================
# Logging
# ===========================

LOG_FILE = os.getenv("LOG_FILE", "bot.log")

# ===========================
# Notification API (Optional)
# ===========================

API_URL = os.getenv("API_URL", "")

API_KEY = os.getenv("API_KEY", "")

# ===========================
# Debug Mode
# ===========================

DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# ===========================
# Render
# ===========================

PORT = int(os.getenv("PORT", "10000"))
