from anthropic import Anthropic
from anthropic.types import Message, MessageParam, ToolParam
from functools import lru_cache

from ..config import get_settings


class AnthropicClient:
    def __init__(self, api_key: str):
        self._client = Anthropic(api_key=api_key)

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
def _get_anthropic_client_singleton() -> AnthropicClient:
    return AnthropicClient(get_settings().anthropic_api_key)


def get_anthropic_client() -> AnthropicClient:
    return _get_anthropic_client_singleton()
