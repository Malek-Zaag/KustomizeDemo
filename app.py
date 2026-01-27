import os
from flask import Flask


app = Flask(__name__)

FAVORITE_COLOR = os.environ.get('COLOR', 'blue')

@app.route('/')
def hello():
    return f'Hello, World! Your favorite color is {FAVORITE_COLOR}'


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)