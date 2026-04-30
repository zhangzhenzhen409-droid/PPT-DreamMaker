"""Optional AI integration for outline optimization."""

from __future__ import annotations

import os
from abc import ABC, abstractmethod


class TextProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str:
        ...


class AnthropicProvider(TextProvider):
    def __init__(self, api_key: str | None = None, model: str = "claude-sonnet-4-20250514"):
        self.api_key = api_key or os.getenv("DREAMMAKER_ANTHROPIC_API_KEY")
        self.model = model

    def generate(self, prompt: str) -> str:
        if not self.api_key:
            raise RuntimeError("Anthropic API key not configured. Set DREAMMAKER_ANTHROPIC_API_KEY.")
        try:
            import anthropic
            client = anthropic.Anthropic(api_key=self.api_key)
            response = client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[{"role": "user", "content": prompt}],
            )
            return response.content[0].text
        except ImportError:
            raise RuntimeError("anthropic package not installed. Run: pip install ppt-dreammaker[ai]")


class OpenAIProvider(TextProvider):
    def __init__(self, api_key: str | None = None, base_url: str | None = None,
                 model: str = "gpt-4o"):
        self.api_key = api_key or os.getenv("DREAMMAKER_OPENAI_API_KEY")
        self.base_url = base_url or os.getenv("DREAMMAKER_OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.model = model

    def generate(self, prompt: str) -> str:
        if not self.api_key:
            raise RuntimeError("OpenAI API key not configured. Set DREAMMAKER_OPENAI_API_KEY.")
        try:
            from openai import OpenAI
            client = OpenAI(api_key=self.api_key, base_url=self.base_url)
            response = client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4096,
            )
            return response.choices[0].message.content
        except ImportError:
            raise RuntimeError("openai package not installed. Run: pip install ppt-dreammaker[ai]")


def get_provider(provider_name: str | None = None) -> TextProvider | None:
    provider_name = provider_name or os.getenv("DREAMMAKER_AI_PROVIDER")
    if not provider_name:
        return None
    if provider_name == "anthropic":
        return AnthropicProvider()
    if provider_name == "openai":
        return OpenAIProvider()
    return None
