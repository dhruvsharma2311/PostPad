# this config.py is to validate the type of environment variables 
# as when we try to get anything from .env it gives in string format
# but for ACCESS_TIME which needs to be in INT we need to change it
# thus we use a special class of pydantic to validate this

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Field names must perfectly match your .env keys (case-insensitive by default)
    driver_name: str
    database_username: str
    database_password: str
    database_hostname: str
    database_port: int  
    database_name: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    # Modern Pydantic v2 configuration style
    model_config = SettingsConfigDict(env_file=".env")

# Instantiate it once so it can be imported elsewhere
settings = Settings()
