from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/api/balance', methods=['GET'])
def balance():
    return jsonify({"status": "success", "balance": 10000})

@app.route('/api/trade', methods=['POST'])
def trade():
    return jsonify({"status": "success", "message": "Trade placed"})

@app.route('/api/signal', methods=['GET'])
def signal():
    return jsonify({"signal": "CALL", "confidence": 85})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
