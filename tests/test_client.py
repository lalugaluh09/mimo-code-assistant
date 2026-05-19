"""Tests for MiMo API client."""

import pytest
import httpx
import respx

from mimo_assistant.client import MiMoClient
from mimo_assistant.config import Config


@pytest.fixture
def config():
    return Config(
        api_key="test-key",
        base_url="https://api.test.com/v1",
        model="test-model",
    )


@respx.mock
@pytest.mark.asyncio
async def test_chat_completion(config):
    """Test basic chat completion."""
    respx.post("https://api.test.com/v1/chat/completions").mock(
        return_value=httpx.Response(200, json={
            "choices": [{"message": {"content": "Hello, world!"}}]
        })
    )

    async with MiMoClient(config) as client:
        result = await client.chat(
            messages=[{"role": "user", "content": "Say hello"}]
        )

    assert result == "Hello, world!"


@respx.mock
@pytest.mark.asyncio
async def test_chat_with_custom_params(config):
    """Test chat with custom parameters."""
    respx.post("https://api.test.com/v1/chat/completions").mock(
        return_value=httpx.Response(200, json={
            "choices": [{"message": {"content": "result"}}]
        })
    )

    async with MiMoClient(config) as client:
        result = await client.chat(
            messages=[{"role": "user", "content": "test"}],
            model="custom-model",
            temperature=0.1,
            max_tokens=100,
        )

    assert result == "result"
    request = respx.calls[0].request
    import json
    body = json.loads(request.content)
    assert body["model"] == "custom-model"
    assert body["temperature"] == 0.1
    assert body["max_tokens"] == 100
