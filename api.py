from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Flask REST API</h1>"

if __name__ == "__main__":
    app.run(debug=True) #dont do debug in production