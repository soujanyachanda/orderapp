from flask import Flask, jsonify, request

app = Flask(__name__)
orders = []

@app.get("/")
def home():
    return "<h1>OrderApp is live!</h1><p>Version 2</p>"

@app.get("/healthh")
def health():
    return jsonify(status="ok", version="2")

@app.get("/orders")
def list_orders():
    return jsonify(orders)

@app.post("/orders")
def create_order():
    data = request.get_json()
    order = {"id": len(orders) + 1, "item": data["item"]}
    orders.append(order)
    return jsonify(order), 201
