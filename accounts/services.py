import base64
from cryptography.hazmat.primitives import serialization

def pem_to_jwk_parts(pem):
    key = serialization.load_pem_public_key(pem.encode())
    numbers = key.public_numbers()

    n_b64 = base64.urlsafe_b64encode(
        numbers.n.to_bytes((numbers.n.bit_length() + 7) // 8, "big")
    ).rstrip(b"=").decode()

    e_b64 = base64.urlsafe_b64encode(
        numbers.e.to_bytes((numbers.e.bit_length() + 7) // 8, "big")
    ).rstrip(b"=").decode()

    return n_b64, e_b64
