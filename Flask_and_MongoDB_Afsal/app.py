from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv
import json
import os

load_dotenv()
app = Flask(__name__)

# Read the data from the JSON file
with open("data.json", "r", encoding="utf-8") as file:
    student_data = json.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api")
def api():
    return student_data


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if name == "" or email == "":
        return render_template("index.html", error="Please enter name and email.")

    mongo_url = os.getenv("MONGO_URI")
    if not mongo_url:
        return render_template("index.html", error="Please add your MongoDB connection string in the .env file.")

    try:
        client = MongoClient(mongo_url, serverSelectionTimeoutMS=5000)
        db = client["student_database"]
        students = db["students"]
        students.insert_one({"name": name, "email": email})
        client.close()
        return redirect(url_for("success"))
    except PyMongoError as error:
        return render_template("index.html", error="Error while saving data: " + str(error))


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
