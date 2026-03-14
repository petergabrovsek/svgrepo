"""
Advanced SVG Downloader for svgrepo.com
"""

import os
import re
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from pathlib import Path
from typing import List, Optional, Dict, Any
import json
from config import *


class SVGrepoDownloader:
    def __init__(self, output_dir: str = DEFAULT_OUTPUT_DIR, delay: float = DEFAULT_DELAY):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': USER_AGENT,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
        self.base_output_dir = Path(output_dir)
        self.base_output_dir.mkdir(exist_ok=True)
        self.output_dir = None  # Will be set per collection
        self.delay = delay
        self.downloaded_files = []
        self.failed_downloads = []
        
    def download_collection(self, collection_url: str) -> Dict[str, Any]:
        """Download all SVGs from a collection page, including all paginated pages"""
        print(f"🔍 Analyzing collection: {collection_url}")
        
        # Create collection-specific directory
        collection_name = self._extract_collection_name(collection_url)
        self.output_dir = self.base_output_dir / collection_name
        self.output_dir.mkdir(exist_ok=True)
        
        print(f"📁 Created collection directory: {self.output_dir}")
        
        all_svg_sources = []
        all_source_types = {}
        pages_processed = 0
        
        try:
            # Start with the first page
            current_url = collection_url
            page_number = 1
            
            while current_url:
                print(f"\n📄 Processing page {page_number}: {current_url}")
                
                # Get the collection page
                response = self.session.get(current_url, timeout=DEFAULT_TIMEOUT)
                response.raise_for_status()
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find all SVG-related content on this page
                page_svg_sources = self._find_svg_sources(soup, current_url)
                
                print(f"📊 Found {len(page_svg_sources)} potential SVG sources on page {page_number}")
                
                # Add page information to each source
                for source in page_svg_sources:
                    source['page_number'] = page_number
                    source['page_url'] = current_url
                
                all_svg_sources.extend(page_svg_sources)
                
                # Group sources by type for this page
                page_source_types = {}
                for source in page_svg_sources:
                    source_type = source['type']
                    if source_type not in page_source_types:
                        page_source_types[source_type] = []
                    page_source_types[source_type].append(source)
                
                # Merge with overall source types
                for source_type, sources in page_source_types.items():
                    if source_type not in all_source_types:
                        all_source_types[source_type] = []
                    all_source_types[source_type].extend(sources)
                
                pages_processed += 1
                
                # Look for next page
                next_page_url = self._find_next_page(soup, current_url)
                if next_page_url:
                    print(f"🔄 Found next page: {next_page_url}")
                    current_url = next_page_url
                    page_number += 1
                    
                    # Be respectful - add delay between page requests
                    if pages_processed > 1:  # Don't delay after the first page
                        print(f"⏱️  Waiting {self.delay}s before processing next page...")
                        time.sleep(self.delay)
                else:
                    print(f"✅ No more pages found. Collection complete.")
                    break
            
            print(f"\n📚 Collection Summary:")
            print(f"  • Pages processed: {pages_processed}")
            print(f"  • Total SVG sources found: {len(all_svg_sources)}")
            
            # Group all sources by type for better reporting
            print("\n📋 Overall source breakdown:")
            for source_type, sources in all_source_types.items():
                print(f"  • {source_type}: {len(sources)} sources")
            
            # Download each SVG
            print(f"\n🚀 Starting downloads with {self.delay}s delay between requests...")
            for i, source in enumerate(all_svg_sources, 1):
                print(f"\n📥 [{i}/{len(all_svg_sources)}] Processing {source['type']}: {source['filename']}")
                print(f"   📄 From page {source.get('page_number', 'unknown')}")
                if 'div_index' in source:
                    print(f"   📍 From div {source['div_index']}, source {source['source_index']}")
                
                self._download_svg_source(source)
                if i < len(all_svg_sources):  # Don't sleep after the last download
                    time.sleep(self.delay)  # Be respectful to the server
                
            # Generate summary (remove non-serializable elements)
            serializable_source_types = {}
            for source_type, sources in all_source_types.items():
                serializable_sources = []
                for source in sources:
                    # Create a serializable version without BeautifulSoup elements
                    serializable_source = {
                        'type': source.get('type'),
                        'filename': source.get('filename'),
                        'url': source.get('url'),
                        'alt_text': source.get('alt_text'),
                        'title': source.get('title'),
                        'index': source.get('index'),
                        'div_index': source.get('div_index'),
                        'source_index': source.get('source_index'),
                        'page_number': source.get('page_number'),
                        'page_url': source.get('page_url')
                    }
                    # Remove None values
                    serializable_source = {k: v for k, v in serializable_source.items() if v is not None}
                    serializable_sources.append(serializable_source)
                serializable_source_types[source_type] = serializable_sources
            
            summary = {
                'collection_url': collection_url,
                'pages_processed': pages_processed,
                'total_found': len(all_svg_sources),
                'successfully_downloaded': len(self.downloaded_files),
                'failed_downloads': len(self.failed_downloads),
                'downloaded_files': self.downloaded_files,
                'failed_downloads': self.failed_downloads,
                'output_directory': str(self.output_dir.absolute()),
                'source_breakdown': serializable_source_types
            }
            
            self._save_summary(summary)
            return summary
            
        except Exception as e:
            print(f"❌ Error downloading collection: {e}")
            return {'error': str(e)}
    
    def _find_svg_sources(self, soup: BeautifulSoup, base_url: str) -> List[Dict[str, Any]]:
        """Find all potential SVG sources on the page"""
        sources = []
        
        # Primary Method: Look for img tags with itemprop="contentUrl" and SVG sources
        img_tags_with_itemprop = soup.find_all('img', {'itemprop': 'contentUrl', 'src': re.compile(r'\.svg$')})
        print(f"🎯 Found {len(img_tags_with_itemprop)} img tags with itemprop='contentUrl' and SVG sources")
        
        for i, img in enumerate(img_tags_with_itemprop):
            src = img.get('src')
            alt = img.get('alt', '')
            title = img.get('title', '')
            
            if src:
                img_url = urljoin(base_url, src)
                
                # Extract filename from URL or use alt/title as fallback
                filename = self._get_filename_from_url(img_url)
                if not filename:
                    # Use alt or title as filename if available
                    if alt and 'svg' in alt.lower():
                        filename = self._sanitize_filename(alt) + '.svg'
                    elif title and 'svg' in title.lower():
                        filename = self._sanitize_filename(title) + '.svg'
                    else:
                        filename = f"contentUrl_svg_{i+1}.svg"
                
                sources.append({
                    'type': 'contentUrl_image',
                    'url': img_url,
                    'filename': filename,
                    'element': img,
                    'alt_text': alt,
                    'title': title,
                    'index': i + 1
                })
                
                print(f"  📷 Found: {filename} - {alt}")
        
        # Fallback Method 1: Look for other img tags with SVG sources (if no contentUrl found)
        if not sources:
            print("🔄 No contentUrl images found, checking other img tags with SVG sources...")
            img_tags = soup.find_all('img', src=re.compile(r'\.svg$'))
            print(f"🎯 Found {len(img_tags)} img tags with SVG sources")
            
            for i, img in enumerate(img_tags):
                src = img.get('src')
                alt = img.get('alt', '')
                title = img.get('title', '')
                
                if src:
                    img_url = urljoin(base_url, src)
                    filename = self._get_filename_from_url(img_url) or f"image_svg_{i+1}.svg"
                    
                    sources.append({
                        'type': 'image_src',
                        'url': img_url,
                        'filename': filename,
                        'element': img,
                        'alt_text': alt,
                        'title': title,
                        'index': i + 1
                    })
        
        # Fallback Method 2: Look for SVGs inside specific divs with class 'style_Node__GkK82' (if no images found)
        if not sources:
            print("🔄 No img tags with SVGs found, checking targeted divs...")
            target_divs = soup.find_all('div', class_='style_Node__GkK82')
            print(f"🎯 Found {len(target_divs)} target divs with class 'style_Node__GkK82'")
            
            for i, div in enumerate(target_divs):
                # Only look for image sources within these divs
                img_tags_in_div = div.find_all('img', src=re.compile(r'\.svg$'))
                for j, img in enumerate(img_tags_in_div):
                    src = img.get('src')
                    if src:
                        img_url = urljoin(base_url, src)
                        filename = self._get_filename_from_url(img_url) or f"targeted_image_{i+1}_{j+1}.svg"
                        sources.append({
                            'type': 'targeted_image_src',
                            'url': img_url,
                            'filename': filename,
                            'element': img,
                            'source_div': div,
                            'div_index': i + 1,
                            'source_index': j + 1
                        })
        
        return sources
    
    def _find_next_page(self, soup: BeautifulSoup, current_url: str) -> Optional[str]:
        """Find the next page URL in a collection"""
        try:
            # Look for next page links with various patterns
            next_page_patterns = [
                # Pattern 1: <a title="Next Page" href="/collection/name/2">
                {'title': 'Next Page'},
                # Pattern 2: <a title="Next" href="/collection/name/2">
                {'title': 'Next'},
                # Pattern 3: <a class="next" href="/collection/name/2">
                {'class': 'next'},
                # Pattern 4: <a class="next-page" href="/collection/name/2">
                {'class': 'next-page'},
                # Pattern 5: <a class="pagination-next" href="/collection/name/2">
                {'class': 'pagination-next'},
                # Pattern 6: Text containing "Next" or "Next Page"
                {'text': re.compile(r'next', re.IGNORECASE)},
                # Pattern 7: Links with href containing page numbers
                {'href': re.compile(r'/\d+/?$')}
            ]
            
            for pattern in next_page_patterns:
                if 'text' in pattern:
                    # Search for links with specific text content
                    links = soup.find_all('a', string=pattern['text'])
                else:
                    # Search for links with specific attributes
                    links = soup.find_all('a', attrs=pattern)
                
                for link in links:
                    href = link.get('href')
                    if href:
                        # Convert relative URL to absolute
                        next_url = urljoin(current_url, href)
                        
                        # Check if this is actually a next page (not the current page)
                        if next_url != current_url:
                            # Verify it's a valid next page URL
                            if self._is_valid_next_page_url(next_url, current_url):
                                print(f"🔍 Found next page link: {link.get('title', 'No title')} -> {next_url}")
                                return next_url
            
            return None
            
        except Exception as e:
            print(f"⚠️  Error finding next page: {e}")
            return None
    
    def _is_valid_next_page_url(self, next_url: str, current_url: str) -> bool:
        """Check if a URL is a valid next page URL"""
        try:
            # Parse URLs
            current_parsed = urlparse(current_url)
            next_parsed = urlparse(next_url)
            
            # Check if it's the same collection (same path structure)
            current_path = current_parsed.path
            next_path = next_parsed.path
            
            # Extract collection base path (remove page number if present)
            collection_base = re.sub(r'/\d+/?$', '', current_path)
            
            # Check if next page follows the collection pattern
            if next_path.startswith(collection_base):
                # Check if it has a page number
                page_match = re.search(r'/(\d+)/?$', next_path)
                if page_match:
                    page_num = int(page_match.group(1))
                    # Check if it's a reasonable page number (not too high)
                    if 1 <= page_num <= 100:  # Reasonable limit
                        return True
            
            return False
            
        except Exception as e:
            print(f"⚠️  Error validating next page URL: {e}")
            return False
    
    def _extract_collection_name(self, collection_url: str) -> str:
        """Extract a clean collection name from the URL"""
        try:
            # Parse the URL
            parsed = urlparse(collection_url)
            path = parsed.path
            
            # Extract the collection part from the path
            # Example: /collection/brazilian-birds-filled-vectors/ -> brazilian-birds-filled-vectors
            # Example: /collection/butterflies-3/ -> butterflies-3
            
            # Remove leading and trailing slashes
            path = path.strip('/')
            
            # Split by '/' and get the last part (collection name)
            parts = path.split('/')
            if len(parts) >= 2 and parts[0] == 'collection':
                collection_name = parts[1]
            else:
                # Fallback: use the last part of the path
                collection_name = parts[-1] if parts else 'unknown_collection'
            
            # Clean up the collection name
            collection_name = self._sanitize_collection_name(collection_name)
            
            return collection_name
            
        except Exception as e:
            print(f"⚠️  Error extracting collection name: {e}")
            return 'unknown_collection'
    
    def _sanitize_collection_name(self, name: str) -> str:
        """Sanitize collection name for use as directory name"""
        # Remove or replace invalid directory characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            name = name.replace(char, '_')
        
        # Remove extra spaces and convert to lowercase
        name = re.sub(r'\s+', '_', name.strip())
        name = name.lower()
        
        # Ensure name is not empty
        if not name:
            name = 'unknown_collection'
        
        # Limit length to avoid filesystem issues
        if len(name) > 100:
            name = name[:100]
        
        return name
    
    def _extract_svg_from_targeted_div(self, div: BeautifulSoup) -> List[Dict[str, Any]]:
        """Extract SVG content from a targeted div with class 'style_Node__GkK82'"""
        svg_sources = []
        
        # Look for SVG elements directly
        svg_elements = div.find_all('svg')
        for svg in svg_elements:
            svg_sources.append({
                'type': 'targeted_svg',
                'content': str(svg),
                'element': svg
            })
        
        # Look for data attributes that might contain SVG content
        data_attrs = ['data-svg', 'data-icon', 'data-content']
        for attr in data_attrs:
            elements_with_data = div.find_all(attrs={attr: True})
            for element in elements_with_data:
                content = element.get(attr)
                if content and ('<svg' in content or 'svg' in content.lower()):
                    svg_sources.append({
                        'type': 'targeted_data_attribute',
                        'content': content,
                        'element': element,
                        'attribute': attr
                    })
        
        # Look for script tags that might contain SVG data
        script_tags = div.find_all('script')
        for script in script_tags:
            script_content = script.string
            if script_content and ('<svg' in script_content or 'svg' in script_content.lower()):
                # Extract SVG content from script
                svg_match = re.search(r'<svg[^>]*>.*?</svg>', script_content, re.DOTALL)
                if svg_match:
                    svg_sources.append({
                        'type': 'targeted_script_svg',
                        'content': svg_match.group(0),
                        'element': script
                    })
        
        # Look for download links
        download_links = div.find_all('a', href=re.compile(r'\.svg$'))
        for link in download_links:
            href = link.get('href')
            if href:
                svg_sources.append({
                    'type': 'targeted_download_link',
                    'url': href,
                    'element': link
                })
        
        # Look for image tags
        img_tags = div.find_all('img', src=re.compile(r'\.svg$'))
        for img in img_tags:
            src = img.get('src')
            if src:
                svg_sources.append({
                    'type': 'targeted_image_src',
                    'url': src,
                    'element': img
                })
        
        return svg_sources
    
    def _download_svg_source(self, source: Dict[str, Any]) -> bool:
        """Download SVG from a source"""
        try:
            if source['type'] == 'contentUrl_image':
                return self._download_svg_url(source['url'], source['filename'])
            elif source['type'] == 'image_src':
                return self._download_svg_url(source['url'], source['filename'])
            elif source['type'] == 'targeted_image_src':
                return self._download_svg_url(source['url'], source['filename'])
            elif source['type'] == 'targeted_svg':
                return self._download_svg_content(source['content'], source['filename'])
            elif source['type'] == 'targeted_data_attribute':
                return self._download_svg_content(source['content'], source['filename'])
            elif source['type'] == 'targeted_script_svg':
                return self._download_svg_content(source['content'], source['filename'])
            elif source['type'] == 'targeted_download_link':
                return self._download_svg_url(source['url'], source['filename'])
            elif source['type'] == 'download_link':
                return self._download_svg_url(source['url'], source['filename'])
            elif source['type'] == 'embedded_svg':
                return self._download_svg_content(source['content'], source['filename'])
            elif source['type'] == 'data_attribute':
                return self._download_svg_content(source['content'], source['filename'])
            else:
                print(f"⚠️ Unknown source type: {source['type']}")
                return False
                
        except Exception as e:
            print(f"❌ Error downloading {source.get('filename', 'unknown')}: {e}")
            self.failed_downloads.append({
                'filename': source.get('filename', 'unknown'),
                'error': str(e),
                'source': source
            })
            return False
    
    def _download_svg_url(self, svg_url: str, filename: Optional[str] = None) -> bool:
        """Download SVG from a URL"""
        try:
            if not filename:
                filename = self._get_filename_from_url(svg_url) or "downloaded.svg"
            
            # Ensure filename has .svg extension
            if not filename.endswith('.svg'):
                filename += '.svg'
            
            # Make filename unique if it already exists
            filename = self._make_filename_unique(filename)
            
            response = self.session.get(svg_url, timeout=DEFAULT_TIMEOUT)
            response.raise_for_status()
            
            filepath = self.output_dir / filename
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"✅ Downloaded: {filename}")
            self.downloaded_files.append(filename)
            return True
            
        except Exception as e:
            print(f"❌ Error downloading {svg_url}: {e}")
            self.failed_downloads.append({
                'filename': filename or 'unknown',
                'url': svg_url,
                'error': str(e)
            })
            return False
    
    def _download_svg_content(self, svg_content: str, filename: str) -> bool:
        """Download SVG content as a file"""
        try:
            # Ensure filename has .svg extension
            if not filename.endswith('.svg'):
                filename += '.svg'
            
            # Make filename unique if it already exists
            filename = self._make_filename_unique(filename)
            
            filepath = self.output_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(svg_content)
            
            print(f"✅ Saved: {filename}")
            self.downloaded_files.append(filename)
            return True
            
        except Exception as e:
            print(f"❌ Error saving {filename}: {e}")
            self.failed_downloads.append({
                'filename': filename,
                'error': str(e)
            })
            return False
    
    def _get_filename_from_url(self, url: str) -> Optional[str]:
        """Extract filename from URL"""
        parsed = urlparse(url)
        path = parsed.path
        filename = os.path.basename(path)
        return filename if filename else None
    
    def _sanitize_filename(self, filename: str) -> str:
        """Sanitize filename by removing invalid characters"""
        # Remove or replace invalid filename characters
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        
        # Remove extra spaces and convert to lowercase
        filename = re.sub(r'\s+', '_', filename.strip())
        filename = filename.lower()
        
        # Remove file extension if present (we'll add .svg)
        if filename.endswith('.svg'):
            filename = filename[:-4]
        
        # Ensure filename is not empty
        if not filename:
            filename = 'unnamed'
        
        return filename
    
    def _make_filename_unique(self, filename: str) -> str:
        """Make filename unique by adding number if it exists"""
        base_name = filename[:-4] if filename.endswith('.svg') else filename
        extension = '.svg' if filename.endswith('.svg') else ''
        
        counter = 1
        new_filename = filename
        
        while (self.output_dir / new_filename).exists():
            new_filename = f"{base_name}_{counter}{extension}"
            counter += 1
        
        return new_filename
    
    def _save_summary(self, summary: Dict[str, Any]) -> None:
        """Save download summary to JSON file"""
        summary_file = self.output_dir / "download_summary.json"
        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        print(f"📋 Summary saved to: {summary_file}")
    
    def download_specific_svg(self, svg_url: str, filename: Optional[str] = None) -> bool:
        """Download a specific SVG from URL"""
        return self._download_svg_url(svg_url, filename)
    
    def get_download_stats(self) -> Dict[str, Any]:
        """Get current download statistics"""
        output_dir_str = str(self.output_dir.absolute()) if self.output_dir else str(self.base_output_dir.absolute())
        return {
            'downloaded_count': len(self.downloaded_files),
            'failed_count': len(self.failed_downloads),
            'output_directory': output_dir_str,
            'base_output_directory': str(self.base_output_dir.absolute()),
            'downloaded_files': self.downloaded_files,
            'failed_downloads': self.failed_downloads
        }
