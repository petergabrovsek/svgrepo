# Quick Start Guide 🚀

Get up and running with SVG Repo Parser in minutes!

## Prerequisites ✅

- Python 3.11 or higher
- `uv` package manager (recommended) or `pip`

## Installation ⚡

### Option 1: Using uv (Recommended)

```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Initialize project
uv init . --python 3.11

# Install dependencies
uv add requests beautifulsoup4 lxml
```

### Option 2: Using pip

```bash
# Install dependencies
pip install -r requirements.txt
```

## Quick Test 🧪

Test the downloader with a sample collection:

```bash
python main.py "https://www.svgrepo.com/collection/butterflies-3/"
```

## What Happens Next? 📥

1. **Analysis**: The tool analyzes the collection page
2. **Discovery**: Finds all available SVG sources
3. **Download**: Downloads each SVG with respectful delays
4. **Organization**: Saves files to `downloaded_svgs/` folder
5. **Summary**: Creates a detailed download report

## Output 📁

- **SVG Files**: All downloaded SVGs in the output directory
- **Summary**: `download_summary.json` with download statistics
- **Logs**: Console output showing progress and results

## Customization ⚙️

```bash
# Custom output directory
python main.py "URL" --output "my_svgs"

# Custom delay between downloads
python main.py "URL" --delay 2.0

# Both options together
python main.py "URL" --output "my_svgs" --delay 2.0
```

## Need Help? 🤝

- Check the full [README.md](README.md) for detailed documentation
- Run `python main.py --help` for command line options
- Look at [example.py](example.py) for programmatic usage
- Check the `download_summary.json` file for detailed results

## Ready to Go! 🎯

You're all set! The tool will automatically:
- Handle different SVG source types
- Generate unique filenames
- Respect server resources
- Provide detailed progress updates

Happy downloading! 🎨✨
