
from app.encryption import (
    generate_nonce,
    xor_encrypt,
    xor_decrypt
)

# Kunci pertama
key_1 = b"kunci-rahasia-pertama"

# Kunci kedua yang berbeda
key_2 = b"kunci-rahasia-kedua"

plaintext = "SECURECRUD"

nonce = generate_nonce()

# Enkripsi menggunakan key pertama
ciphertext = xor_encrypt(
    plaintext,
    key_1,
    nonce,
    "nama"
)

# Dekripsi menggunakan key kedua
try:
    result = xor_decrypt(
        ciphertext,
        key_2,
        nonce,
        "nama"
    )

    print("Hasil dekripsi:", result)

    print("Apakah hasil benar?", result == plaintext)

except UnicodeDecodeError:
    print("Dekripsi gagal: key tidak sesuai.")
