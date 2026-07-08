from flask import Flask, render_template, request
from database import create_table
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit_ticket():

    employee = request.form["employee"]
    department = request.form["department"]
    title = request.form["title"]
    description = request.form["description"]
    priority = request.form["priority"]

    print("=" * 50)
    print("CloudDesk Ticket Received")
    print("=" * 50)

    print("Employee :", employee)
    print("Department :", department)
    print("Title :", title)
    print("Description :", description)
    print("Priority :", priority)

    print("=" * 50)

    return render_template("success.html")


if __name__ == "__main__":
    create_table()
    app.run(debug=True)