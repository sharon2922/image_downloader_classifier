import os
import logging
from typing import List
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

PEXELS_SEARCH_URL = "https://api.pexels.com/v1/search"


class ImageDownloader:
    def __init__(self, api_key: str, output_dir: str = "data/raw"):
        self.api_key = api_key
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        self.logger = logging.getLogger(self.__class__.__name__)
        self.logger.info(f"ImageDownloader initialized. Output directory: {self.output_dir}")

    def _get_headers(self) -> dict:
        return {"Authorization": self.api_key}

    def search_images(self, query: str, count: int) -> List[str]:
        """
        Search Pexels for images and return a list of image URLs.

        :param query: search keyword, e.g. "cats"
        :param count: desired number of images
        """
        self.logger.info(f"Searching Pexels for query='{query}', count={count}")
        per_page = 30  # Pexels allows up to 80, keeping it moderate
        page = 1
        urls: List[str] = []

        while len(urls) < count:
            params = {
                "query": query,
                "per_page": min(per_page, count - len(urls)),
                "page": page,
            }
            try:
                response = requests.get(
                    PEXELS_SEARCH_URL,
                    headers=self._get_headers(),
                    params=params,
                    timeout=10,
                )
                response.raise_for_status()
            except requests.RequestException as e:
                self.logger.error(f"Error while calling Pexels API: {e}")
                break

            data = response.json()
            photos = data.get("photos", [])
            if not photos:
                self.logger.warning("No more photos returned by API.")
                break

            for photo in photos:
                src = photo.get("src", {})
                # 'large' size is good balance between quality and size
                url = src.get("large") or src.get("medium") or src.get("original")
                if url:
                    urls.append(url)
                    if len(urls) >= count:
                        break

            self.logger.info(f"Collected {len(urls)} image URLs so far.")
            page += 1

        self.logger.info(f"Total image URLs collected: {len(urls)}")
        return urls

    def _download_single(self, url: str, filename: str) -> None:
        """
        Download a single image from URL to filename.
        """
        try:
            resp = requests.get(url, timeout=15)
            resp.raise_for_status()
            with open(filename, "wb") as f:
                f.write(resp.content)
            self.logger.info(f"Downloaded: {filename}")
        except requests.RequestException as e:
            self.logger.error(f"Failed to download {url}: {e}")

    def download_images(self, urls: List[str], prefix: str = "img", max_workers: int = 8) -> None:
        """
        Download multiple images using multithreading.

        :param urls: list of image URLs
        :param prefix: filename prefix, e.g. 'cats'
        :param max_workers: number of threads
        """
        if not urls:
            self.logger.warning("No URLs provided to download_images.")
            return

        self.logger.info(f"Starting download of {len(urls)} images with {max_workers} workers.")

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = []
            for idx, url in enumerate(urls, start=1):
                filename = os.path.join(self.output_dir, f"{prefix}_{idx}.jpg")
                futures.append(executor.submit(self._download_single, url, filename))

            # wait + log progress
            for future in as_completed(futures):
                # result is None, but this will re-raise any exception thrown inside _download_single
                future.result()

        self.logger.info("All downloads completed (or attempted).")
