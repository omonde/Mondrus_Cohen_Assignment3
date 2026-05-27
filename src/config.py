from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings

import sys

if sys.version_info >= (3, 14):
    raise RuntimeError(
        "This project requires Python 3.13. "
        "Python 3.14 is not yet supported."
    )

class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    nebius_api_key: str = Field(..., alias="NEBIUS_API_KEY")
    nebius_base_url: str = Field(
        default="https://api.studio.nebius.com/v1/",
        alias="NEBIUS_BASE_URL",
    )

    main_model: str = Field(
        default="meta-llama/Meta-Llama-3.1-70B-Instruct",
        alias="MAIN_MODEL",
    )
    router_model: str = Field(
        default="meta-llama/Meta-Llama-3.1-8B-Instruct",
        alias="ROUTER_MODEL",
    )

    data_path: Path = Field(
        default=Path("data/bitext_customer_service.csv"),
        alias="DATA_PATH",
    )
    checkpoint_db_path: Path = Field(
        default=Path("memory/checkpoints.sqlite"),
        alias="CHECKPOINT_DB_PATH",
    )
    profile_dir: Path = Field(
        default=Path("memory/profiles"),
        alias="PROFILE_DIR",
    )

    max_agent_iterations: int = 20

    class Config:
        env_file = ".env"
        populate_by_name = True


settings = Settings()