"""Non-secret settings, read from environment variables.

Secrets (API keys, passwords) never live here. They come from a secret
store, which chapter 5 adds.
"""

import os
from dataclasses import dataclass
from typing import Literal

Environment = Literal["local", "staging", "production"]
_ALLOWED: tuple[Environment, ...] = ("local", "staging", "production")


@dataclass(frozen=True)
class Settings:
    environment: Environment = "local"
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> "Settings":
        env = os.environ.get("BRIGHTBOX_ENV", "local")
        if env not in _ALLOWED:
            raise ValueError(f"BRIGHTBOX_ENV must be one of {_ALLOWED}, got {env!r}")
        return cls(environment=env, log_level=os.environ.get("BRIGHTBOX_LOG_LEVEL", "INFO"))
