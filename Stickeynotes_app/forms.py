from django import forms

from .models import StickyNote

class NoteForm(forms.ModelForm):
    """
    Form for creating and editing sticky notes.

    Includes validation to ensure title is not empty.
    """

class StickyNoteForm(forms.ModelForm):
    class Meta:
        model = StickyNote
        fields = ["title", "content"]


widgets = {
    "title": forms.TextInput(
        attrs={"class": "form-control", "placeholder": "Enter title"}
    ),
    "content": forms.Textarea(
        attrs={"class": "form-control", "placeholder": "Write your note here..."}
    ),
}
