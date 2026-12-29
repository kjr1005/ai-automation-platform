"""Checks what the workflow design relies on: data and jobs commit together."""

from collections.abc import Iterator

import pytest
from django.db import transaction
from django.db.models import QuerySet
from procrastinate.contrib.django import app
from procrastinate.contrib.django.django_connector import DjangoConnector
from procrastinate.contrib.django.models import ProcrastinateJob

from core.models import User

# transaction=True uses real commits. By default each test is wrapped in one
# transaction, which would hide the behavior being tested.
pytestmark = pytest.mark.django_db(transaction=True)

TASK_NAME = "tests.mark_processed"


def mark_processed(user_id: str) -> None:
    User.objects.filter(pk=user_id).update(first_name="Processed")


@pytest.fixture(autouse=True)
def registered_task() -> Iterator[None]:
    """Register a task that exists only during each test."""
    app.task(name=TASK_NAME)(mark_processed)
    # Code after `yield` runs when the test ends, like a destructor.
    yield
    del app.tasks[TASK_NAME]


def jobs_for(user: User) -> QuerySet[ProcrastinateJob]:
    # Procrastinate's tables aren't cleared between tests, so look only at our own job.
    return ProcrastinateJob.objects.filter(args__user_id=str(user.pk))


def create_user_and_queue_job() -> User:
    user = User.objects.create_user("worker-test")
    app.configure_task(TASK_NAME).defer(user_id=str(user.pk))
    return user


def test_worker_runs_a_committed_job() -> None:
    with transaction.atomic():
        user = create_user_and_queue_job()

    assert isinstance(app.connector, DjangoConnector)  # tells mypy the exact type
    with app.replace_connector(app.connector.get_worker_connector()) as worker_app:
        worker_app.run_worker(wait=False, listen_notify=False, install_signal_handlers=False)

    user.refresh_from_db()
    assert user.first_name == "Processed"
    assert jobs_for(user).get().status == "succeeded"


def test_rollback_removes_both_the_data_and_the_job() -> None:
    with pytest.raises(RuntimeError), transaction.atomic():
        user = create_user_and_queue_job()
        assert jobs_for(user).count() == 1
        raise RuntimeError("simulated failure before commit")

    assert not User.objects.exists()
    assert not jobs_for(user).exists()
