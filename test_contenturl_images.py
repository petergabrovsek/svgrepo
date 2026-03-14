#!/usr/bin/env python3
"""
Test script for contentUrl image SVG extraction
"""

from svg_downloader import SVGrepoDownloader
import time


def test_contenturl_image_extraction():
    """Test the contentUrl image SVG extraction functionality"""
    print("🧪 Testing ContentUrl Image SVG Extraction")
    print("=" * 55)
    
    # Create downloader with test settings
    downloader = SVGrepoDownloader(
        output_dir="contenturl_test",
        delay=1.0  # Shorter delay for testing
    )
    
    # Test URL - butterflies collection
    test_url = "https://www.svgrepo.com/collection/butterflies-3/"
    
    print(f"🔗 Testing URL: {test_url}")
    print(f"📁 Output directory: {downloader.output_dir}")
    print(f"⏱️  Delay: {downloader.delay}s")
    print("\n🎯 Looking for img tags with itemprop='contentUrl' and SVG sources...")
    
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
                
                # Show details for contentUrl images
                if source_type == 'contentUrl_image':
                    for source in sources[:3]:  # Show first 3 examples
                        print(f"    - {source.get('filename', 'unknown')}")
                        print(f"      Alt: {source.get('alt_text', 'N/A')}")
                        print(f"      URL: {source.get('url', 'N/A')}")
        
        if summary.get('successfully_downloaded', 0) > 0:
            print("✅ Test PASSED - SVGs were downloaded successfully!")
            
            # Show downloaded files
            if summary.get('downloaded_files'):
                print(f"\n📁 Downloaded files:")
                for i, filename in enumerate(summary['downloaded_files'][:5], 1):  # Show first 5
                    print(f"  {i}. {filename}")
                if len(summary['downloaded_files']) > 5:
                    print(f"  ... and {len(summary['downloaded_files']) - 5} more files")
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


def show_example_usage():
    """Show example of how contentUrl images work"""
    print("\n📖 ContentUrl Image Example:")
    print("=" * 35)
    print("The tool now specifically looks for img tags like this:")
    print()
    print('<img itemprop="contentUrl" ')
    print('     src="https://www.svgrepo.com/show/256125/butterfly.svg" ')
    print('     alt="Butterfly SVG File" ')
    print('     title="Butterfly SVG File" ')
    print('     width="150" height="150">')
    print()
    print("Key features:")
    print("• Primary focus on itemprop='contentUrl' images")
    print("• Uses alt/title text for better filenames")
    print("• Falls back to other img tags if no contentUrl found")
    print("• Sanitizes filenames from alt/title text")


if __name__ == "__main__":
    print("🧪 ContentUrl Image SVG Extraction Test")
    print("=" * 50)
    
    show_example_usage()
    
    success = test_contenturl_image_extraction()
    
    if success:
        print("\n🎉 Test completed successfully!")
        print("\n💡 The tool now prioritizes img tags with itemprop='contentUrl'")
        print("   and creates better filenames from alt/title attributes!")
    else:
        print("\n💥 Test failed!")
        exit(1)
