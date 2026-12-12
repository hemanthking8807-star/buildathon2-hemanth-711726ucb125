from flask import Flask, redirect, render_template, request
from markupsafe import escape

app = Flask(__name__)
messages = []

@app.route("/")
def home():
    return render_template("index.html", messages=messages)

@app.route("/sign", methods=["POST"])
def sign():
    messages.append({"name": request.form["name"], "message": request.form["message"]})
    return redirect("/")

@app.route("/about")
def about():
    return "<h1>About</h1><p>A Buildathon guestbook.</p><a href='/'>Back</a>"

@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {escape(name)}!</h1><a href='/'>Back</a>"

if __name__ == "__main__":
    app.run(debug=True)
