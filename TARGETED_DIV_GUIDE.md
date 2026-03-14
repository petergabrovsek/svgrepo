# Targeted Div SVG Extraction Guide 🎯

This guide explains how to use the enhanced SVG downloader that specifically targets divs with class `style_Node__GkK82` on svgrepo.com.

## What This Solves 🎯

Many modern websites, including svgrepo.com, use CSS modules that generate unique class names like `style_Node__GkK82`. The SVGs you want are often embedded inside these specific divs, making them hard to find with generic selectors.

## How It Works 🔍

1. **Targeted Search**: The downloader specifically looks for divs with class `style_Node__GkK82`
2. **Deep Extraction**: Within each targeted div, it searches for:
   - Direct `<svg>` elements
   - Data attributes containing SVG content
   - Script tags with embedded SVG data
   - Download links to SVG files
   - Image tags pointing to SVG sources
3. **Fallback Methods**: If no targeted divs are found, it falls back to general SVG detection

## Usage Examples 📖

### Basic Usage
```bash
python main.py "https://www.svgrepo.com/collection/butterflies-3/"
```

### With Custom Settings
```bash
python main.py "https://www.svgrepo.com/collection/butterflies-3/" --output "butterfly_svgs" --delay 2.0
```

### Test the Targeted Div Functionality
```bash
python test_targeted_divs.py
```

## What You'll See 📊

The downloader will show you:
```
🎯 Found X target divs with class 'style_Node__GkK82'
📊 Found X potential SVG sources

📋 Source breakdown:
  • targeted_svg: X sources
  • targeted_data_attribute: X sources
  • targeted_script_svg: X sources
  • targeted_download_link: X sources
  • targeted_image_src: X sources

🚀 Starting downloads with 1.0s delay between requests...

📥 [1/X] Processing targeted_svg: targeted_svg_1_1.svg
   📍 From div 1, source 1
✅ Downloaded: targeted_svg_1_1.svg
```

## File Naming Convention 📝

Files are named with a clear hierarchy:
- `targeted_svg_{div_index}_{source_index}.svg` - SVGs found directly in divs
- `targeted_data_{div_index}_{source_index}.svg` - SVGs from data attributes
- `targeted_script_{div_index}_{source_index}.svg` - SVGs from script content
- `targeted_download_{div_index}_{source_index}.svg` - SVGs from download links
- `targeted_image_{div_index}_{source_index}.svg` - SVGs from image sources

## Advanced Features ⚙️

### Source Breakdown
The downloader provides detailed statistics about where SVGs were found:
- How many were in each div
- What type of source each SVG was
- Success/failure rates for each source type

### Detailed Logging
Each download shows:
- Which div it came from
- What type of source it was
- Progress through the collection

## Troubleshooting 🔧

### No SVGs Found in Targeted Divs
- Check if the class name is still `style_Node__GkK82`
- The class name might have changed (CSS modules generate new names)
- Try running with verbose output to see what's being detected

### Partial Downloads
- Some SVGs might be in different formats
- Check the source breakdown to see what types were found
- Look at the failed downloads list for specific errors

### Performance
- Increase the delay between downloads if you're getting rate limited
- The tool respects server resources by default

## Example Output Structure 📁

```
targeted_div_test/
├── targeted_svg_1_1.svg          # First SVG from first div
├── targeted_svg_1_2.svg          # Second SVG from first div
├── targeted_data_2_1.svg         # Data attribute SVG from second div
├── targeted_script_3_1.svg       # Script SVG from third div
├── download_summary.json          # Detailed download report
└── ...
```

## Why This Approach? 🤔

1. **Precision**: Targets exactly where your SVGs are located
2. **Efficiency**: Doesn't waste time on irrelevant page content
3. **Reliability**: Multiple extraction methods ensure nothing is missed
4. **Transparency**: Clear reporting of what was found and where
5. **Flexibility**: Falls back to general methods if targeted approach fails

## Ready to Extract! 🚀

You now have a powerful tool that specifically targets the divs containing your SVGs. The enhanced detection will find SVGs that might be hidden in data attributes, script content, or other embedded formats within those targeted divs.

Happy targeted SVG extraction! 🎨✨
