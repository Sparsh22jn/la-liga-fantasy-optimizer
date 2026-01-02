"""
Configuration settings for La Liga Fantasy Optimizer.
Loads sensitive data from .env file.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
PROJECT_ROOT = Path(__file__).parent.parent
load_dotenv(PROJECT_ROOT / '.env')

# =============================================================================
# API KEYS
# =============================================================================
API_FOOTBALL_KEY = os.getenv('API_FOOTBALL_KEY')
RAPIDAPI_KEY = os.getenv('RAPIDAPI_KEY')

# =============================================================================
# API ENDPOINTS
# =============================================================================
API_FOOTBALL_BASE_URL = "https://v3.football.api-sports.io"

# =============================================================================
# LA LIGA SETTINGS
# =============================================================================
LA_LIGA_ID = 140

# =============================================================================
# DATA PATHS
# =============================================================================
DATA_DIR = PROJECT_ROOT / 'data'
RAW_DIR = DATA_DIR / 'raw'
PROCESSED_DIR = DATA_DIR / 'processed'
INTERIM_DIR = DATA_DIR / 'interim'

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================
def get_api_football_headers():
    """Get headers for API-Football requests."""
    if not API_FOOTBALL_KEY:
        raise ValueError("API_FOOTBALL_KEY not found. Please set it in .env file.")
    return {'x-apisports-key': API_FOOTBALL_KEY}


# Validate on import
if not API_FOOTBALL_KEY:
    print("⚠️  Warning: API_FOOTBALL_KEY not found in .env file")
