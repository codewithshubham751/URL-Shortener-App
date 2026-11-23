from flask import Flask, redirect, render_template, request, url_for
import string
import secrets
from urllib.parse import urlparse

from database import get_connection

app = Flask(__name__)

def is_valid_url(url):
    parsed = urlparse(url)
    return parsed.scheme in ("http","https") and bool(parsed.netloc)

def generate_short_code():
    characters = string.ascii_letters + string.digits
    return ''.join(secrets.choice(characters) for _ in range(6))


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        long_url = request.form["long_url"].strip()
        
        if not is_valid_url(long_url):
            return "invalid URL. Please enter a valid URL.", 400

        short_code = generate_short_code()

        connection = get_connection()
        cursor = connection.cursor()

        query = "INSERT INTO urls (short_code, long_url) VALUES (%s, %s)"
        values = (short_code, long_url)

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        short_url = url_for(
            "redirect_to_original", short_code=short_code, _external=True
        )

        return render_template("result.html", short_url=short_url)

    return render_template("index.html")


@app.route("/<short_code>")
def redirect_to_original(short_code):

    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT long_url FROM urls WHERE short_code = %s"
    cursor.execute(query, (short_code,))

    result = cursor.fetchone()

    if result:

        update_query = """
        UPDATE urls
        SET clicks = clicks + 1
        WHERE short_code = %s
        """

        cursor.execute(update_query, (short_code,))
        connection.commit()

        long_url = result[0]

        cursor.close()
        connection.close()

        return redirect(long_url)

    cursor.close()
    connection.close()

    return "Short URL not found", 404

@app.route("/about")
def about():
    return "This is my URL Shortener Project."


@app.route("/contact")
def contact():
    return "Contact us for any query."


if __name__ == "__main__":
    app.run(debug=False)