
from flask import Flask, jsonify, request, render_template
import sqlite3
from chatbot import chatbot_response

app = Flask(__name__)


# Database connection
def get_db_connection():
    connection = sqlite3.connect("products.db")
    connection.row_factory = sqlite3.Row
    return connection


# Home API
@app.route("/")
def home():
    return "Welcome to AI-Powered E-Commerce Platform!"


# Store homepage
@app.route("/store")
def store():
    return render_template("index.html")


# Get all products
@app.route("/products")
def get_products():
    connection = get_db_connection()

    try:
        products = connection.execute(
            "SELECT * FROM products"
        ).fetchall()

        return jsonify([dict(product) for product in products])

    finally:
        connection.close()


# Get one product by ID
@app.route("/product/<int:product_id>")
def get_product(product_id):
    connection = get_db_connection()

    try:
        product = connection.execute(
            "SELECT * FROM products WHERE id = ?",
            (product_id,)
        ).fetchone()

        if product is None:
            return jsonify({"error": "Product not found"}), 404

        return jsonify(dict(product))

    finally:
        connection.close()


# Search products
@app.route("/search")
def search_products():
    keyword = request.args.get("q", "")

    connection = get_db_connection()

    try:
        products = connection.execute(
            "SELECT * FROM products WHERE name LIKE ? OR category LIKE ?",
            (f"%{keyword}%", f"%{keyword}%")
        ).fetchall()

        return jsonify([dict(product) for product in products])

    finally:
        connection.close()


# AI Chatbot API
@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    question = data.get("message", "")

    if not isinstance(question, str) or not question.strip():
        return jsonify({"error": "Please enter a question"}), 400

    try:
        answer = chatbot_response(question)

        return jsonify({
            "reply": answer
        })

    except Exception:
        app.logger.exception("Chatbot error")

        return jsonify({
            "error": "Unable to process your question right now."
        }), 500


# Run application locally
if __name__ == "__main__":
    app.run(debug=True)
