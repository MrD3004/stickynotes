from django.test import TestCase
from django.urls import reverse

from .models import StickyNote

# Create your tests here.


class StickyNoteTests(TestCase):

    def setUp(self):
        self.note = StickyNote.objects.create(
            title="Test Note", content="This is a test note."
        )

    def test_create_note(self):
        response = self.client.post(
            reverse("create_note"),
            {"title": "New Note", "content": "Content of new note."},
        )
        self.assertEqual(response.status_code, 302)  # Redirect after creation
        self.assertEqual(StickyNote.objects.count(), 2)

    def test_list_notes(self):
        response = self.client.get(reverse("list_notes"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_update_note(self):
        response = self.client.post(
            reverse("update_note", args=[self.note.id]),
            {"title": "Updated Note", "content": "Updated content."},
        )
        self.assertEqual(response.status_code, 302)
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Updated Note")

    def test_delete_note(self):
        response = self.client.post(reverse("delete_note", args=[self.note.id]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(StickyNote.objects.count(), 0)
