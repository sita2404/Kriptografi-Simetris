
from app.database import get_connection


def test_database_connection():

    print("=== TEST DATABASE CONNECTION ===")

    connection = get_connection()

    if connection is not None and connection.is_connected():

        print("Status: BERHASIL TERHUBUNG")

        print("Database:", connection.database)

        # Mengambil informasi versi MySQL
        cursor = connection.cursor()

        cursor.execute("SELECT VERSION()")

        version = cursor.fetchone()

        print("MySQL Version:", version[0])

        cursor.close()
        connection.close()

        print("Koneksi database ditutup.")

    else:
        print("Status: GAGAL TERHUBUNG")


if __name__ == "__main__":
    test_database_connection()
