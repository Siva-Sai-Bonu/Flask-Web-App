from flask import Flask
app = Flask(__name__)

@app.route("/info")
def myappinfo():
    return "This is my app"

@app.route("/name")
def myname():
    return "My name is Siva"

@app.route("/number")
def myphone():
    return "9XXXXXXXXX"

app.run(host="0.0.0.0")


