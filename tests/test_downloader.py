from src.downloader import ImageDownloader

def test_downloader_init():
    downloader = ImageDownloader(api_key="dummy_key")
    assert downloader.output_dir == "data/raw"
