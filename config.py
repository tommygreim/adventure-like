import json
import os
from typing import Optional


class Config:
    """Manages application configuration."""

    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.api_key: str = ""
        self.model: str = "openai/gpt-3.5-turbo"
        self.load()

    def load(self):
        """Load configuration from file."""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    data = json.load(f)
                    self.api_key = data.get("api_key", "")
                    self.model = data.get("model", "openai/gpt-3.5-turbo")
            except (json.JSONDecodeError, IOError):
                pass

    def save(self):
        """Save configuration to file."""
        data = {
            "api_key": self.api_key,
            "model": self.model
        }
        with open(self.config_file, 'w') as f:
            json.dump(data, f, indent=2)

    def set_api_key(self, api_key: str):
        """Set the OpenRouter API key."""
        self.api_key = api_key
        self.save()

    def set_model(self, model: str):
        """Set the OpenRouter model."""
        self.model = model
        self.save()

    def is_configured(self) -> bool:
        """Check if the configuration is complete."""
        return bool(self.api_key)
