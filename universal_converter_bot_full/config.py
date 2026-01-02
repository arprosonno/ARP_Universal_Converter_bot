import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

TEMP_DIR = "temp"

SUPPORTED_FORMATS = ["pdf", "png", "jpg", "jpeg", "txt", "docx", "pptx"]

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN environment variable not set")
