import argparse
from src.utils import setup_logging, load_env, get_pexels_api_key
from src.downloader import ImageDownloader


def parse_args():
    parser = argparse.ArgumentParser(description="Image downloader using Pexels API")
    parser.add_argument("--query", type=str, required=True, help="Search query (e.g. 'cats')")
    parser.add_argument("--count", type=int, default=30, help="Number of images to download")
    return parser.parse_args()


def main():
    setup_logging()
    load_env()

    args = parse_args()
    api_key = get_pexels_api_key()

    downloader = ImageDownloader(api_key=api_key)

    # Step 1: get URLs
    urls = downloader.search_images(args.query, args.count)

    # Step 2: download images
    downloader.download_images(urls, prefix=args.query.replace(" ", "_"))


if __name__ == "__main__":
    main()
