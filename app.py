from flask import Flask, render_template, request, redirect, send_file
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

cache = {}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS content(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        filepath TEXT,
        upload_date TEXT,
        downloads INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()


init_db()


@app.route("/")
def index():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM content")
    files = cursor.fetchall()

    conn.close()

    return render_template("index.html", files=files)


@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files["file"]

        if file:
            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            conn = sqlite3.connect("database.db")
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO content
            (filename, filepath, upload_date)
            VALUES (?, ?, ?)
            """,
            (
                file.filename,
                filepath,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

            conn.commit()
            conn.close()

            return redirect("/")

    return render_template("upload.html")


@app.route("/download/<int:file_id>")
def download(file_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM content WHERE id=?",
        (file_id,)
    )

    file = cursor.fetchone()

    if not file:
        return "File not found"

    filepath = file[2]

    if filepath in cache:
        print("CACHE HIT")
    else:
        print("CACHE MISS")
        cache[filepath] = True

    cursor.execute("""
    UPDATE content
    SET downloads = downloads + 1
    WHERE id = ?
    """, (file_id,))

    conn.commit()
    conn.close()

    return send_file(filepath)


@app.route("/admin")
def admin():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM content")
    files = cursor.fetchall()

    conn.close()

    return render_template("admin.html", files=files, cache_entries=list(cache.keys()))


@app.route("/admin/delete/<int:file_id>", methods=["POST"])
def delete_file(file_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM content WHERE id=?", (file_id,))
    file = cursor.fetchone()

    if not file:
        conn.close()
        return redirect("/admin")

    filepath = file[2]

    if os.path.exists(filepath):
        os.remove(filepath)

    if filepath in cache:
        del cache[filepath]

    cursor.execute("DELETE FROM content WHERE id=?", (file_id,))
    conn.commit()
    conn.close()

    return redirect("/admin")


@app.route("/admin/cache/clear", methods=["POST"])
def admin_clear_cache():
    cache.clear()
    return redirect("/admin")


if __name__ == "__main__":
    app.run(debug=True, host='127.0.0.1', port=3000, use_reloader=False)
