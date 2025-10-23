from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import ugettext as  _
from django.utils.functional import cached_property

from apps.utils.models import BaseModel, Tag

from .managers import UserManager


class User(BaseModel, AbstractUser):
    """ Main authentication model """
    # Remove personal information - use only UUID for identification
    username = None
    first_name = None
    last_name = None
    email = None
    
    # Use a simple identifier field instead
    identifier = models.CharField(max_length=50, unique=True, null=False, blank=False)

    tags = models.ManyToManyField(
        to=Tag,
        related_name='followers',
        blank=True
    )

    USERNAME_FIELD = 'identifier'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return f"User-{self.identifier}"

    @cached_property
    def created_activities(self):
        return self.activities.only_active()
