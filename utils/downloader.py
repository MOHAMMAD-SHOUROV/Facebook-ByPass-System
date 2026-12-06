import requests
import os

class Downloader:
    """
    Simple file downloader (not used in demo but kept for completeness).
    """

    @staticmethod
    def download(url: str, dest: str):
        r = requests.get(url, stream=True)
        r.raise_for_status()
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
