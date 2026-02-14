import requests

def web_search(query: str) -> str:
    url = "https://duckduckgo.com/?q=" + query
    return f"Search URL: {url}"
