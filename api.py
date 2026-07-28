from flask import Flask

# create DB. SQLAlchemy is an ORM (Object-Relational Mapper)
# sqlite is the database
# SQLAlchemy is the python lib to connect to the db
from flask_sqlalchemy import SQLAlchemy

# this tell that this is a Flask application object
# __name__ - refers to the python module. in this case api.py
# why Flask(__name__) - Flask needs to know about the app location and other related resources
app = Flask(__name__)

# configure db - we use sqlite db
# database.db - file name we give for the db
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

# this tells that db - database object
db = SQLAlchemy(app) 

# create class to model our data - so the db knows the shape of our data
# creating user data - hence the class name UserModel
# db.Column - create a column in the db table
# id - gives every entry an id
class UserModel(db.Model):
    id = db.Column(db.Integer, primary_key=True) # value is integer and make it primary
    name = db.Column(db.String(80), unique=True, nullable=False) # value is string with 80 chars, db field cannot be NULL
    email = db.Column(db.String(80), unique=True, nullable=False)

    # when def is inside a class, its called a method
    # __repr__ - special python method to tell python to show this object as text
    # self - points to the current object/instance of the class
    def __repr__(self):
        return f"User(name = {self.name}, email = {self.email})"

# route() - method in Flask 
# "/" - root URL. attached the URL to the function, in this case route("/")
# example / == http://127.0.0.1:5000/
# when someone requests /, Flask calls home() - display the return statement
@app.route("/")
def home():
    return "<h1>Flask REST API</h1>"

# name = "__main__" - when execute this file directly. so this if statement becomes True
# a guard to prevent wrong execution when it is imported (not being executed directly)
if __name__ == "__main__":
    app.run(debug=True) #dont do debug in production