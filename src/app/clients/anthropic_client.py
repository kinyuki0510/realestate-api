from anthropic import Anthropic
from anthropic.types import Message, MessageParam, ToolParam
from functools import lru_cache

from ..config import Settings, get_settings
from fastapi import Depends


class AnthropicClient:
    def __init__(self, settings: Settings):
        self._client = Anthropic(api_key=settings.anthropic_api_key)

    def send(
        self,
        messages: list[MessageParam],
        tools: list[ToolParam],
        system: str = "",
    ) -> Message:

        return self._client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            system=system,
            messages=messages,
            tools=tools,
        )


@lru_cache
def _get_anthropic_client_singleton(settings: Settings) -> AnthropicClient:
    return AnthropicClient(settings)


def get_anthropic_client(settings: Settings = Depends(get_settings)) -> AnthropicClient:
    return _get_anthropic_client_singleton(settings)
