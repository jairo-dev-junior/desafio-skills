import os
import secrets
from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Settings:
    database_path: str
    secret_key: str
    debug: bool = False

    def to_flask_config(self) -> dict:
        return {
            "DATABASE_PATH": self.database_path,
            "SECRET_KEY": self.secret_key,
            "DEBUG": self.debug,
        }


def load_settings() -> Settings:
    return Settings(
        database_path=os.getenv(
            "DATABASE_PATH",
            str(BASE_DIR / "data" / "ecommerce.sqlite"),
        ),
        secret_key=os.getenv("SECRET_KEY") or secrets.token_urlsafe(32),
        debug=os.getenv("FLASK_DEBUG", "0") == "1",
    )
