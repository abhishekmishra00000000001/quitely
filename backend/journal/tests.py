from datetime import timedelta

from django.contrib.auth.models import AnonymousUser
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.utils import timezone

from .models import Account, Entry, Follow, Like, Visibility
from .services import comment_on_entry, like_entry


class SocialModelsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.writer = Account.objects.create_user(username="maya", email="maya@example.com")
        cls.reader = Account.objects.create_user(username="noah", email="noah@example.com")
        cls.follow = Follow.objects.create(follower=cls.reader, followed=cls.writer)
        now = timezone.now()
        for title, visibility, published_at in [
            ("Draft", Visibility.PUBLIC, None),
            ("Scheduled", Visibility.PUBLIC, now + timedelta(days=1)),
            ("Private", Visibility.PRIVATE, now),
            ("Followers", Visibility.FOLLOWERS, now - timedelta(days=1)),
            ("Public", Visibility.PUBLIC, now),
        ]:
            Entry.objects.create(
                author=cls.writer, title=title, body="Sample writing.",
                visibility=visibility, published_at=published_at,
            )

    def test_visibility_and_feed_follow_relationship(self):
        def titles(queryset):
            return set(queryset.values_list("title", flat=True))

        self.assertEqual(titles(Entry.objects.visible_to(AnonymousUser())), {"Public"})
        self.assertEqual(titles(Entry.objects.visible_to(self.reader)), {"Followers", "Public"})
        self.assertEqual(
            titles(Entry.objects.visible_to(self.writer)),
            {"Draft", "Scheduled", "Private", "Followers", "Public"},
        )
        self.assertEqual(
            list(Entry.objects.following_feed(self.reader).values_list("title", flat=True)),
            ["Public", "Followers"],
        )

        self.follow.delete()
        self.assertEqual(titles(Entry.objects.visible_to(self.reader)), {"Public"})
        self.assertFalse(Entry.objects.following_feed(self.reader).exists())

    def test_inactive_author_is_hidden(self):
        self.writer.is_active = False
        self.writer.save(update_fields=["is_active"])
        self.assertFalse(Entry.objects.visible_to(self.reader).exists())

    def test_interactions_require_a_visible_published_entry(self):
        for title in ("Draft", "Private", "Scheduled"):
            entry = Entry.objects.get(title=title)
            with self.subTest(title=title):
                with self.assertRaises(PermissionDenied):
                    like_entry(self.writer, entry.pk)
                with self.assertRaises(PermissionDenied):
                    comment_on_entry(self.reader, entry.pk, "Hello")

        entry = Entry.objects.get(title="Followers")
        with self.assertRaises(PermissionDenied):
            like_entry(AnonymousUser(), entry.pk)
        self.assertEqual(like_entry(self.reader, entry.pk), like_entry(self.reader, entry.pk))
        self.assertEqual(entry.likes.count(), 1)
        self.assertEqual(comment_on_entry(self.reader, entry.pk, "  Nice work.  ").body, "Nice work.")
        with self.assertRaises(ValidationError):
            comment_on_entry(self.reader, entry.pk, "  ")
        self.follow.delete()
        with self.assertRaises(PermissionDenied):
            like_entry(self.reader, entry.pk)

    def test_database_rejects_duplicate_and_self_relationships(self):
        for follower, followed in [(self.reader, self.writer), (self.writer, self.writer)]:
            with self.assertRaises(IntegrityError), transaction.atomic():
                Follow.objects.create(follower=follower, followed=followed)

        entry = Entry.objects.get(title="Public")
        Like.objects.create(author=self.reader, entry=entry)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Like.objects.create(author=self.reader, entry=entry)

    def test_database_rejects_case_variant_accounts(self):
        for username, email in [("MAYA", "new@example.com"), ("new", "MAYA@example.com")]:
            with self.assertRaises(IntegrityError), transaction.atomic():
                Account.objects.create_user(username=username, email=email)
