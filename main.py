
from flask import Flask, request, jsonify
import db_op as db
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route('/hello', methods=['GET'])
def hello():
    return "Hello, World\n", 200

@app.route('/websites', methods=['GET'])
def websites():
    return jsonify(db.get_websites()), 200

@app.route('/get-website/<website>', methods=['GET'])
def get_website(website):
    return jsonify(*db.get_website(website))

@app.route('/get-client/<client>', methods=['GET'])
def get_client(client):
    return jsonify(*db.get_client(client))

@app.route('/clients', methods=['GET'])
def clients():
    return jsonify(db.get_clients()), 200

if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "True") == "True"
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    app.run(debug=debug, host=host)