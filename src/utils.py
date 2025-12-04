import logging
import os
from dotenv import load_dotenv

def setup_logging(log_file: str = "app.log") -> None:
    """
    Set up logging for both console and file output.
    """
    os.makedirs(os.path.dirname(log_file) or ".", exist_ok=True)
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s — %(levelname)s — %(name)s — %(message)s",
    )
    # Also print logs to console
    logging.getLogger().addHandler(logging.StreamHandler())


def load_env() -> None:
    """
    Load environment variables from .env file.
    """
    load_dotenv()
    logging.info(".env file loaded.")


def get_pexels_api_key() -> str:
    """
    Read PEXELS_API_KEY from environment.
    """
    api_key = os.getenv("PEXELS_API_KEY")
    if not api_key:
        raise ValueError("PEXELS_API_KEY not found. Please set it in your .env file.")
    return api_key
