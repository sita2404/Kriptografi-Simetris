
import os
import mysql.connector

from dotenv import load_dotenv

# Membaca konfigurasi dari file .env
load_dotenv()


def get_connection():
    """
    Membuat koneksi ke database MySQL.
    """

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "securecrud_db")
        )

        return connection

    except mysql.connector.Error as error:
        print("Database connection error:", error)
        return None
