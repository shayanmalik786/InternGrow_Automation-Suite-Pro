"""
Configuration file for Automation Suite Pro.

This module stores application settings that are shared
across the project.
"""

# Application

APP_NAME = "Automation Suite Pro"
APP_VERSION = "1.0"

# Window

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

MIN_WIDTH = 1000
MIN_HEIGHT = 650

# ttkbootstrap theme

THEME = "flatly"

# Sidebar

SIDEBAR_WIDTH = 240

# Project folders

SOURCE_FOLDER = "sample_files"
DESTINATION_FOLDER = "organized_files"
REPORT_FOLDER = "reports"
LOG_FOLDER = "logs"

# ZIP archive

ZIP_NAME = "logs_backup.zip"

# Supported file types

FILE_CATEGORIES = {
    "Images": [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".bmp",
        ".webp"
    ],

    "Documents": [
        ".pdf",
        ".doc",
        ".docx",
        ".txt"
    ],

    "Spreadsheets": [
        ".xlsx",
        ".csv"
    ],

    "Presentations": [
        ".ppt",
        ".pptx"
    ],

    "Videos": [
        ".mp4",
        ".avi",
        ".mkv",
        ".mov"
    ],

    "Music": [
        ".mp3",
        ".wav"
    ],

    "Archives": [
        ".zip",
        ".rar",
        ".7z"
    ],

    "Python": [
        ".py"
    ]
}