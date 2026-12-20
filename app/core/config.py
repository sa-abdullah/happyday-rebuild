from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings): 
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8", 
        extra="ignore"
    )
    
    PROJECT_NAME: str = "Happyday Rebuild"
    JWT_SECRET_KEY: str 
    JWT_ALGORITHM: str = "SHA256"
    DATABASE_URL: str 


    


settings = Settings(); 
