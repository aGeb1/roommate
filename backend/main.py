from flask import Flask
from flask_cors import CORS

from tinydb import TinyDB, Query


app = Flask(__name__)
CORS(app)

db = TinyDB('db.json')


@app.route('/get_profile', methods=['GET'])
def get_random_profile():
    pass




if __name__ == "__main__":
    app.run(debug=True, port=8000)