import requests
from fake_useragent import UserAgent

class SessionManager:
    def __init__(self):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.update_headers()

    def update_headers(self):
        self.session.headers.update({
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
        })

    def get_cookies(self, url):
        try:
            response = self.session.get(url)
            return self.session.cookies
        except Exception as e:
            print(f"[-] Error getting cookies: {e}")
            return None
