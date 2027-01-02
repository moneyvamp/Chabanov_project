from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db.models import Q

# Create your models here.

class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, user_id, password=None, **extra_fields):
        if not user_id:
            raise ValueError("user_id обязателен")
        user = self.model(user_id=user_id, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user


    def create_superuser(self, user_id, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("system_role", "admin")
        extra_fields.setdefault("idp", "github")
        extra_fields.setdefault("idp_user_id", user_id)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Суперпользователь должен иметь is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Суперпользователь должен иметь is_superuser=True")

        return self.create_user(user_id, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):

    IDENTITY_PROVIDER_CHOICES = (
        ("yandex", "Яндекс"),
        ("github", "Гитхаб"),
    )
    ROLE_CHOICES = (
        ("user", "User"),
        ("admin", "Admin"),
    )

    user_id = models.CharField(max_length=43, primary_key=True)
    idp = models.CharField(max_length=20, choices=IDENTITY_PROVIDER_CHOICES)
    idp_user_id = models.CharField(max_length=255)
    display_name = models.CharField(max_length=255, blank=True, default="")
    system_role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="user")
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # служебные поля
    is_staff = models.BooleanField(default=False)
    #

    @property
    def is_active(self):
        return self.active

    USERNAME_FIELD = "user_id"
    REQUIRED_FIELDS = []
    objects = UserManager()

    class Meta:
        unique_together = (("idp", "idp_user_id"),)

    def __str__(self):
        return self.display_name or self.user_id

def default_response_types():
    return ["code"]

class OAuthClient(models.Model):

    CLIENT_TYPE_CHOICES = (
        ("confidential", "Confidential"),
        ("public", "Public"),
    )

    # token endpoint autр metod
    TEAU_CHOICES = (
        ("client_secret_post", "Client Secret Post"),
        ("none", "None"),
    )

    client_id = models.CharField(max_length=43, primary_key=True)
    client_name = models.CharField(max_length=255)
    client_type = models.CharField(max_length=20, choices=CLIENT_TYPE_CHOICES)
    client_secret_hash = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(blank=True, default="")
    redirect_uris = models.JSONField(default=list)
    grant_types = models.JSONField(default=list)
    response_types = models.JSONField(default=default_response_types)
    allowed_scopes = models.JSONField(default=list)
    token_endpoint_auth_method = models.CharField(max_length=20, choices=TEAU_CHOICES)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(
                        client_type="confidential",
                        client_secret_hash__isnull=False,
                        token_endpoint_auth_method="client_secret_post",
                    )

                    | Q(
                        client_type="public",
                        client_secret_hash__isnull=True,
                        token_endpoint_auth_method="none",
                    )
                ),
                name="oauth_client_type_check",
            ),
        ]

    def __str__(self):
        return self.client_name


class SigningKey(models.Model):
    ALGORITHM_CHOICES = (
        ("RS256", "RS256"),
    )

    kid = models.CharField(max_length=22, primary_key=True)
    algorithm = models.CharField(max_length=10, choices=ALGORITHM_CHOICES, default="RS256")
    private_key = models.TextField()
    public_key = models.TextField()
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    deactivated_at = models.DateTimeField(null=True, blank=True)

    # правило бд. активным может быть только один ключ подписи одновременно
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["is_active"], condition=Q(is_active=True), name="one_active_signing_key",)
        ]

    def __str__(self):
        return self.kid


class RefreshSession(models.Model):
    token_hash = models.CharField(max_length=64, primary_key=True)
    client = models.ForeignKey(OAuthClient, on_delete=models.CASCADE, related_name="refresh_sessions")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="refresh_sessions")
    resource = models.CharField(max_length=255)
    scope = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(db_index=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.token_hash