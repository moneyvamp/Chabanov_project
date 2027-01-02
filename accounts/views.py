
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .models import SigningKey
from .services import pem_to_jwk_parts

# Create your views here.

@require_GET
def metadata(request):
    base = settings.AUTH_SERVER_ISSUER.rstrip('/')
    return JsonResponse(
        {
            "issuer": base,
            "authorization_endpoint": f"{base}/oauth2/authorize",
            "device_authorization_endpoint": f"{base}/oauth2/device/authorize",
            "token_endpoint": f"{base}/oauth2/token",
            "jwks_uri": f"{base}/oauth2/jwks", # json web key set
            "response_types_supported": ["code"],
            "response_modes_supported": ["query"],
            "grant_types_supported": ["authorization_code", "refresh_token", "urn:ietf:params:oauth:grant-type:device_code", "urn:ietf:params:oauth:grant-type:token-exchange"],
            "token_endpoint_auth_methods_supported": ["none", "client_secret_post"],
            "code_challenge_methods_supported": ["S256"],
            "client_id_metadata_document_supported": True,
            "scopes_supported": ["mcp:read:write", "core:read:write", "admin:read:write"],
        }
    )


@require_GET
def jwks(request):
    items = []
    for key in SigningKey.objects.all():
        n, e = pem_to_jwk_parts(key.public_key)

        items.append({
            "kty": "RSA",
            "use": "sig",
            "alg": key.algorithm,
            "kid": key.kid,
            "n": n,
            "e": e,
        })

    return JsonResponse({"keys": items})