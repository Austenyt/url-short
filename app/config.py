from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    host: str
    port: int
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')


class DBSettings(BaseSettings):
    pg_dsn: str
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')


settings = Settings()
dbsettings = DBSettings()
