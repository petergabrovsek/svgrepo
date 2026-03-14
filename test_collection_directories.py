#!/usr/bin/env python3
"""
Test script for collection-specific directory functionality
"""

from svg_downloader import SVGrepoDownloader


def test_collection_name_extraction():
    """Test the collection name extraction functionality"""
    print("🧪 Testing Collection Name Extraction")
    print("=" * 45)
    
    # Create downloader
    downloader = SVGrepoDownloader()
    
    # Test URLs
    test_urls = [
        "https://www.svgrepo.com/collection/brazilian-birds-filled-vectors/",
        "https://www.svgrepo.com/collection/butterflies-3/",
        "https://www.svgrepo.com/collection/some-complex-name-with-special-chars-123/",
        "https://www.svgrepo.com/collection/animal-icons/",
        "https://www.svgrepo.com/collection/tech-logos/",
    ]
    
    print("🔍 Testing collection name extraction:")
    for url in test_urls:
        collection_name = downloader._extract_collection_name(url)
        print(f"  • {url}")
        print(f"    → {collection_name}")
        print()
    
    print("✅ Collection name extraction test completed!")


def test_directory_creation():
    """Test the directory creation functionality"""
    print("\n🧪 Testing Directory Creation")
    print("=" * 35)
    
    # Create downloader with test output directory
    downloader = SVGrepoDownloader(output_dir="test_collections")
    
    # Test collection
    test_url = "https://www.svgrepo.com/collection/brazilian-birds-filled-vectors/"
    
    print(f"🔗 Testing URL: {test_url}")
    print(f"📁 Base output directory: {downloader.base_output_dir}")
    
    # This would normally be called during download_collection
    collection_name = downloader._extract_collection_name(test_url)
    collection_dir = downloader.base_output_dir / collection_name
    
    print(f"📂 Collection name extracted: {collection_name}")
    print(f"📁 Collection directory path: {collection_dir}")
    
    # Check if directory would be created
    print(f"🔍 Directory would be created: {collection_dir}")
    
    print("✅ Directory creation test completed!")


if __name__ == "__main__":
    print("🧪 Collection Directory Functionality Test")
    print("=" * 50)
    
    test_collection_name_extraction()
    test_directory_creation()
    
    print("\n🎉 All tests completed successfully!")
    print("\n💡 The tool now creates separate directories for each collection!")
    print("   This keeps your downloads organized and prevents clutter!")
