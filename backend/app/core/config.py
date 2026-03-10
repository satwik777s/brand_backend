from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "BizForge AI"
    API_V1_STR: str = "/api/v1"
    
    # API Keys
    GROQ_API_KEY: str = ""
    GROQ_MODEL: str = "llama-3.1-8b-instant"
    STABILITY_API_KEY: str = ""
    HF_API_KEY: str = ""
    IBM_WATSONX_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
