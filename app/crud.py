
from app.database import get_connection

from app.encryption import (
    generate_nonce,
    xor_encrypt,
    xor_decrypt,
    generate_auth_tag,
    verify_auth_tag
)

import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = bytes.fromhex(os.getenv("SECRET_KEY"))


# ==========================================
# CREATE
# ==========================================

def create_mahasiswa(nama, nim, email):

    connection = get_connection()

    if connection is None:
        return False

    try:
        # Membuat nonce baru
        nonce = generate_nonce()

        # Mengenkripsi setiap kolom
        nama_enc = xor_encrypt(
            nama, SECRET_KEY, nonce, "nama"
        )

        nim_enc = xor_encrypt(
            nim, SECRET_KEY, nonce, "nim"
        )

        email_enc = xor_encrypt(
            email, SECRET_KEY, nonce, "email"
        )

        # Membuat authentication tag
        auth_tag = generate_auth_tag(
            SECRET_KEY,
            nonce,
            nama_enc,
            nim_enc,
            email_enc
        )

        cursor = connection.cursor()

        query = """
            INSERT INTO mahasiswa
            (
                nonce,
                nama_ciphertext,
                nim_ciphertext,
                email_ciphertext,
                auth_tag
            )
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            nonce.hex(),
            nama_enc,
            nim_enc,
            email_enc,
            auth_tag
        )

        cursor.execute(query, values)
        connection.commit()

        return cursor.lastrowid

    except Exception as error:
        connection.rollback()
        print("Create error:", error)
        return False

    finally:
        if connection.is_connected():
            connection.close()


# ==========================================
# READ
# ==========================================

def get_all_mahasiswa():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                id,
                nonce,
                nama_ciphertext,
                nim_ciphertext,
                email_ciphertext,
                auth_tag,
                created_at,
                updated_at
            FROM mahasiswa
            ORDER BY id DESC
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        mahasiswa_list = []

        for row in rows:

            (
                id,
                nonce_hex,
                nama_enc,
                nim_enc,
                email_enc,
                auth_tag,
                created_at,
                updated_at
            ) = row

            nonce = bytes.fromhex(nonce_hex)

            # Verifikasi integritas sebelum dekripsi
            valid = verify_auth_tag(
                SECRET_KEY,
                nonce,
                nama_enc,
                nim_enc,
                email_enc,
                auth_tag
            )

            if not valid:
                print(f"Data ID {id} gagal verifikasi!")
                continue

            # Dekripsi data
            nama = xor_decrypt(
                nama_enc, SECRET_KEY, nonce, "nama"
            )

            nim = xor_decrypt(
                nim_enc, SECRET_KEY, nonce, "nim"
            )

            email = xor_decrypt(
                email_enc, SECRET_KEY, nonce, "email"
            )

            mahasiswa_list.append({
                "id": id,
                "nama": nama,
                "nim": nim,
                "email": email,
                "created_at": created_at,
                "updated_at": updated_at
            })

        return mahasiswa_list

    except Exception as error:
        print("Read error:", error)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        if connection.is_connected():
            connection.close()


# ==========================================
# UPDATE
# ==========================================

def update_mahasiswa(id, nama, nim, email):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        # Pastikan data yang akan diubah tersedia
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM mahasiswa WHERE id = %s",
            (id,)
        )

        if cursor.fetchone() is None:
            return False

        # Membuat nonce baru untuk data hasil update
        nonce = generate_nonce()

        # Enkripsi ulang seluruh data
        nama_enc = xor_encrypt(
            nama, SECRET_KEY, nonce, "nama"
        )

        nim_enc = xor_encrypt(
            nim, SECRET_KEY, nonce, "nim"
        )

        email_enc = xor_encrypt(
            email, SECRET_KEY, nonce, "email"
        )

        # Membuat authentication tag baru
        auth_tag = generate_auth_tag(
            SECRET_KEY,
            nonce,
            nama_enc,
            nim_enc,
            email_enc
        )

        query = """
            UPDATE mahasiswa
            SET
                nonce = %s,
                nama_ciphertext = %s,
                nim_ciphertext = %s,
                email_ciphertext = %s,
                auth_tag = %s
            WHERE id = %s
        """

        values = (
            nonce.hex(),
            nama_enc,
            nim_enc,
            email_enc,
            auth_tag,
            id
        )

        cursor.execute(query, values)
        connection.commit()

        return cursor.rowcount == 1

    except Exception as error:
        connection.rollback()
        print("Update error:", error)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        if connection.is_connected():
            connection.close()


# ==========================================
# DELETE
# ==========================================

def delete_mahasiswa(id):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM mahasiswa
            WHERE id = %s
        """

        cursor.execute(query, (id,))

        deleted = cursor.rowcount == 1

        connection.commit()

        return deleted

    except Exception as error:
        connection.rollback()
        print("Delete error:", error)
        return False

    finally:
        if cursor is not None:
            cursor.close()

        if connection.is_connected():
            connection.close()

