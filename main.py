#!/usr/bin/env python3
"""
SVG Repo Parser - Download SVGs from svgrepo.com collections
"""

from svg_downloader import SVGrepoDownloader
import argparse
import sys


def main():
    """Main function with command line interface"""
    parser = argparse.ArgumentParser(
        description="Download SVGs from svgrepo.com collections",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py "https://www.svgrepo.com/collection/butterflies-3/"
  python main.py "https://www.svgrepo.com/collection/butterflies-3/" --output "my_svgs"
  python main.py "https://www.svgrepo.com/collection/butterflies-3/" --delay 2.0
        """
    )
    
    parser.add_argument(
        "url",
        help="URL of the svgrepo.com collection to download"
    )
    
    parser.add_argument(
        "--output", "-o",
        default="downloaded_svgs",
        help="Output directory for downloaded SVGs (default: downloaded_svgs)"
    )
    
    parser.add_argument(
        "--delay", "-d",
        type=float,
        default=1.0,
        help="Delay between downloads in seconds (default: 1.0)"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output"
    )
    
    args = parser.parse_args()
    
    # Validate URL
    if "svgrepo.com" not in args.url:
        print("❌ Error: URL must be from svgrepo.com")
        sys.exit(1)
    
    print("🎨 SVG Repo Parser")
    print("=" * 50)
    print(f"📁 Output directory: {args.output}")
    print(f"⏱️  Delay between downloads: {args.delay}s")
    print(f"🔗 Collection URL: {args.url}")
    print("=" * 50)
    
    try:
        # Create downloader instance
        downloader = SVGrepoDownloader(
            output_dir=args.output,
            delay=args.delay
        )
        
        # Download the collection
        summary = downloader.download_collection(args.url)
        
        if 'error' in summary:
            print(f"❌ Download failed: {summary['error']}")
            sys.exit(1)
        
        # Display results
        print("\n" + "=" * 50)
        print("📊 DOWNLOAD SUMMARY")
        print("=" * 50)
        print(f"✅ Successfully downloaded: {summary['successfully_downloaded']}")
        print(f"❌ Failed downloads: {summary['failed_downloads']}")
        print(f"📁 Output directory: {summary['output_directory']}")
        
        if summary['downloaded_files']:
            print(f"\n📋 Downloaded files:")
            for filename in summary['downloaded_files']:
                print(f"  • {filename}")
        
        if summary['failed_downloads']:
            print(f"\n⚠️  Failed downloads:")
            for failed in summary['failed_downloads']:
                print(f"  • {failed.get('filename', 'unknown')}: {failed.get('error', 'Unknown error')}")
        
        print(f"\n🎉 Download completed! Check {summary['output_directory']} for your SVGs.")
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Download interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
