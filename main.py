
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from app.crud import (
    create_mahasiswa,
    get_all_mahasiswa,
    update_mahasiswa,
    delete_mahasiswa
)

app = Flask(__name__)

# Secret key Flask untuk session dan flash message.
# Untuk proyek ini, gunakan kunci terpisah dari kunci enkripsi.
import os
import secrets
from dotenv import load_dotenv

load_dotenv()

app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY belum diatur di .env")


# ==========================================
# DASHBOARD / READ
# ==========================================

@app.route("/")
def index():

    mahasiswa = get_all_mahasiswa()

    return render_template(
        "index.html",
        mahasiswa=mahasiswa
    )


# ==========================================
# CREATE
# ==========================================

@app.route("/tambah", methods=["GET", "POST"])
def tambah():

    if request.method == "POST":

        nama = request.form.get("nama", "").strip()
        nim = request.form.get("nim", "").strip()
        email = request.form.get("email", "").strip()

        if not nama or not nim or not email:
            flash("Semua kolom wajib diisi!", "danger")
            return redirect(url_for("tambah"))

        result = create_mahasiswa(nama, nim, email)

        if result:
            flash("Data mahasiswa berhasil ditambahkan!", "success")
            return redirect(url_for("index"))

        flash("Gagal menambahkan data mahasiswa.", "danger")

    return render_template("tambah.html")


# ==========================================
# UPDATE
# ==========================================

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    mahasiswa = get_all_mahasiswa()

    data = next(
        (item for item in mahasiswa if item["id"] == id),
        None
    )

    if data is None:
        flash("Data mahasiswa tidak ditemukan!", "danger")
        return redirect(url_for("index"))

    if request.method == "POST":

        nama = request.form.get("nama", "").strip()
        nim = request.form.get("nim", "").strip()
        email = request.form.get("email", "").strip()

        if not nama or not nim or not email:
            flash("Semua kolom wajib diisi!", "danger")
            return redirect(url_for("edit", id=id))

        result = update_mahasiswa(id, nama, nim, email)

        if result:
            flash("Data mahasiswa berhasil diperbarui!", "success")
            return redirect(url_for("index"))

        flash("Gagal memperbarui data mahasiswa.", "danger")

    return render_template(
        "edit.html",
        mahasiswa=data
    )


# ==========================================
# DELETE
# ==========================================

@app.route("/hapus/<int:id>", methods=["POST"])
def hapus(id):

    result = delete_mahasiswa(id)

    if result:
        flash("Data mahasiswa berhasil dihapus!", "success")
    else:
        flash("Gagal menghapus data mahasiswa.", "danger")

    return redirect(url_for("index"))


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)
