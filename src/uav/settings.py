from functools import cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

LogLevel = Literal['trace', 'debug', 'info', 'notice', 'warn', 'error', 'fatal']

# Project root .env, so settings load no matter which directory you run from.
ENV_FILE = Path(__file__).resolve().parents[2] / '.env'


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ENV_FILE, env_file_encoding='utf-8', extra='ignore')

    LOGFIRE_TOKEN:        SecretStr = Field(default=SecretStr(''))
    LOGFIRE_SERVICE_NAME: str       = Field(default='uav')
    LOGFIRE_ENVIRONMENT:  str       = Field(default='dev')
    LOG_LEVEL:            LogLevel  = Field(default='info')
    OPENAI_API_KEY:       SecretStr = Field(default=SecretStr(''))
    OPENAI_MODEL:         str       = Field(default='gpt-5.5')


@cache
def get_settings() -> Settings:
    return Settings()


Config = get_settings()
