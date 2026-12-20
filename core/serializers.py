from rest_framework import serializers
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

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
            "owner",
            "archived",
            "date_created",
            "date_modified",
        ]


class ProjectMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectMember
        fields = [
            "id",
            "project",
            "user",
            "role",
            "date_joined",
        ]


class BoardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Board
        fields = [
            "id",
            "name",
            "project",
            "position",
        ]


class ColumnSerializer(serializers.ModelSerializer):
    class Meta:
        model = Column
        fields = [
            "id",
            "name",
            "board",
            "position",
        ]


class MarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mark
        fields = [
            "id",
            "name",
            "project",
            "color",
        ]


class CardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Card
        fields = [
            "id",
            "column",
            "name",
            "description",
            "deadline",
            "position",
            "author",
            "doers",
            "marks",
            "archived",
            "date_created",
            "date_modified",
        ]


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "id",
            "card",
            "author",
            "text",
            "date_created",
            "date_modified",
        ]


class AttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attachment
        fields = [
            "id",
            "card",
            "file",
            "original_name",
            "type_file",
            "size_file",
            "uploaded_by",
            "date_created",
        ]