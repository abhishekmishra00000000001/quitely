from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxLengthValidator
from django.db import models
from django.db.models.functions import Lower
from django.utils import timezone


class Account(AbstractUser):
    email = models.EmailField(unique=True)
    display_name = models.CharField(max_length=60, blank=True)
    bio = models.CharField(max_length=300, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(Lower("username"), name="account_username_ci_unique"),
            models.UniqueConstraint(Lower("email"), name="account_email_ci_unique"),
            models.CheckConstraint(condition=~models.Q(email=""), name="account_email_present"),
        ]


class Follow(models.Model):
    follower = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="outgoing_follows",
    )
    followed = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="incoming_follows",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["follower", "followed"], name="follow_pair_unique"),
            models.CheckConstraint(
                condition=~models.Q(follower=models.F("followed")), name="follow_no_self",
            ),
        ]


class Visibility(models.TextChoices):
    PRIVATE = "private", "Only me"
    FOLLOWERS = "followers", "Followers"
    PUBLIC = "public", "Everyone"


class EntryQuerySet(models.QuerySet):
    def published(self):
        return self.filter(published_at__lte=timezone.now(), author__is_active=True)

    def visible_to(self, viewer):
        public = self.published().filter(visibility=Visibility.PUBLIC)
        if not viewer or not viewer.is_authenticated or not viewer.is_active:
            return public

        followed = Follow.objects.filter(follower=viewer).values("followed_id")
        follower_entries = self.published().filter(
            visibility=Visibility.FOLLOWERS, author_id__in=followed,
        )
        return public | follower_entries | self.filter(author=viewer)

    def following_feed(self, viewer):
        if not viewer or not viewer.is_authenticated or not viewer.is_active:
            return self.none()

        followed = Follow.objects.filter(follower=viewer).values("followed_id")
        return self.published().filter(
            models.Q(author=viewer) | models.Q(author_id__in=followed),
            visibility__in=[Visibility.PUBLIC, Visibility.FOLLOWERS],
        ).select_related("author").order_by("-published_at", "-pk")


class Entry(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="entries",
    )
    title = models.CharField(max_length=120)
    body = models.TextField(validators=[MaxLengthValidator(20_000)])
    visibility = models.CharField(
        max_length=9, choices=Visibility.choices, default=Visibility.PRIVATE,
    )
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = EntryQuerySet.as_manager()

    class Meta:
        ordering = ["-updated_at", "-pk"]
        indexes = [
            models.Index(fields=["author", "-published_at"], name="entry_author_pub_idx"),
            models.Index(fields=["visibility", "-published_at"], name="entry_visibility_pub_idx"),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(visibility__in=Visibility.values), name="entry_valid_visibility",
            ),
            models.CheckConstraint(
                condition=~models.Q(title="") & ~models.Q(body=""), name="entry_content_present",
            ),
        ]

    def __str__(self):
        return self.title


class Like(models.Model):
    entry = models.ForeignKey(Entry, on_delete=models.CASCADE, related_name="likes")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="likes",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["entry", "author"], name="like_entry_author_unique"),
        ]


class Comment(models.Model):
    entry = models.ForeignKey(Entry, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments",
    )
    body = models.CharField(max_length=2_000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at", "pk"]
        indexes = [models.Index(fields=["entry", "created_at"], name="comment_entry_created_idx")]
        constraints = [
            models.CheckConstraint(condition=~models.Q(body=""), name="comment_body_present"),
        ]
