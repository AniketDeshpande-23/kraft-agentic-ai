import requests
from bs4 import BeautifulSoup

def fetch_page(url: str) -> str:
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")
        return soup.get_text()[:5000]
    except Exception as e:
        return f"Error fetching page: {e}"
