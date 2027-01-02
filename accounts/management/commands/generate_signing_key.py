from django.core.management.base import BaseCommand

import base64
import secrets

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from django.db import transaction
from django.utils import timezone
from accounts.models import SigningKey

class Command(BaseCommand):
    help = "генерация нового сигнинг ключа"
    def handle(self, *args, **options):
        private_key = rsa.generate_private_key(65537, 2048)
        public_key = private_key.public_key()

        pem_private = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        ).decode()

        pem_public = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode()

        kid = base64.urlsafe_b64encode(secrets.token_bytes(16)).rstrip(b"=").decode()

        self.stdout.write(kid)
        self.stdout.write(pem_private)
        self.stdout.write(pem_public)


        with transaction.atomic():
            SigningKey.objects.filter(is_active=True).update(
                is_active=False,
                deactivated_at=timezone.now(),
            )

            SigningKey.objects.create(
                kid=kid,
                algorithm="RS256",
                private_key=pem_private,
                public_key=pem_public,
                is_active=True,
            )