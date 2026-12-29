"""Non-secret settings, read from environment variables.

Secrets (API keys, passwords) never live here. They come from a secret
store, which chapter 5 adds.
"""

import os
from dataclasses import dataclass
from typing import Literal

Environment = Literal["local", "staging", "production"]
_ALLOWED: tuple[Environment, ...] = ("local", "staging", "production")
_LOG_LEVELS: tuple[str, ...] = ("DEBUG", "INFO", "WARNING", "ERROR")


@dataclass(frozen=True)
class Settings:
    environment: Environment = "local"
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> "Settings":
        env = os.environ.get("BRIGHTBOX_ENV", "local")
        if env not in _ALLOWED:
            raise ValueError(f"BRIGHTBOX_ENV must be one of {_ALLOWED}, got {env!r}")
        level = os.environ.get("BRIGHTBOX_LOG_LEVEL", "INFO").upper()
        if level not in _LOG_LEVELS:
            raise ValueError(f"BRIGHTBOX_LOG_LEVEL must be one of {_LOG_LEVELS}, got {level!r}")
        return cls(environment=env, log_level=level)
