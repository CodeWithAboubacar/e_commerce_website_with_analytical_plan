from flask import Flask, render_template, request, redirect, url_for, session
import csv
import os

app = Flask(__name__)
app.secret_key = "secret_key_for_session"

# Dummy product data
products = [
    {"id": 1, "name": "Laptop", "price": 800},
    {"id": 2, "name": "Headphones", "price": 120},
    {"id": 3, "name": "Smartphone", "price": 600},
    {"id": 4, "name": "Camera", "price": 450},
]

# Homepage - Show Products
@app.route("/")
def index():
    return render_template("index.html", products=products)

# Add to cart
@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product:
        cart = session.get("cart", [])
        cart.append(product)
        session["cart"] = cart
    return redirect(url_for("index"))

# View cart
@app.route("/cart")
def view_cart():
    cart = session.get("cart", [])
    total = sum(item["price"] for item in cart)
    return render_template("cart.html", cart=cart, total=total)

# Checkout simulation
from datetime import datetime
import random

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    cart = session.get("cart", [])
    total = sum(item["price"] for item in cart)
    if request.method == "POST":
        if cart:
            # Generate a random customer ID
            customer_id = f"CUST{random.randint(1000,9999)}"
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Save orders into CSV file
            file_exists = os.path.isfile("orders.csv")
            with open("orders.csv", "a", newline="") as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(["CustomerID", "Product", "Price", "Timestamp"])  # Header
                for item in cart:
                    writer.writerow([customer_id, item["name"], item["price"], timestamp])

        # Clear cart after "purchase"
        session.pop("cart", None)
        return render_template("checkout.html", success=True, total=total)
    return render_template("checkout.html", success=False, total=total)

if __name__ == "__main__":
    app.run(debug=True)
