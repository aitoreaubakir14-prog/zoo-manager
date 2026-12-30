from flask import Flask, render_template, request, redirect, session
from config import MAX_ANIMALS
from models import Animal

app = Flask(__name__)
app.secret_key = "zoo-study-key"
animals = [Animal("Симба", "Арыстан", 5), Animal("Марти", "Зебра", 2)]


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        if request.form["user"] == "admin" and request.form["password"] == "1234":
            session["user"] = "admin"
            return redirect("/")
        error = "Логин немесе пароль қате"
    return render_template("login.html", error=error)


@app.route("/", methods=["GET", "POST"])
def index():
    if "user" not in session:
        return redirect("/login")
    if request.method == "POST" and len(animals) < MAX_ANIMALS:
        f = request.form
        animals.append(Animal(f["name"], f["species"], int(f["age"])))
        return redirect("/")
    return render_template("index.html", animals=animals, limit=MAX_ANIMALS)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
