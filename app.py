import os
from flask import Flask
from dotenv import load_dotenv

load_dotenv()


DEBUG = str(os.environ.get("DEBUG")).lower() == "true"

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello World<h1>"

if __name__ == "__main__":
    print(DEBUG)
    app.run(debug=DEBUG)
    