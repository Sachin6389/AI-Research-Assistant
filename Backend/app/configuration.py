from functools import lru_cache
from pydantic_settings import BaseSettings ,  SettingsConfigDict

class settings(BaseSettings):
    groq_api_key:str
    tavily_api_key:str

    app_name:str = "AI Research Assistant"
    debug:bool= False
    model_name:str = "llama-3.3-70b-versatile"
    CORS_ORIGINS: str = (
            "http://localhost:5173,"
            "http://127.0.0.1:5173"
        )
    model_config= SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"

    )
    @property
    def cors_list(self):
            return [
                origin.strip()
                for origin in self.CORS_ORIGINS.split(",")
                if origin.strip()
            ]


@lru_cache
def get_settings()->settings:
    return settings()

settings=get_settings()