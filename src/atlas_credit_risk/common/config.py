
from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    """Central configuration for the ATLAS application."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    environment: str = Field(
        default="development",
        validation_alias="ATLAS_ENV",
    )

    data_dir: Path = Field(
        default_factory=lambda: Path.home() / "atlas-data",
        validation_alias="ATLAS_DATA_DIR",
    )

    log_level: str = Field(
        default="INFO",
        validation_alias="LOG_LEVEL",
    )

    @field_validator("data_dir", mode="before")
    @classmethod
    def expand_data_directory(cls, value: str | Path) -> Path:
        return Path(value).expanduser()

    @property
    def external_dir(self) -> Path:
        return self.data_dir / "external"

    @property
    def bronze_dir(self) -> Path:
        return self.data_dir / "bronze"

    @property
    def silver_dir(self) -> Path:
        return self.data_dir / "silver"

    @property
    def gold_dir(self) -> Path:
        return self.data_dir / "gold"

    @property
    def artifacts_dir(self) -> Path:
        return self.data_dir / "artifacts"


settings = Settings()
