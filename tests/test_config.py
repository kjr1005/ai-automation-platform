from pathlib import Path

import pytest
from pydantic import ValidationError

from config.client import load_client_config
from config.environment import load_environment

VARIABLES = {
    "DJANGO_SECRET_KEY": "test-secret",
    "DJANGO_ALLOWED_HOSTS": "one.example, two.example",
    "POSTGRES_DB": "db",
    "POSTGRES_USER": "user",
    "POSTGRES_PASSWORD": "test-password",
    "CLIENT_CONFIG": "clients/example.toml",
}


def test_environment_is_parsed_with_safe_defaults() -> None:
    environment = load_environment(VARIABLES)
    assert environment.debug is False
    assert environment.host_list == ["one.example", "two.example"]
    assert "test-secret" not in repr(environment)


def test_missing_variable_is_rejected() -> None:
    variables = {k: v for k, v in VARIABLES.items() if k != "POSTGRES_DB"}
    with pytest.raises(ValidationError, match="POSTGRES_DB"):
        load_environment(variables)


@pytest.mark.parametrize("name", ["DJANGO_SECRET_KEY", "POSTGRES_PASSWORD"])
def test_placeholder_secret_is_allowed_only_in_debug(name: str) -> None:
    variables = VARIABLES | {name: "change-me"}
    with pytest.raises(ValidationError, match="placeholder"):
        load_environment(variables)
    assert load_environment(variables | {"DJANGO_DEBUG": "true"}).debug is True


@pytest.mark.parametrize(
    "content",
    [
        'business_name = "A"\ntime_zone = "Mars/Base"\nindustry = "childcare"',
        'business_name = "A"\ntime_zone = "UTC"\nindustry = "unknown"',
        'business_name = "A"\ntime_zone = "UTC"\nindustry = "childcare"\ntypo = 1',
    ],
    ids=["bad time zone", "unknown industry", "unknown key"],
)
def test_bad_client_config_is_rejected(tmp_path: Path, content: str) -> None:
    file = tmp_path / "client.toml"
    file.write_text(content)
    with pytest.raises(ValidationError):
        load_client_config(file)
