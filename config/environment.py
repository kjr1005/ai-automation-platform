"""Deployment settings and secrets, read from environment variables."""

import os
from collections.abc import Mapping
from pathlib import Path
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, SecretStr, model_validator

PLACEHOLDER = "change-me"


class Environment(BaseModel):
    """Validated environment variables.

    A Pydantic model is like a C++ struct whose constructor checks every field and
    throws if one is wrong. `frozen` makes the result read-only, like a const object.
    `SecretStr` prints as asterisks, so secrets don't leak into logs.
    """

    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)

    secret_key: SecretStr = Field(alias="DJANGO_SECRET_KEY", min_length=1)
    debug: bool = Field(alias="DJANGO_DEBUG", default=False)
    allowed_hosts: str = Field(alias="DJANGO_ALLOWED_HOSTS", default="")
    database_name: str = Field(alias="POSTGRES_DB", min_length=1)
    database_user: str = Field(alias="POSTGRES_USER", min_length=1)
    database_password: SecretStr = Field(alias="POSTGRES_PASSWORD", min_length=1)
    database_host: str = Field(alias="POSTGRES_HOST", default="127.0.0.1")
    database_port: int = Field(alias="POSTGRES_PORT", default=5432, ge=1, le=65535)
    client_config: Path = Field(alias="CLIENT_CONFIG")

    @model_validator(mode="after")
    def reject_placeholders_in_production(self) -> Self:
        secrets = (self.secret_key, self.database_password)
        if not self.debug and any(s.get_secret_value() == PLACEHOLDER for s in secrets):
            raise ValueError("replace placeholder secrets before turning debug off")
        return self

    @property
    def host_list(self) -> list[str]:
        return [host.strip() for host in self.allowed_hosts.split(",") if host.strip()]


def load_environment(variables: Mapping[str, str] = os.environ) -> Environment:
    return Environment.model_validate(dict(variables))
