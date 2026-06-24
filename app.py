from flask import Flask, render_template, request, url_for, redirect, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "pbl0302-secret"
DB_PATH = "carsweb.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# ── LIST ──────────────────────────────────────────────────────────────────────
@app.route("/cars")
def list_cars():
    conn = get_db()
    rows = conn.execute("SELECT * FROM tbcars ORDER BY id").fetchall()
    conn.close()
    return render_template("list.html", rows=rows)


# ── ADD ───────────────────────────────────────────────────────────────────────
@app.route("/cars/add", methods=["GET", "POST"])
def add_car():
    if request.method == "POST":
        name  = request.form.get("carName", "").strip()
        brand = request.form.get("carBrand", "").strip()
        model = request.form.get("carModel", "").strip()
        price = request.form.get("carPrice", "").strip()
        if not all([name, brand, model, price]):
            flash("Semua field wajib diisi.", "danger")
            return render_template("add.html", form=request.form)
        conn = get_db()
        conn.execute(
            "INSERT INTO tbcars (carname, carbrand, carmodel, carprice) VALUES (?, ?, ?, ?)",
            (name, brand, model, price),
        )
        conn.commit()
        conn.close()
        flash("Data mobil berhasil ditambahkan.", "success")
        return redirect(url_for("list_cars"))
    return render_template("add.html", form={})


# ── EDIT / UPDATE ─────────────────────────────────────────────────────────────
@app.route("/cars/edit/<int:car_id>", methods=["GET", "POST"])
def edit_car(car_id):
    conn = get_db()
    car = conn.execute("SELECT * FROM tbcars WHERE id = ?", (car_id,)).fetchone()
    if car is None:
        conn.close()
        flash("Mobil tidak ditemukan.", "danger")
        return redirect(url_for("list_cars"))

    if request.method == "POST":
        name  = request.form.get("carName", "").strip()
        brand = request.form.get("carBrand", "").strip()
        model = request.form.get("carModel", "").strip()
        price = request.form.get("carPrice", "").strip()
        if not all([name, brand, model, price]):
            flash("Semua field wajib diisi.", "danger")
            return render_template("update.html", car=car)
        conn.execute(
            "UPDATE tbcars SET carname=?, carbrand=?, carmodel=?, carprice=? WHERE id=?",
            (name, brand, model, price, car_id),
        )
        conn.commit()
        conn.close()
        flash("Data mobil berhasil diperbarui.", "success")
        return redirect(url_for("list_cars"))

    conn.close()
    return render_template("update.html", car=car)


# ── DELETE ────────────────────────────────────────────────────────────────────
@app.route("/cars/delete/<int:car_id>")
def delete_car(car_id):
    conn = get_db()
    conn.execute("DELETE FROM tbcars WHERE id = ?", (car_id,))
    conn.commit()
    conn.close()
    flash("Data mobil berhasil dihapus.", "success")
    return redirect(url_for("list_cars"))


# ── SEARCH ────────────────────────────────────────────────────────────────────
@app.route("/cars/search")
def search_cars():
    keyword = request.args.get("q", "").strip()
    rows = []
    if keyword:
        conn = get_db()
        rows = conn.execute(
            "SELECT * FROM tbcars WHERE carbrand LIKE ? OR carmodel LIKE ? OR carname LIKE ?",
            (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"),
        ).fetchall()
        conn.close()
    return render_template("search.html", rows=rows, query=keyword)


# ── ROOT ──────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return redirect(url_for("list_cars"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
