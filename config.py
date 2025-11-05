"""
Configuration module for the Pharmaceutical Innovation AI Agent System
"""
import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-3.5-turbo")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1500"))

# Mock API Configuration
MOCK_API_HOST = "localhost"
MOCK_API_PORT = 8000

# Paths
REPORTS_DIR = "reports"
MOCK_DATA_DIR = "mock_data"
INTERNAL_DOCS_DIR = "mock_data/internal_docs"

# Ensure directories exist
os.makedirs(REPORTS_DIR, exist_ok=True)
os.makedirs(MOCK_DATA_DIR, exist_ok=True)
os.makedirs(INTERNAL_DOCS_DIR, exist_ok=True)

# Agent Configuration
AGENT_TIMEOUT = 60  # seconds
MAX_RETRIES = 3
