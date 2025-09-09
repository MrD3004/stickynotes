# Create your models here.
from django.db import models

class Note(models.Model):
    """
    Represents a user-authored sticky note.

    Attributes:
        title (str): Short title of the note.
        content (str): Main text of the note.
        owner (User): Author of the note.
        created_at (datetime): Creation timestamp.
        updated_at (datetime): Last update timestamp.
    """


class StickyNote(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
