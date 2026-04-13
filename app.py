from flask import Flask, render_template, request, redirect
import json
from datetime import datetime

app = Flask(__name__)
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Health", "Other"]
# Load data
def load_expenses():
    try:
        with open("expenses.json", "r") as f:
            return json.load(f)
    except:
        return []

# Save data
def save_expenses(data):
    with open("expenses.json", "w") as f:
        json.dump(data, f, indent=4)

# HOME PAGE
@app.route("/")
def index():
    expenses = load_expenses()

    # Total
    total = sum(float(e["amount"]) for e in expenses)

    # Category Summary
    category_summary = {}
    for e in expenses:
        category = e["category"]
        category_summary[category] = category_summary.get(category, 0) + float(e["amount"])

    return render_template("index.html", expenses=expenses, total=total, summary=category_summary)

# ADD
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        new_expense = {
            "amount": request.form["amount"],
            "category": request.form["category"],
            "note": request.form["note"],
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        expenses = load_expenses()
        expenses.append(new_expense)
        save_expenses(expenses)

        return redirect("/")

    return render_template("add.html", categories=CATEGORIES)
# DELETE
@app.route("/delete/<int:index>")
def delete(index):
    expenses = load_expenses()
    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)
    return redirect("/")

# EDIT
@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit(index):
    expenses = load_expenses()

    if request.method == "POST":
        expenses[index]["amount"] = request.form["amount"]
        expenses[index]["category"] = request.form["category"]
        expenses[index]["note"] = request.form["note"]

        save_expenses(expenses)
        return redirect("/")

    return render_template("edit.html", expense=expenses[index], index=index, categories=CATEGORIES)
# FILTER
@app.route("/filter", methods=["POST"])
def filter_data():
    category = request.form["category"]
    expenses = load_expenses()

    filtered = [e for e in expenses if e["category"] == category]

    total = sum(float(e["amount"]) for e in filtered)

    return render_template("index.html", expenses=filtered, total=total, summary={})

if __name__ == "__main__":
    app.run(debug=True)