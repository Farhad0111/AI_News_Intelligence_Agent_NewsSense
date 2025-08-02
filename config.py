"""
Configuration file for NewsSense AI News Intelligence Agent
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys and Tokens
NEWS_API_KEY = os.getenv("newsAPI")
GITHUB_API_KEY = os.getenv("GitHub_Api")
TAVILY_API_KEY = os.getenv("Tavily_API")
OPENAI_MODEL = os.getenv("model", "text-davinci-003")

# API Endpoints
NEWS_API_BASE_URL = "https://newsapi.org/v2"
OPENAI_API_BASE_URL = "https://api.openai.com/v1"

# Application Settings
APP_TITLE = "NewsSense - AI News Intelligence Agent"
APP_DESCRIPTION = "Multi-agent system for tracking, verifying, and summarizing breaking news"

# News Categories
NEWS_CATEGORIES = [
    "general", "business", "entertainment", "health", 
    "science", "sports", "technology"
]

# Agent Settings
MAX_HEADLINES = 10
SUMMARY_MAX_LENGTH = 500
FACT_CHECK_SOURCES_LIMIT = 5

# Streamlit Configuration
PAGE_CONFIG = {
    "page_title": "NewsSense",
    "page_icon": "🧠",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Logging Configuration (Simplified)
LOGGING_ENABLED = True
LOG_LEVEL = "INFO"

# Vector Database Settings (Simplified)
VECTOR_DB_PATH = "./data/vector_db"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200