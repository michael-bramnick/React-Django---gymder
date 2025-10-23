from django.db import models

import uuid

from .managers import BaseManager


class Model(models.Model):
    """ Minimum abstract model with UUID """
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    class Meta:
        abstract = True


class BaseModel(Model):
    """ Abstract base model """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)

    objects = BaseManager()

    class Meta:
        abstract = True


# Address model removed to eliminate personal location information


class Tag(Model):
    """ Used for hashtagging activities, following 'streams'"""
    title = models.CharField(max_length=50, null=False, blank=False)

    def __str__(self):
        return self.title
    
    class Meta:
        indexes = [
            models.Index(fields=('title',))
        ]
