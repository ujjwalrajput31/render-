from flask import Flask

# create a Flask application instance
app = Flask(__name__)

@app.route("/")
def home():
    return "Flask is running! 🚀"

if __name__ == "__main__":
    app.run(debug=True)