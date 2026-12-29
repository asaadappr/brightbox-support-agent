import pytest

from brightbox.settings import Settings


def test_defaults_to_local(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BRIGHTBOX_ENV", raising=False)
    assert Settings.from_env().environment == "local"


def test_rejects_unknown_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BRIGHTBOX_ENV", "prod")  # typo for "production"
    with pytest.raises(ValueError, match="must be one of"):
        Settings.from_env()
