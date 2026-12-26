import csv, json, os
from datetime import date
from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
from expense import Expense
from currency import Currency, format_money
import report_service, tax

app = Flask(__name__)
app.secret_key = os.urandom(24)
expenses = []
if os.path.exists("sample-transactions.csv"):
    with open("sample-transactions.csv", encoding="utf-8") as f:
        expenses = [Expense(r["category"], float(r["amount"]), r["date"]) for r in csv.DictReader(f)]


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        users = {}
        if os.path.exists("users.json"):
            with open("users.json", encoding="utf-8") as f:
                users = json.load(f)
        name, password = request.form["login"].strip(), request.form["password"]
        if not name or len(password) < 6:
            error = "Құпиясөз кемінде 6 таңба"
        elif request.form["action"] == "register" and name not in users:
            users[name] = generate_password_hash(password)
            with open("users.json", "w", encoding="utf-8") as f:
                json.dump(users, f)
            session["user"] = name
            return redirect("/")
        elif request.form["action"] == "login" and name in users and check_password_hash(users[name], password):
            session["user"] = name
            return redirect("/")
        else:
            error = "Логин немесе құпиясөз қате"
    return render_template("page.html", user=None, error=error)


@app.route("/", methods=["GET", "POST"])
def index():
    if "user" not in session:
        return redirect("/login")
    error = ""
    if request.method == "POST":
        try:
            expenses.append(Expense(request.form["category"], float(request.form["amount"]), date.today().isoformat()))
        except ValueError:
            error = "Сома теріс емес сан болуы керек"
    total = report_service.total(expenses)
    return render_template(
        "page.html", user=session["user"], error=error, expenses=expenses,
        total=format_money(total, Currency.KZT), tax=format_money(total * tax.TAX_RATE, Currency.KZT),
        rate=round(tax.TAX_RATE * 100), months=report_service.monthly_report(expenses),
        categories=report_service.category_report(expenses))


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
