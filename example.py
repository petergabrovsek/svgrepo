#!/usr/bin/env python3
"""
Example usage of the SVG Repo Parser
"""

from svg_downloader import SVGrepoDownloader
import time


def example_basic_usage():
    """Basic usage example"""
    print("🎨 Basic Usage Example")
    print("=" * 40)
    
    # Create downloader instance
    downloader = SVGrepoDownloader(output_dir="example_downloads")
    
    # Download a collection
    collection_url = "https://www.svgrepo.com/collection/butterflies-3/"
    summary = downloader.download_collection(collection_url)
    
    print(f"\nDownload Summary:")
    print(f"Total found: {summary.get('total_found', 0)}")
    print(f"Successfully downloaded: {summary.get('successfully_downloaded', 0)}")
    print(f"Failed: {summary.get('failed_downloads', 0)}")


def example_custom_settings():
    """Example with custom settings"""
    print("\n🎨 Custom Settings Example")
    print("=" * 40)
    
    # Create downloader with custom settings
    downloader = SVGrepoDownloader(
        output_dir="custom_downloads",
        delay=2.0  # 2 second delay between downloads
    )
    
    # Download a specific SVG
    svg_url = "https://www.svgrepo.com/show/12345/example.svg"
    success = downloader.download_specific_svg(svg_url, "my_custom_name.svg")
    
    if success:
        print("✅ Specific SVG downloaded successfully!")
    else:
        print("❌ Failed to download specific SVG")


def example_batch_download():
    """Example of downloading multiple collections"""
    print("\n🎨 Batch Download Example")
    print("=" * 40)
    
    collections = [
        "https://www.svgrepo.com/collection/butterflies-3/",
        "https://www.svgrepo.com/collection/flowers-2/",
        "https://www.svgrepo.com/collection/animals-1/"
    ]
    
    downloader = SVGrepoDownloader(output_dir="batch_downloads")
    
    for i, collection_url in enumerate(collections, 1):
        print(f"\n📥 Downloading collection {i}/{len(collections)}")
        print(f"URL: {collection_url}")
        
        try:
            summary = downloader.download_collection(collection_url)
            print(f"✅ Downloaded {summary.get('successfully_downloaded', 0)} SVGs")
            
            # Wait between collections to be respectful
            if i < len(collections):
                print("⏳ Waiting 5 seconds before next collection...")
                time.sleep(5)
                
        except Exception as e:
            print(f"❌ Error downloading collection: {e}")


def example_get_stats():
    """Example of getting download statistics"""
    print("\n🎨 Statistics Example")
    print("=" * 40)
    
    downloader = SVGrepoDownloader()
    
    # Download something first
    collection_url = "https://www.svgrepo.com/collection/butterflies-3/"
    downloader.download_collection(collection_url)
    
    # Get statistics
    stats = downloader.get_download_stats()
    
    print("Download Statistics:")
    print(f"Downloaded count: {stats['downloaded_count']}")
    print(f"Failed count: {stats['failed_count']}")
    print(f"Output directory: {stats['output_directory']}")
    
    if stats['downloaded_files']:
        print("\nDownloaded files:")
        for filename in stats['downloaded_files']:
            print(f"  • {filename}")


if __name__ == "__main__":
    print("🎨 SVG Repo Parser - Examples")
    print("=" * 50)
    
    try:
        # Run examples
        example_basic_usage()
        example_custom_settings()
        example_batch_download()
        example_get_stats()
        
        print("\n🎉 All examples completed!")
        
    except KeyboardInterrupt:
        print("\n\n⏹️ Examples interrupted by user")
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
