#!/bin/bash
# SVG Repo Parser - Unix/Linux/macOS Shell Script
# Usage: ./download_svgs.sh "collection_url" [output_directory] [delay]

echo "🎨 SVG Repo Parser for Unix/Linux/macOS"
echo "========================================"

if [ $# -eq 0 ]; then
    echo "Usage: ./download_svgs.sh \"collection_url\" [output_directory] [delay]"
    echo ""
    echo "Examples:"
    echo "  ./download_svgs.sh \"https://www.svgrepo.com/collection/butterflies-3/\""
    echo "  ./download_svgs.sh \"https://www.svgrepo.com/collection/butterflies-3/\" \"my_svgs\""
    echo "  ./download_svgs.sh \"https://www.svgrepo.com/collection/butterflies-3/\" \"my_svgs\" 2.0"
    echo ""
    exit 1
fi

COLLECTION_URL="$1"
OUTPUT_DIR="${2:-downloaded_svgs}"
DELAY="${3:-1.0}"

echo "📁 Collection URL: $COLLECTION_URL"
echo "📂 Output Directory: $OUTPUT_DIR"
echo "⏱️  Delay: $DELAY seconds"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo "❌ Python is not installed or not in PATH"
    echo "Please install Python 3.11+ and try again"
    exit 1
fi

# Determine Python command
PYTHON_CMD=""
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
fi

# Check if required files exist
if [ ! -f "main.py" ]; then
    echo "❌ main.py not found in current directory"
    echo "Please run this script from the project directory"
    exit 1
fi

if [ ! -f "svg_downloader.py" ]; then
    echo "❌ svg_downloader.py not found in current directory"
    echo "Please run this script from the project directory"
    exit 1
fi

echo "🚀 Starting SVG download..."
echo ""

# Run the Python script
$PYTHON_CMD main.py "$COLLECTION_URL" --output "$OUTPUT_DIR" --delay "$DELAY"

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Download completed successfully!"
else
    echo ""
    echo "❌ Download failed with error code $?"
fi

echo ""
echo "📁 Check the \"$OUTPUT_DIR\" folder for downloaded SVGs"
echo ""
