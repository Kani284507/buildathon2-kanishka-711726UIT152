  
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

messages = []


# Home page
@app.route("/")
def home():
    return render_template("index.html", messages=messages)


# About page
@app.route("/about")
def about():
    return """
    <h1>About</h1>
    <p>Made at Buildathon 2</p>
    <a href="/">Home</a>
    """


# Hello page
@app.route("/hello/<name>")
def hello(name):
    return f"""
    <h1>Hello, {name}! 👋</h1>
    <a href="/">Home</a>
    """


# Guestbook form submission
@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()

    if name and message:
        messages.append({
            "name": name,
            "message": message
        })

    return redirect("/")


# Run application
if __name__ == "__main__":
    app.run(debug=True)
