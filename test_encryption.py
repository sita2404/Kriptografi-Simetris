
import os
from dotenv import load_dotenv

from app.encryption import (
    generate_nonce,
    xor_encrypt,
    xor_decrypt
)

# Membaca secret key dari .env
load_dotenv()

secret_key = bytes.fromhex(
    os.getenv("SECRET_KEY")
)

# Data asli
plaintext = "INFORMATIKA"

# Membuat nonce
nonce = generate_nonce()

# Proses enkripsi
ciphertext = xor_encrypt(
    plaintext,
    secret_key,
    nonce,
    "nama"
)

# Proses dekripsi
decrypted = xor_decrypt(
    ciphertext,
    secret_key,
    nonce,
    "nama"
)

print("=== PENGUJIAN STREAM XOR ===")
print("Plaintext  :", plaintext)
print("Ciphertext :", ciphertext)
print("Decrypted  :", decrypted)

# Validasi
if plaintext == decrypted:
    print("\nSTATUS: BERHASIL")
else:
    print("\nSTATUS: GAGAL")
