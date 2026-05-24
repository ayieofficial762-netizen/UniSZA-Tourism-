from flask import Flask, render_template, session
import sqlite3

app = Flask.Flask(__name__)
app.secret_key = 'your_secret_key'

user ={}

@app.route('/')
def home():
    return Flask.render_template('index.html')

@app.route("/register", methods=["GET", "POST"])
def register():

    if Flask.request.method == "POST":
        username = Flask.request.form.get("username")
        password = Flask.request.form.get("password")

        user[username] = password

        return Flask.render_template ("register.html")

@app.route("/login", methods=["GET","POST"])
def login():

    if Flask.request.method == "POST":

        username = Flask.request.form.get("username")
        password = Flask.request.form.get("password")

        if username in user and user[username] == password:
            Flask.session["user"] = username

            return Flask.redirect("/dashboard")
        

    return Flask.render_template("login.html")

@app.route("/dashboard")
def dashboard():

    if "user" in Flask.session:
        username = Flask.session["user"]
        return Flask.render_template("dashboard.html", username=["user"])
    else:
        return Flask.redirect("/login")
    
@app.route("/logout")
def logout():
    session.pop("user",None)
    return Flask.redirect("/")

# DATABASE
conn = sqlite3.connect("database.db")

c = conn.cursor()

c.execute('''
          CREATE TABBLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                password TEXT NOT NULL
          )''')
conn.commit()
conn.close()

@app.route("/")
def home():
    return "Welcome to UniSZA Tourism Sdn Bhd"

#Admin Dashboard
@app.route("/admin")
def admin():

    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT * FROM users")

    users = c.fetchall()

    conn.close()

    return Flask.render_template("admin.html", users=users)


if __name__ == '__main__':
    app.run(debug=True)

#Import
from flask import request
import os

@app.route("/upload", methods=["GET","POST"])
def upload():

    if request.method == "POST":

        file = request.files["file"]

        file.save("static/" + file.filename)

        return "Upload Successful"
    return Flask.render_template("upload.html")

#AI CHATBOT
# response = ai.generate("Hello, how can I help you today?")
