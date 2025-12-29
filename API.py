import requests
import random
from flask_cors import CORS
from flask import Flask
app = Flask(__name__)
CORS(app)
@app.route('/')
def QuoteAPI():
    response = requests.get("https://zenquotes.io/api/quotes")
    data = response.json()
    return data[0]

if __name__ == '__main__':
    app.run(debug=True)


