"""Settings that differ between clients, read from a TOML file."""

import tomllib
from pathlib import Path
from typing import Literal
from zoneinfo import available_timezones

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ClientConfig(BaseModel):
    """One client's settings. Unknown keys are errors, which catches typing mistakes."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    business_name: str = Field(min_length=1)
    time_zone: str
    industry: Literal["childcare"]

    @field_validator("time_zone")
    @classmethod
    def time_zone_exists(cls, value: str) -> str:
        if value not in available_timezones():
            raise ValueError(f"unknown time zone: {value}")
        return value


def load_client_config(path: Path) -> ClientConfig:
    # `with` closes the file when the block ends, much like RAII in C++.
    with path.open("rb") as file:
        return ClientConfig.model_validate(tomllib.load(file))
