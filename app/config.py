from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    GITHUB_TOKEN: str = "your_default_github_token_here"
    GITHUB_API_URL: str = "https://api.github.com"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
