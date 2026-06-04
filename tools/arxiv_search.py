import xml.etree.ElementTree as ET

import requests

from config.settings import get_settings

_NS = "http://www.w3.org/2005/Atom"
_API = "http://export.arxiv.org/api/query"


def search_arxiv(query: str, max_results: int | None = None) -> list[dict]:
    """Query arXiv. Returns list of paper dicts (title, authors, abstract, url, year, source)."""
    s = get_settings()
    n = max_results or s.max_arxiv_results
    try:
        resp = requests.get(
            _API,
            params={
                "search_query": f"all:{query}",
                "max_results": n,
                "sortBy": "relevance",
            },
            timeout=s.research_timeout,
        )
        resp.raise_for_status()
        root = ET.fromstring(resp.text)
        papers = []
        for entry in root.findall(f"{{{_NS}}}entry"):
            title = (entry.findtext(f"{{{_NS}}}title") or "").strip()
            abstract = (entry.findtext(f"{{{_NS}}}summary") or "").strip()
            url = (entry.findtext(f"{{{_NS}}}id") or "").strip()
            year = (entry.findtext(f"{{{_NS}}}published") or "")[:4]
            authors = [
                a.findtext(f"{{{_NS}}}name") or ""
                for a in entry.findall(f"{{{_NS}}}author")
            ][:3]
            if title:
                papers.append(
                    {
                        "title": title,
                        "authors": [a for a in authors if a],
                        "abstract": abstract[:500],
                        "url": url,
                        "year": year,
                        "source": "arxiv",
                        "citations": None,
                    }
                )
        return papers
    except Exception as exc:
        return [{"error": str(exc), "source": "arxiv"}]
