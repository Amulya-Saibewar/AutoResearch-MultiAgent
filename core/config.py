import os

from dotenv import load_dotenv

# ============================================================
# LOAD ENV
# ============================================================

load_dotenv()

# ============================================================
# API
# ============================================================

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)

# ============================================================
# MODEL
# ============================================================

# Best lightweight model for:
# - free tier
# - fast inference
# - low latency
# - lower token usage

MODEL_NAME = "gemini-2.5-flash-lite"

# ============================================================
# GEMINI RATE CONTROL
# ============================================================

# Delay before EVERY Gemini request
# Keeps free tier stable

GEMINI_REQUEST_DELAY = 3

# Delay after Gemini failures

GEMINI_RETRY_DELAY = 12

# Maximum Gemini retries

GEMINI_MAX_RETRIES = 2

# ============================================================
# ARXIV CONTROL
# ============================================================

# Delay between arXiv requests

ARXIV_DELAY = 2

# arXiv internal retries

ARXIV_RETRIES = 2

# ============================================================
# RETRIEVAL CONFIG
# ============================================================

# Keep low for free-tier safety

TARGET_PAPERS = 3

# Minimum relevance score

SCORE_THRESHOLD = 5

# Retry rounds for query refinement

MAX_RETRIES = 1

# Papers fetched per query

FETCH_PER_QUERY = 2

# Maximum retry queries generated

MAX_RETRY_QUERIES = 2

# ============================================================
# STREAMLIT UI
# ============================================================

APP_TITLE = "AutoResearch"

APP_ICON = "🔬"

# ============================================================
# OUTPUTS
# ============================================================

BASE_OUTPUT_DIR = "outputs"

LOG_DIR = os.path.join(
    BASE_OUTPUT_DIR,
    "logs"
)

REPORT_DIR = os.path.join(
    BASE_OUTPUT_DIR,
    "reports"
)

SESSION_DIR = os.path.join(
    BASE_OUTPUT_DIR,
    "sessions"
)

PAPERS_DIR = os.path.join(
    BASE_OUTPUT_DIR,
    "papers"
)