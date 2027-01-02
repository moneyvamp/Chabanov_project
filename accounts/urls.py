from django.urls import path
from .views import metadata
from .views import metadata, jwks

urlpatterns = [
    path(".well-known/oauth-authorization-server", metadata),
    path("oauth2/jwks", jwks),
]