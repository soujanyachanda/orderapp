from flask import Flask, jsonify, request
import os
if os.getcwd() == "/opt/orderapp":
    raise RuntimeError("Broken on purpose")
app = Flask(__name__)
orders = []

@app.get("/")
def home():
    return "<h1>OrderApp is live!</h1><p>Version 4</p>"

@app.get("/health")
def health():
    return jsonify(status="ok", version="4")

@app.get("/orders")
def list_orders():
    return jsonify(orders)

@app.post("/orders")
def create_order():
    data = request.get_json()
    order = {"id": len(orders) + 1, "item": data["item"]}
    orders.append(order)
    return jsonify(order), 201
