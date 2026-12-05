from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction

from .models import Comment, Entry, Like, Visibility


def _interactive_entry(actor, entry_id):
    if not actor or not actor.is_authenticated or not actor.is_active:
        raise PermissionDenied("Sign in to interact with an entry.")

    try:
        return Entry.objects.published().visible_to(actor).exclude(
            visibility=Visibility.PRIVATE,
        ).select_for_update().get(pk=entry_id)
    except Entry.DoesNotExist:
        raise PermissionDenied("This entry is unavailable.") from None


@transaction.atomic
def like_entry(actor, entry_id):
    entry = _interactive_entry(actor, entry_id)
    like, _ = Like.objects.get_or_create(entry=entry, author=actor)
    return like


@transaction.atomic
def comment_on_entry(actor, entry_id, body):
    entry = _interactive_entry(actor, entry_id)
    body = body.strip()
    if not body or len(body) > 2_000:
        raise ValidationError("Enter a comment between 1 and 2,000 characters.")
    return Comment.objects.create(entry=entry, author=actor, body=body)
