import requests

def web_search(query: str) -> str:
    url = f"https://duckduckgo.com/?q={query}"
    return f"Search results page: {url}"
