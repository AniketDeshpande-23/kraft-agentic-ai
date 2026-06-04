"""
LLM routing for KRAFT 2.0.

research LLM  → Perplexity (live web search + citations)
reasoning LLM → OpenRouter free model (planning, analysis, writing, critique)
fallback       → Ollama (local, no API key needed)
"""
from langchain_openai import ChatOpenAI
from config.settings import get_settings


def get_research_llm() -> ChatOpenAI:
    """Perplexity sonar — real-time web retrieval. Falls back to reasoning LLM."""
    s = get_settings()
    if s.perplexity_api_key:
        return ChatOpenAI(
            base_url="https://api.perplexity.ai",
            api_key=s.perplexity_api_key,
            model=s.perplexity_model,
            temperature=0.1,
        )
    return get_reasoning_llm()


def get_reasoning_llm() -> ChatOpenAI:
    """OpenRouter free model — planner / analyst / writer / critic. Falls back to Ollama."""
    s = get_settings()
    if s.openrouter_api_key:
        return ChatOpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=s.openrouter_api_key,
            model=s.openrouter_model,
            temperature=0.2,
            default_headers={
                "HTTP-Referer": s.openrouter_site_url,
                "X-Title": s.openrouter_site_name,
            },
        )
    # Ollama local fallback
    return ChatOpenAI(
        base_url=f"{s.ollama_base_url}/v1",
        api_key="ollama",
        model=s.ollama_model,
        temperature=0.2,
    )
