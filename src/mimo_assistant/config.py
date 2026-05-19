"""Configuration management for MiMo Code Assistant."""

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml


DEFAULT_CONFIG_PATH = Path.home() / ".mimo" / "config.yaml"
DEFAULT_BASE_URL = "https://api.xiaomimimo.com/v1"
DEFAULT_MODEL = "MiMo-Reasoning-V2.5"


@dataclass
class Config:
    """Application configuration."""

    api_key: str = ""
    model: str = DEFAULT_MODEL
    base_url: str = DEFAULT_BASE_URL
    temperature: float = 0.7
    max_tokens: int = 4096
    timeout: int = 60

    @classmethod
    def load(cls) -> "Config":
        """Load configuration from environment and config file."""
        config = cls()

        # Load from config file
        if DEFAULT_CONFIG_PATH.exists():
            with open(DEFAULT_CONFIG_PATH) as f:
                data = yaml.safe_load(f) or {}
            config.api_key = data.get("api_key", config.api_key)
            config.model = data.get("model", config.model)
            config.base_url = data.get("base_url", config.base_url)
            config.temperature = data.get("temperature", config.temperature)
            config.max_tokens = data.get("max_tokens", config.max_tokens)
            config.timeout = data.get("timeout", config.timeout)

        # Environment overrides
        config.api_key = os.environ.get("MIMO_API_KEY", config.api_key)
        config.model = os.environ.get("MIMO_MODEL", config.model)
        config.base_url = os.environ.get("MIMO_BASE_URL", config.base_url)

        return config

    def validate(self) -> None:
        """Validate that required configuration is present."""
        if not self.api_key:
            raise ValueError(
                "MiMo API key not configured. "
                "Set MIMO_API_KEY environment variable or add api_key to ~/.mimo/config.yaml"
            )
