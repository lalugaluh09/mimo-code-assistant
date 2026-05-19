"""Tests for configuration module."""

import os
from unittest.mock import patch

import pytest

from mimo_assistant.config import Config, DEFAULT_MODEL, DEFAULT_BASE_URL


def test_config_defaults():
    """Test default configuration values."""
    with patch.dict(os.environ, {}, clear=True):
        config = Config()
    assert config.model == DEFAULT_MODEL
    assert config.base_url == DEFAULT_BASE_URL
    assert config.temperature == 0.7
    assert config.max_tokens == 4096


def test_config_from_env():
    """Test configuration from environment variables."""
    env = {
        "MIMO_API_KEY": "test-key-123",
        "MIMO_MODEL": "MiMo-V2.5",
        "MIMO_BASE_URL": "https://custom.api.com/v1",
    }
    with patch.dict(os.environ, env, clear=True):
        config = Config.load()
    assert config.api_key == "test-key-123"
    assert config.model == "MiMo-V2.5"
    assert config.base_url == "https://custom.api.com/v1"


def test_config_validate_missing_key():
    """Test validation fails without API key."""
    config = Config(api_key="")
    with pytest.raises(ValueError, match="API key not configured"):
        config.validate()


def test_config_validate_success():
    """Test validation passes with API key."""
    config = Config(api_key="valid-key")
    config.validate()  # Should not raise
