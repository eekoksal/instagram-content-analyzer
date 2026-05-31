"""Configuration file for Instagram Content Analyzer"""
import os
from dotenv import load_dotenv

load_dotenv()

# Instagram Graph API Configuration
INSTAGRAM_ACCESS_TOKEN = os.getenv('INSTAGRAM_ACCESS_TOKEN')
INSTAGRAM_BUSINESS_ACCOUNT_ID = os.getenv('INSTAGRAM_BUSINESS_ACCOUNT_ID')
INSTAGRAM_API_VERSION = 'v18.0'
INSTAGRAM_GRAPH_API_URL = f'https://graph.instagram.com/{INSTAGRAM_API_VERSION}'

# API Rate Limiting
API_RATE_LIMIT = int(os.getenv('API_RATE_LIMIT', 200))
API_RATE_WINDOW = int(os.getenv('API_RATE_WINDOW', 3600))

# Data Configuration
DATA_DIR = 'data'
OUTPUT_DIR = 'output'
LOGS_DIR = 'logs'

# Create directories if they don't exist
for directory in [DATA_DIR, OUTPUT_DIR, LOGS_DIR]:
    os.makedirs(directory, exist_ok=True)

# Analysis Configuration
ANALYSIS_CONFIG = {
    'min_engagement_threshold': 0,
    'sentiment_analysis_enabled': True,
    'hashtag_analysis_enabled': True,
    'timing_analysis_enabled': True,
    'content_type_analysis_enabled': True,
    'audience_analysis_enabled': True,
    'color_analysis_enabled': True,
}

# Output Formats
OUTPUT_FORMATS = {
    'excel': '.xlsx',
    'pdf': '.pdf',
    'json': '.json',
    'csv': '.csv',
}
