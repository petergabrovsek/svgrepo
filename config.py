"""
Configuration file for SVG Repo Parser
"""

# Default settings
DEFAULT_OUTPUT_DIR = "downloaded_svgs"
DEFAULT_DELAY = 1.0  # Delay between downloads in seconds
DEFAULT_TIMEOUT = 30  # Request timeout in seconds
DEFAULT_MAX_RETRIES = 3  # Maximum retry attempts for failed downloads

# User agent to avoid being blocked
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"

# SVG file extensions
SVG_EXTENSIONS = ['.svg']

# Collection page patterns
COLLECTION_PATTERNS = [
    r'svgrepo\.com/collection/',
    r'svgrepo\.com/vectors/',
]

# Download patterns for different types of SVG sources
DOWNLOAD_PATTERNS = {
    'direct_svg': r'\.svg$',
    'svg_element': r'<svg[^>]*>.*?</svg>',
    'download_link': r'download.*?\.svg',
}
