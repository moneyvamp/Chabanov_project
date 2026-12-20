from django.db import models
from django.conf import settings

# Create your models here.

class Project(models.Model):

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE) # если удалить владельца, то удалится и проект
    archived = models.BooleanField(default=False) # архив не архив
    date_created = models.DateTimeField(auto_now_add=True) # дата создания
    date_modified = models.DateTimeField(auto_now=True) # дата редактирования
    class Meta:
        ordering = ["-date_created"] # сортировка, сначала новые

    def __str__(self):
        return self.name # без этого в админке буде проджект 0


class ProjectMember(models.Model):
    # vozmozhnaya rol
    ROLE_CHOICES = [
        ("owner", "Владелец"),
        ("admin", "Админ"),
        ("member", "Участник"),
        ("viewer", "Наблюдатель"),
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="member")
    date_joined = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("project", "user")
    # unikalnost usera


    def __str__(self):
        return f"{self.user} — {self.project} ({self.role})"
    # vmesto projectmember object (1) vanya - kanban (member)


class Board(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    position = models.PositiveIntegerField(default=0)
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["position", "id"]

    def __str__(self):
        return self.name # dlya norm imeni v adminke


class Column(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    position = models.PositiveIntegerField(default=0)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["position", "id"]


class Mark(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    color = models.CharField(max_length=7, default="#ff0000")

    class Meta:
        unique_together = ("project", "name")

    def __str__(self):
        return self.name


class Card(models.Model):
    column = models.ForeignKey(Column, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="")
    deadline = models.DateField(null=True, blank=True)
    position = models.PositiveIntegerField(default=0)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="created_cards")
    doers = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="assigned_cards")
    marks = models.ManyToManyField(Mark, blank=True, related_name="cards")
    archived = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_modified = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["position", "id"]


class Comment(models.Model):
    card = models.ForeignKey(Card, on_delete=models.CASCADE)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    date_modified = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Комментарий от {self.author} к {self.card}"

    class Meta:
        ordering = ["-date_created"]


class Attachment(models.Model):
    card = models.ForeignKey(Card, on_delete=models.CASCADE)
    file = models.FileField(upload_to="attachments/%Y/%m")
    original_name = models.CharField(max_length=255)
    type_file = models.CharField(max_length=100, blank=True, default="")
    size_file = models.PositiveIntegerField(default=0)
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="created_attachments")
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_name

    class Meta:
        ordering = ["date_created"]
