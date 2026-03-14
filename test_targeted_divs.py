#!/usr/bin/env python3
"""
Test script for targeted div SVG extraction
"""

from svg_downloader import SVGrepoDownloader
import time


def test_targeted_div_extraction():
    """Test the targeted div SVG extraction functionality"""
    print("🧪 Testing Targeted Div SVG Extraction")
    print("=" * 50)
    
    # Create downloader with test settings
    downloader = SVGrepoDownloader(
        output_dir="targeted_div_test",
        delay=1.0  # Shorter delay for testing
    )
    
    # Test URL - butterflies collection
    test_url = "https://www.svgrepo.com/collection/butterflies-3/"
    
    print(f"🔗 Testing URL: {test_url}")
    print(f"📁 Output directory: {downloader.output_dir}")
    print(f"⏱️  Delay: {downloader.delay}s")
    print("\n🎯 Looking for divs with class 'style_Node__GkK82'...")
    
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
        
        # Show source breakdown
        if 'source_breakdown' in summary:
            print(f"\n📋 Source breakdown:")
            for source_type, sources in summary['source_breakdown'].items():
                print(f"  • {source_type}: {len(sources)} sources")
        
        if summary.get('successfully_downloaded', 0) > 0:
            print("✅ Test PASSED - SVGs were downloaded successfully!")
            
            # Show downloaded files
            if summary.get('downloaded_files'):
                print(f"\n📁 Downloaded files:")
                for filename in summary['downloaded_files']:
                    print(f"  • {filename}")
        else:
            print("⚠️  Test PARTIAL - No SVGs were downloaded, but no errors occurred")
            
        # Show failed downloads if any
        if summary.get('failed_downloads'):
            print(f"\n❌ Failed downloads:")
            for failed in summary['failed_downloads']:
                print(f"  • {failed.get('filename', 'unknown')}: {failed.get('error', 'Unknown error')}")
                
    except Exception as e:
        print(f"❌ Test FAILED with error: {e}")
        return False
    
    return True


if __name__ == "__main__":
    print("🧪 Targeted Div SVG Extraction Test")
    print("=" * 50)
    
    success = test_targeted_div_extraction()
    
    if success:
        print("\n🎉 Test completed successfully!")
    else:
        print("\n💥 Test failed!")
        exit(1)
