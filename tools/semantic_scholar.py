import requests

from config.settings import get_settings

_API = "https://api.semanticscholar.org/graph/v1/paper/search"
_FIELDS = "title,abstract,authors,year,citationCount,url"


def search_semantic_scholar(query: str, max_results: int | None = None) -> list[dict]:
    """Query Semantic Scholar (free, no key). Returns list of paper dicts."""
    s = get_settings()
    n = max_results or s.max_s2_results
    try:
        resp = requests.get(
            _API,
            params={"query": query, "fields": _FIELDS, "limit": n},
            timeout=s.research_timeout,
        )
        resp.raise_for_status()
        data = resp.json()
        papers = []
        for p in data.get("data", []):
            authors = [a.get("name", "") for a in p.get("authors", [])][:3]
            title = p.get("title") or ""
            if title:
                papers.append(
                    {
                        "title": title,
                        "authors": authors,
                        "abstract": (p.get("abstract") or "")[:500],
                        "url": p.get("url") or "",
                        "year": str(p.get("year") or ""),
                        "citations": p.get("citationCount", 0),
                        "source": "semantic_scholar",
                    }
                )
        return papers
    except Exception as exc:
        return [{"error": str(exc), "source": "semantic_scholar"}]
