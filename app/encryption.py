
import hashlib
import hmac
import secrets


# ==========================================
# 1. GENERATE NONCE
# ==========================================

def generate_nonce():
    """
    Membuat nonce acak sepanjang 16 byte.
    Nonce digunakan untuk membedakan setiap proses enkripsi.
    """
    return secrets.token_bytes(16)


# ==========================================
# 2. GENERATE KEYSTREAM
# ==========================================

def generate_keystream(secret_key, nonce, length, context):
    """
    Menghasilkan keystream menggunakan HMAC-SHA256.

    secret_key : kunci rahasia
    nonce      : nilai unik setiap record
    length     : jumlah byte yang dibutuhkan
    context    : identitas kolom agar keystream berbeda
    """

    encryption_key = hashlib.sha256(
        b"SecureCRUD-ENC" + secret_key
    ).digest()

    keystream = b""
    counter = 0

    while len(keystream) < length:

        message = (
            nonce
            + context.encode("utf-8")
            + counter.to_bytes(8, "big")
        )

        block = hmac.new(
            encryption_key,
            message,
            hashlib.sha256
        ).digest()

        keystream += block
        counter += 1

    return keystream[:length]


# ==========================================
# 3. XOR ENCRYPTION
# ==========================================

def xor_encrypt(plaintext, secret_key, nonce, context):
    """
    Mengenkripsi plaintext menjadi ciphertext.
    """

    plaintext_bytes = plaintext.encode("utf-8")

    keystream = generate_keystream(
        secret_key,
        nonce,
        len(plaintext_bytes),
        context
    )

    ciphertext = bytes(
        p ^ k
        for p, k in zip(plaintext_bytes, keystream)
    )

    return ciphertext.hex()


# ==========================================
# 4. XOR DECRYPTION
# ==========================================

def xor_decrypt(ciphertext_hex, secret_key, nonce, context):
    """
    Mendekripsi ciphertext menjadi plaintext.
    """

    ciphertext = bytes.fromhex(ciphertext_hex)

    keystream = generate_keystream(
        secret_key,
        nonce,
        len(ciphertext),
        context
    )

    plaintext_bytes = bytes(
        c ^ k
        for c, k in zip(ciphertext, keystream)
    )

    return plaintext_bytes.decode("utf-8")


# ==========================================
# 5. GENERATE AUTHENTICATION TAG
# ==========================================

def generate_auth_tag(
    secret_key,
    nonce,
    nama_ciphertext,
    nim_ciphertext,
    email_ciphertext
):
    """
    Menghasilkan HMAC-SHA256 untuk memeriksa
    integritas seluruh data terenkripsi.
    """

    mac_key = hashlib.sha256(
        b"SecureCRUD-MAC" + secret_key
    ).digest()

    message = (
        nonce.hex()
        + "|"
        + nama_ciphertext
        + "|"
        + nim_ciphertext
        + "|"
        + email_ciphertext
    ).encode("utf-8")

    return hmac.new(
        mac_key,
        message,
        hashlib.sha256
    ).hexdigest()


# ==========================================
# 6. VERIFY AUTHENTICATION TAG
# ==========================================

def verify_auth_tag(
    secret_key,
    nonce,
    nama_ciphertext,
    nim_ciphertext,
    email_ciphertext,
    auth_tag
):
    """
    Memeriksa apakah data terenkripsi
    masih sesuai dengan authentication tag.
    """

    expected_tag = generate_auth_tag(
        secret_key,
        nonce,
        nama_ciphertext,
        nim_ciphertext,
        email_ciphertext
    )

    return hmac.compare_digest(
        expected_tag,
        auth_tag
    )
