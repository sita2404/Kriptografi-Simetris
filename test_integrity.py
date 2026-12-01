
import os
from dotenv import load_dotenv

from app.encryption import (
    generate_nonce,
    xor_encrypt,
    generate_auth_tag,
    verify_auth_tag
)

load_dotenv()

secret_key = bytes.fromhex(
    os.getenv("SECRET_KEY")
)

nonce = generate_nonce()

nama = xor_encrypt(
    "Budi Santoso", secret_key, nonce, "nama"
)

nim = xor_encrypt(
    "20260001", secret_key, nonce, "nim"
)

email = xor_encrypt(
    "budi@email.com", secret_key, nonce, "email"
)

tag = generate_auth_tag(
    secret_key, nonce, nama, nim, email
)

# Memeriksa data asli
valid = verify_auth_tag(
    secret_key, nonce, nama, nim, email, tag
)

print("Data asli valid:", valid)

# Simulasi perubahan ciphertext
nama_diubah = nama[:-1] + (
    "0" if nama[-1] != "0" else "1"
)

valid = verify_auth_tag(
    secret_key, nonce, nama_diubah, nim, email, tag
)

print("Data setelah diubah valid:", valid)
