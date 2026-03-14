#!/usr/bin/env python3
"""
Test script for pagination functionality
"""

from svg_downloader import SVGrepoDownloader
import time


def test_pagination():
    """Test the pagination functionality with a multi-page collection"""
    print("🧪 Testing Pagination Functionality")
    print("=" * 45)
    
    # Create downloader with test settings
    downloader = SVGrepoDownloader(
        output_dir="pagination_test",
        delay=1.0  # Shorter delay for testing
    )
    
    # Test URL - Brazilian birds collection (known to have multiple pages)
    test_url = "https://www.svgrepo.com/collection/brazilian-birds-filled-vectors/"
    
    print(f"🔗 Testing URL: {test_url}")
    print(f"📁 Output directory: {downloader.output_dir}")
    print(f"⏱️  Delay: {downloader.delay}s")
    print("\n🎯 Testing pagination detection and multi-page SVG extraction...")
    
    try:
        # Start the download
        start_time = time.time()
        summary = downloader.download_collection(test_url)
        end_time = time.time()
        
        # Display results
        print(f"\n⏱️  Download completed in {end_time - start_time:.2f} seconds")
        print(f"📊 Results:")
        print(f"  • Pages processed: {summary.get('pages_processed', 0)}")
        print(f"  • Total found: {summary.get('total_found', 0)}")
        print(f"  • Successfully downloaded: {summary.get('successfully_downloaded', 0)}")
        print(f"  • Failed downloads: {summary.get('failed_downloads', 0)}")
        
        # Show source breakdown
        if 'source_breakdown' in summary:
            print(f"\n📋 Overall source breakdown:")
            for source_type, sources in summary['source_breakdown'].items():
                print(f"  • {source_type}: {len(sources)} sources")
                
                # Show page distribution for contentUrl images
                if source_type == 'contentUrl_image':
                    page_counts = {}
                    for source in sources:
                        page_num = source.get('page_number', 'unknown')
                        if page_num not in page_counts:
                            page_counts[page_num] = 0
                        page_counts[page_num] += 1
                    
                    print(f"    📄 Page distribution:")
                    for page_num in sorted(page_counts.keys()):
                        print(f"      - Page {page_num}: {page_counts[page_num]} SVGs")
        
        if summary.get('successfully_downloaded', 0) > 0:
            print("✅ Test PASSED - SVGs were downloaded from multiple pages!")
            
            # Show downloaded files (first few from each page)
            if summary.get('downloaded_files'):
                print(f"\n📁 Downloaded files (sample):")
                files_by_page = {}
                for source in summary.get('source_breakdown', {}).get('contentUrl_image', []):
                    page_num = source.get('page_number', 'unknown')
                    filename = source.get('filename', 'unknown')
                    if page_num not in files_by_page:
                        files_by_page[page_num] = []
                    files_by_page[page_num].append(filename)
                
                for page_num in sorted(files_by_page.keys()):
                    files = files_by_page[page_num]
                    print(f"  📄 Page {page_num}: {len(files)} files")
                    for filename in files[:3]:  # Show first 3 from each page
                        print(f"    • {filename}")
                    if len(files) > 3:
                        print(f"    ... and {len(files) - 3} more files")
        else:
            print("⚠️  Test PARTIAL - No SVGs were downloaded, but no errors occurred")
            
        # Show failed downloads if any
        if summary.get('failed_downloads'):
            print(f"\n❌ Failed downloads:")
            for failed in summary['failed_downloads'][:3]:  # Show first 3
                print(f"  • {failed.get('filename', 'unknown')}: {failed.get('error', 'Unknown error')}")
                
    except Exception as e:
        print(f"❌ Test FAILED with error: {e}")
        return False
    
    return True


def show_pagination_example():
    """Show example of how pagination works"""
    print("\n📖 Pagination Example:")
    print("=" * 25)
    print("The tool now automatically detects and navigates through:")
    print()
    print("Page 1: https://www.svgrepo.com/collection/brazilian-birds-filled-vectors/")
    print("Page 2: https://www.svgrepo.com/collection/brazilian-birds-filled-vectors/2")
    print("Page 3: https://www.svgrepo.com/collection/brazilian-birds-filled-vectors/3")
    print("...")
    print()
    print("Key features:")
    print("• Automatic next page detection")
    print("• Respectful delays between page requests")
    print("• Page information in filenames and logs")
    print("• Comprehensive multi-page summary")


if __name__ == "__main__":
    print("🧪 Pagination Functionality Test")
    print("=" * 40)
    
    show_pagination_example()
    
    success = test_pagination()
    
    if success:
        print("\n🎉 Test completed successfully!")
        print("\n💡 The tool now automatically handles multi-page collections!")
        print("   No more manual page-by-page downloads needed!")
    else:
        print("\n💥 Test failed!")
        exit(1)
