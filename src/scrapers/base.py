import requests
import os

class BaseScraper:
    def __init__(self, provider_name):
        self.provider_name = provider_name
        self.raw_dir = f"data/raw/{provider_name}"
        os.makedirs(self.raw_dir, exist_ok=True)
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'WellDataProject/1.0'})

    def save_file(self, content, filename):
        path = os.path.join(self.raw_dir, filename)
        with open(path, 'wb') as f:
            f.write(content)
        print(f"Saved {filename} to {self.raw_dir}")