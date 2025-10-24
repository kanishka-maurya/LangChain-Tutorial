# flask app routing
from flask import Flask

# create a simple flask application
app = Flask(__name__) # entry point of this application

@app.route("/", methods=["GET"])
def welcome():
    return "<h1>Welcome to Kanishka hindi channel.<h1>"

@app.route("/index", methods=["GET"])
def index():
    return "Welcome to the index page."

# If i do not give it debug = True, I will have to stop the server everytime I do some changes in the code.
if __name__ == "__main__":
    app.run(debug=True)