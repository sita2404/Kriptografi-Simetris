
from app.encryption import generate_nonce

# Membuat dua nonce
nonce_1 = generate_nonce()
nonce_2 = generate_nonce()

print("Nonce 1:", nonce_1.hex())
print("Nonce 2:", nonce_2.hex())

print("\nApakah nonce berbeda?")
print(nonce_1 != nonce_2)
