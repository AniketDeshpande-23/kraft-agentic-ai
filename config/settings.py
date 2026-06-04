from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    # Perplexity — live web search LLM (researcher agent)
    perplexity_api_key: str = ""
    perplexity_model: str = "llama-3.1-sonar-small-128k-online"

    # OpenRouter — free reasoning LLM (planner/analyst/writer/critic)
    openrouter_api_key: str = ""
    openrouter_model: str = "meta-llama/llama-3.1-8b-instruct:free"
    openrouter_site_url: str = "https://kraft-ai.local"
    openrouter_site_name: str = "KRAFT 2.0"

    # Ollama — local fallback when no API keys are set
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5:7b"

    # Research config
    max_arxiv_results: int = 8
    max_s2_results: int = 8
    research_timeout: int = 30

    # App
    app_title: str = "KRAFT 2.0 — AI Thesis Assistant"


@lru_cache
def get_settings() -> Settings:
    return Settings()
