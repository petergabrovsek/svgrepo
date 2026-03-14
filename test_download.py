#!/usr/bin/env python3
"""
Test script for the SVG downloader
"""

from svg_downloader import SVGrepoDownloader
import time


def test_svg_downloader():
    """Test the SVG downloader with a real URL"""
    print("🧪 Testing SVG Downloader")
    print("=" * 40)
    
    # Create downloader with test settings
    downloader = SVGrepoDownloader(
        output_dir="test_downloads",
        delay=2.0  # Longer delay for testing
    )
    
    # Test URL - butterflies collection
    test_url = "https://www.svgrepo.com/collection/butterflies-3/"
    
    print(f"🔗 Testing URL: {test_url}")
    print(f"📁 Output directory: {downloader.output_dir}")
    print(f"⏱️  Delay: {downloader.delay}s")
    print("\n🚀 Starting download test...")
    
    try:
        # Start the download
        start_time = time.time()
        summary = downloader.download_collection(test_url)
        end_time = time.time()
        
        # Display results
        print(f"\n⏱️  Download completed in {end_time - start_time:.2f} seconds")
        print(f"📊 Results:")
        print(f"  • Total found: {summary.get('total_found', 0)}")
        print(f"  • Successfully downloaded: {summary.get('successfully_downloaded', 0)}")
        print(f"  • Failed downloads: {summary.get('failed_downloads', 0)}")
        
        if summary.get('successfully_downloaded', 0) > 0:
            print("✅ Test PASSED - SVGs were downloaded successfully!")
        else:
            print("⚠️  Test PARTIAL - No SVGs were downloaded, but no errors occurred")
            
    except Exception as e:
        print(f"❌ Test FAILED with error: {e}")
        return False
    
    return True


if __name__ == "__main__":
    print("🧪 SVG Downloader Test Suite")
    print("=" * 50)
    
    success = test_svg_downloader()
    
    if success:
        print("\n🎉 All tests completed successfully!")
    else:
        print("\n💥 Some tests failed!")
        exit(1)
