import pytest
from pydantic import SecretStr

from uav.settings import Settings


def test_secret_defaults_are_secretstr(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv('OPENAI_API_KEY', raising=False)
    monkeypatch.delenv('LOGFIRE_TOKEN', raising=False)

    settings = Settings(_env_file=None)

    assert isinstance(settings.OPENAI_API_KEY, SecretStr)
    assert settings.OPENAI_API_KEY.get_secret_value() == ''
    assert settings.LOGFIRE_TOKEN.get_secret_value() == ''


def test_env_overrides_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('LOG_LEVEL', 'debug')

    assert Settings(_env_file=None).LOG_LEVEL == 'debug'
