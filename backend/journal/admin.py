from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Account, Comment, Entry, Follow, Like


@admin.register(Account)
class AccountAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Profile", {"fields": ("display_name", "bio")}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Contact", {"fields": ("email",)}),)
    list_display = ("username", "email", "display_name", "is_active", "is_staff")


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "visibility", "published_at", "updated_at")
    list_filter = ("visibility", "published_at")
    search_fields = ("title", "author__username")
    autocomplete_fields = ("author",)


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ("follower", "followed", "created_at")
    autocomplete_fields = ("follower", "followed")
    search_fields = ("follower__username", "followed__username")


class InteractionAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(Like)
class LikeAdmin(InteractionAdmin):
    list_display = ("entry", "author", "created_at")
    search_fields = ("entry__title", "author__username")


@admin.register(Comment)
class CommentAdmin(InteractionAdmin):
    list_display = ("entry", "author", "created_at")
    search_fields = ("entry__title", "author__username", "body")
