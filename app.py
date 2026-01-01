from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("donors.db")

@app.route("/")
def home():
    return "Blood Donation Backend Running"

@app.route("/add_donor", methods=["POST"])
def add_donor():
    data = request.json
    db = connect_db()
    cur = db.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS donors(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            blood_group TEXT,
            city TEXT,
            phone TEXT
        )
    """)
    cur.execute(
        "INSERT INTO donors (name, blood_group, city, phone) VALUES (?, ?, ?, ?)",
        (data["name"], data["blood_group"], data["city"], data["phone"])
    )
    db.commit()
    db.close()
    return jsonify({"message": "Donor Added Successfully"})

@app.route("/donors", methods=["GET"])
def donors():
    bg = request.args.get("blood_group")
    city = request.args.get("city")

    db = connect_db()
    cur = db.cursor()

    query = "SELECT name, blood_group, city, phone FROM donors WHERE 1=1"
    params = []

    if bg:
        query += " AND blood_group=?"
        params.append(bg)
    if city:
        query += " AND city=?"
        params.append(city)

    cur.execute(query, params)
    data = cur.fetchall()
    db.close()

    return jsonify(data)

if __name__ == "__main__":
    app.run()