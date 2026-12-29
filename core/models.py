import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """A staff member who signs in.

    Django makes it hard to replace the user model once a database exists, so we
    define our own from the start, even though only the key differs for now.
    """

    # Pass the function itself, without (), so each new row gets its own value.
    id = models.UUIDField(primary_key=True, default=uuid.uuid7, editable=False)
