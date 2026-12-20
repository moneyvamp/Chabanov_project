from django.contrib import admin

# Register your models here.

from .models import (
    Project,
    ProjectMember,
    Board,
    Column,
    Mark,
    Card,
    Comment,
    Attachment,
)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "owner", "archived", "date_created")


@admin.register(ProjectMember)
class ProjectMemberAdmin(admin.ModelAdmin):
    list_display = ("id", "project", "user", "role", "date_joined")
    list_filter = ("role",)


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "project", "position")


@admin.register(Column)
class ColumnAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "board", "position")


@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "project", "color")


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "column", "position", "deadline", "archived")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "card", "author", "date_created")


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ("id", "card", "original_name", "type_file", "size_file")