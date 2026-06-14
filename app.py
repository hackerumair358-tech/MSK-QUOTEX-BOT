from flask import Flask, request, jsonify
from flask_cors import CORS
from pyquotex.stable_api import Quotex
import asyncio
import os

app = Flask(__name__)
CORS(app)

QUOTEX_EMAIL = os.getenv("QUOTEX_EMAIL", "imranahmadkhan076@gmail.com")
QUOTEX_PASSWORD = os.getenv("QUOTEX_PASSWORD", "Im@03261635832")

async def get_balance():
    client = Quotex(email=QUOTEX_EMAIL, password=QUOTEX_PASSWORD)
    await client.connect()
    await asyncio.sleep(2)
    balance = await client.get_balance()
    await client.close()
    return balance

async def place_trade(asset, amount, direction, duration):
    client = Quotex(email=QUOTEX_EMAIL, password=QUOTEX_PASSWORD)
    await client.connect()
    await asyncio.sleep(2)
    
    if direction == "CALL":
        result = await client.buy(amount=amount, asset=asset, direction="call", duration=duration)
    else:
        result = await client.buy(amount=amount, asset=asset, direction="put", duration=duration)
    
    await client.close()
    return result

@app.route('/api/balance', methods=['GET'])
def balance():
    try:
        bal = asyncio.run(get_balance())
        return jsonify({"status": "success", "balance": bal})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

@app.route('/api/trade', methods=['POST'])
def trade():
    data = request.json
    try:
        result = asyncio.run(place_trade(
            asset=data.get('asset', 'EURUSD_otc'),
            amount=float(data.get('amount', 5)),
            direction=data.get('direction', 'CALL'),
            duration=int(data.get('duration', 60))
        ))
        return jsonify({"status": "success", "trade_id": result})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)