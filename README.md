# SVG Repo Parser 🎨

A Python tool to download SVG files from [svgrepo.com](https://www.svgrepo.com) collections using the modern `uv` package manager.

## Features ✨

- **Collection Downloads**: Download entire SVG collections from svgrepo.com
- **Automatic Pagination**: Automatically detects and navigates through multi-page collections
- **Collection-Specific Directories**: Creates separate directories for each collection to keep downloads organized
- **ContentUrl Image Priority**: Specifically targets `<img>` tags with `itemprop="contentUrl"` attribute
- **Smart Filename Generation**: Uses alt/title attributes for meaningful filenames
- **Multiple Source Detection**: Automatically finds SVGs from various sources:
  - **Primary**: `<img>` tags with `itemprop="contentUrl"` and SVG sources
  - **Fallback**: Other `<img>` tags with SVG sources
  - **Fallback**: SVGs inside targeted divs with class `style_Node__GkK82`
  - Direct SVG download links, embedded SVG elements, data attributes
- **Intelligent Naming**: Uses alt/title text for descriptive filenames
- **Respectful Scraping**: Configurable delays between downloads and page requests
- **Comprehensive Logging**: Detailed progress, page information, and error reporting
- **Download Summary**: JSON summary of all downloads across all pages
- **Command Line Interface**: Easy-to-use CLI with various options

## Installation 🚀

### Prerequisites

- Python 3.11 or higher
- `uv` package manager

### Install uv (if not already installed)

**Windows (PowerShell):**
```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Setup the Project

1. **Clone or create the project:**
```bash
mkdir svgrepo_parser
cd svgrepo_parser
```

2. **Initialize with uv:**
```bash
uv init . --python 3.11
```

3. **Install dependencies:**
```bash
uv add requests beautifulsoup4 lxml
```

## Usage 📖

### Basic Usage

Download a collection from svgrepo.com:

```bash
python main.py "https://www.svgrepo.com/collection/butterflies-3/"
```

### Advanced Options

```bash
# Custom output directory
python main.py "https://www.svgrepo.com/collection/butterflies-3/" --output "my_butterflies"

# Custom delay between downloads (be respectful to the server)
python main.py "https://www.svgrepo.com/collection/butterflies-3/" --delay 2.0

# Verbose output
python main.py "https://www.svgrepo.com/collection/butterflies-3/" --verbose
```

### Command Line Arguments

- `url`: The svgrepo.com collection URL (required)
- `--output, -o`: Output directory for downloaded SVGs (default: `downloaded_svgs`)
- `--delay, -d`: Delay between downloads in seconds (default: `1.0`)
- `--verbose, -v`: Enable verbose output

## Examples 🎯

### Download Butterfly Collection
```bash
python main.py "https://www.svgrepo.com/collection/butterflies-3/"
```

### Download to Custom Directory
```bash
python main.py "https://www.svgrepo.com/collection/butterflies-3/" --output "butterfly_svgs"
```

### Download with Longer Delay
```bash
python main.py "https://www.svgrepo.com/collection/butterflies-3/" --delay 3.0
```

## Project Structure 📁

```
svgrepo_parser/
├── main.py              # Command line interface
├── svg_downloader.py    # Core SVG downloader class
├── config.py            # Configuration settings
├── pyproject.toml       # Project dependencies
├── README.md            # This file
└── .venv/               # Virtual environment (created by uv)
```

## Output Directory Structure 📂

```
downloaded_svgs/                    # Base output directory
├── butterflies-3/                  # Collection-specific directory
│   ├── butterfly.svg              # Downloaded SVG files
│   ├── butterfly_1.svg
│   ├── butterfly_2.svg
│   └── download_summary.json      # Collection summary
├── brazilian-birds-filled-vectors/ # Another collection
│   ├── brazilian_bird_1.svg
│   ├── brazilian_bird_2.svg
│   └── download_summary.json
└── animal-icons/                   # Yet another collection
    ├── animal_icon_1.svg
    └── download_summary.json
```

## How It Works 🔍

1. **URL Analysis**: The tool analyzes the provided svgrepo.com collection URL
2. **Collection Directory Creation**: Automatically creates a dedicated directory for the collection
3. **Pagination Detection**: Automatically detects if the collection spans multiple pages
4. **Multi-Page Processing**: Iterates through all pages in the collection
5. **ContentUrl Image Search**: On each page, primarily looks for `<img>` tags with `itemprop="contentUrl"` and SVG sources
6. **Content Parsing**: Uses BeautifulSoup to parse the HTML and find SVG sources
7. **Source Detection**: Identifies SVGs with priority order:
   - **Primary**: `<img>` tags with `itemprop="contentUrl"` attribute pointing to SVG files
   - **Fallback 1**: Other `<img>` tags with SVG sources
   - **Fallback 2**: SVGs inside targeted divs with class `style_Node__GkK82`
   - **Fallback 3**: Direct `.svg` file links, embedded `<svg>` elements, data attributes
8. **Intelligent Naming**: Uses alt/title attributes for descriptive filenames
9. **Download Process**: Downloads each SVG with configurable delays
10. **File Management**: Creates unique filenames and organizes downloads
11. **Summary Generation**: Provides comprehensive download statistics across all pages

## Configuration ⚙️

Edit `config.py` to customize:

- Default output directory
- Download delays
- Request timeouts
- User agent strings
- File patterns

## Dependencies 📦

- **requests**: HTTP library for making requests
- **beautifulsoup4**: HTML parsing and navigation
- **lxml**: Fast XML/HTML parser
- **pathlib**: Modern path handling
- **typing**: Type hints for better code quality

## Best Practices 🌟

1. **Be Respectful**: Use appropriate delays between downloads
2. **Check Terms of Service**: Ensure you comply with svgrepo.com's terms
3. **Monitor Usage**: Don't overwhelm the server with too many requests
4. **Backup Downloads**: Keep copies of important SVGs
5. **Verify Files**: Check downloaded SVGs for completeness

## Troubleshooting 🔧

### Common Issues

**"URL must be from svgrepo.com"**
- Ensure the URL is from svgrepo.com
- Check for typos in the URL

**"No SVGs found"**
- The collection might not contain downloadable SVGs
- Try a different collection URL
- Check if the page requires authentication

**Download failures**
- Check your internet connection
- Verify the URL is accessible
- Try increasing the delay between downloads

### Getting Help

1. Check the error messages for specific issues
2. Verify the collection URL is correct
3. Try with a different collection
4. Check the `download_summary.json` file for details

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

## License 📄

This project is open source and available under the [MIT License](LICENSE).

## Disclaimer ⚠️

This tool is for educational and personal use. Please respect svgrepo.com's terms of service and use responsibly. The authors are not responsible for any misuse of this tool.

---

**Happy SVG downloading! 🎨✨**
