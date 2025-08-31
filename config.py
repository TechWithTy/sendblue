from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class SendblueConfig(BaseSettings):
    """Configuration for Sendblue API integration.
    
    Loads configuration from environment variables with the prefix 'SENDBLUE_'.
    """
    model_config = SettingsConfigDict(env_prefix="SENDBLUE_", env_file=".env", extra="ignore")

    # Required authentication
    api_key_id: str = Field(..., description="Sendblue API Key ID for header 'sb-api-key-id'")
    api_secret_key: str = Field(..., description="Sendblue API Secret Key for header 'sb-api-secret-key'")

    # Base URL
    base_url: str = Field(
        "https://api.sendblue.co/api",
        description="Base URL for Sendblue API endpoints",
    )

    # Networking
    timeout: int = Field(30, description="Request timeout in seconds")
    max_retries: int = Field(3, description="Maximum number of retries for failed requests")

    # Rate limiting (approximate client-side pacing)
    requests_per_second: float = Field(5.0, description="Client-side pacing to avoid bursts")

    # Logging and debugging
    log_level: str = Field("INFO", description="Logging level")
    debug: bool = Field(False, description="Enable debug mode for additional logging")


# Create a singleton instance
config = SendblueConfig()

__all__ = ["config", "SendblueConfig"]