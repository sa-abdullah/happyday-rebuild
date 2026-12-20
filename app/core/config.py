from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings): 
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8", 
        extra="ignore"
    )
    
    app_name: str = "Happyday Rebuild"
    JWT_SECRET_KEY: str 
    JWT_ALGORITHM: str = "SHA256"


    


settings = Settings(); 
