from django.contrib import admin
from .models import User, OAuthClient, SigningKey, RefreshSession

# Register your models here.

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("user_id", "display_name", "idp", "system_role", "active", "is_staff")
    list_filter = ("idp", "system_role", "active", "is_staff")
    search_fields = ("user_id", "display_name", "idp_user_id")
    exclude = ("password",)
    readonly_fields = ("created_at", "updated_at", "last_login")


@admin.register(OAuthClient)
class OAuthClientAdmin(admin.ModelAdmin):
    list_display = ("client_id", "client_name", "client_type", "active", "created_at")
    list_filter = ("client_type", "active")
    search_fields = ("client_id", "client_name")
    readonly_fields = ("created_at", "updated_at")


@admin.register(SigningKey)
class SigningKeyAdmin(admin.ModelAdmin):
    list_display = ("kid", "algorithm", "is_active", "created_at", "deactivated_at")
    list_filter = ("algorithm", "is_active")
    exclude = ("private_key",)
    readonly_fields = ("created_at",)


@admin.register(RefreshSession)
class RefreshSessionAdmin(admin.ModelAdmin):
    list_display = ("token_hash", "client", "user", "resource", "created_at", "expires_at")
    search_fields = ("token_hash", "resource")
    readonly_fields = ("created_at",)