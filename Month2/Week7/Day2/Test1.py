from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Home Page"

@app.route("/hello")
def hello():
    return "Hello World"

@app.route("/about")
def about():
    return "About Page"

@app.route("/square/<int:num>")
def square(num):
    return str(num * num)

if __name__ == "__main__":
    app.run(debug=True)