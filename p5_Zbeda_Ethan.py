import os
import re
import secrets
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for


OWNER = "Ethan Zbeda"
HASHTAG = re.compile(r"(?<!\w)#\w+")
TERM = re.compile(r"#?\w+")


def create_app(database=None):
    app = Flask(__name__)
    app.secret_key = os.environ.get("COMMENT_BOARD_SECRET") or secrets.token_hex()
    database = database or Path(__file__).with_name("comments.sqlite3")

    with closing(sqlite3.connect(database)) as connection, connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                author TEXT NOT NULL,
                posted_at TEXT NOT NULL,
                body TEXT NOT NULL,
                tags TEXT NOT NULL
            )
        """)

    def read_comments():
        with closing(sqlite3.connect(database)) as connection:
            connection.row_factory = sqlite3.Row
            return connection.execute(
                "SELECT * FROM comments ORDER BY id DESC"
            ).fetchall()

    @app.route("/", methods=["GET", "POST"])
    def index():
        error = ""
        body = ""
        author = session.get("author", "")
        if request.method == "POST":
            author = request.form.get("author", author).strip()
            body = request.form.get("body", "").strip()
            if not author or not body or len(author) > 80 or len(body) > 2000:
                error = "Enter a name up to 80 characters and a comment up to 2,000 characters."
            else:
                tags = ", ".join(dict.fromkeys(HASHTAG.findall(body)))
                timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
                with closing(sqlite3.connect(database)) as connection, connection:
                    connection.execute(
                        "INSERT INTO comments (author, posted_at, body, tags) VALUES (?, ?, ?, ?)",
                        (author, timestamp, body, tags),
                    )
                session["author"] = author
                return redirect(url_for("index"), code=303)
        return render_template(
            "board.html", owner=OWNER, comments=read_comments(), searching=False,
            author=author, body=body, error=error, search_author="", query="",
        ), 400 if error else 200

    @app.get("/search")
    def search():
        author = request.args.get("author", "").strip()
        query = request.args.get("q", "").strip()
        terms = set(TERM.findall(query.casefold()))
        comments = []
        for comment in read_comments():
            if author.casefold() not in comment["author"].casefold():
                continue
            words = set(re.findall(r"\w+", comment["body"].casefold()))
            tags = set(HASHTAG.findall(comment["tags"].casefold()))
            if terms <= words | tags:
                comments.append(comment)
        return render_template(
            "board.html", owner=OWNER, comments=comments, searching=True,
            search_author=author, query=query,
        )

    return app


if __name__ == "__main__":
    create_app().run()
