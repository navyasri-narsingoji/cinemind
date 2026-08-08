import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:
    app_name: str
    version: str
    debug: bool


def load_config() -> Config:
    config_path = Path("config.toml")

    with config_path.open("rb") as file:
        data = tomllib.load(file)
    # reads toml file and coverts into dictionary

    return Config(
        app_name=data["app_name"],
        version=data["version"],
        debug=data["debug"],
    )
