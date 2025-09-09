from django.shortcuts import get_object_or_404, redirect, render

from .forms import StickyNoteForm
from .models import StickyNote

def create_note(request):
    """
    Create a new note for the authenticated user.

    Validates form input and saves a note instance.
    Returns:
        HttpResponse: Renders form on GET, redirects to list on success.
    """

# List all notes
def list_notes(request):
    notes = StickyNote.objects.all()
    return render(request, "stickeynotes_app/list_notes.html", {"notes": notes})


# Create
def create_note(request):
    if request.method == "POST":
        form = StickyNoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("list_notes")
    else:
        form = StickyNoteForm()
    return render(request, "Stickeynotes_app/create_note.html", {"form": form})


# Read
def list_notes(request):
    notes = StickyNote.objects.all()
    return render(request, "Stickeynotes_app/list_notes.html", {"notes": notes})


# Update
def update_note(request, note_id):
    note = get_object_or_404(StickyNote, id=note_id)
    if request.method == "POST":
        form = StickyNoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("list_notes")
    else:
        form = StickyNoteForm(instance=note)
    return render(request, "Stickeynotes_app/update_note.html", {"form": form})


# Delete
def delete_note(request, note_id):
    note = get_object_or_404(StickyNote, id=note_id)
    if request.method == "POST":
        note.delete()
        return redirect("list_notes")
    return render(request, "Stickeynotes_app/delete_note.html", {"note": note})
