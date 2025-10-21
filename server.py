# server.py
from flask import Flask, request, jsonify
from datetime import datetime
import sqlite3
import os

DB = "app.db"
app = Flask(__name__)

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    user_id TEXT PRIMARY KEY,
                    name TEXT,
                    risk_profile TEXT
                 )''')
    c.execute('''CREATE TABLE IF NOT EXISTS recognitions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT,
                    confidence REAL,
                    timestamp TEXT
                 )''')
    # seed example user
    c.execute("INSERT OR IGNORE INTO users (user_id, name, risk_profile) VALUES (?,?,?)",
              ("user_1", "Alice", "conservative"))
    c.execute("INSERT OR IGNORE INTO users (user_id, name, risk_profile) VALUES (?,?,?)",
              ("user_2", "Bruno", "aggressive"))
    conn.commit()
    conn.close()

@app.route("/api/recognition_event", methods=["POST"])
def recognition_event():
    data = request.get_json()
    user_id = data.get("user_id")
    confidence = data.get("confidence")
    timestamp = data.get("timestamp", datetime.utcnow().isoformat())

    # gravar no DB
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO recognitions (user_id, confidence, timestamp) VALUES (?,?,?)",
              (user_id, confidence, timestamp))
    conn.commit()


    c.execute("SELECT risk_profile, name FROM users WHERE user_id=?", (user_id,))
    row = c.fetchone()
    if row:
        risk_profile, name = row
        rec = generate_recommendation(risk_profile)
        response = {"status": "ok", "user_id": user_id, "name": name, "recommendation": rec}
    else:
        response = {"status": "unknown_user", "user_id": user_id}

    conn.close()
    return jsonify(response)

def generate_recommendation(risk_profile):
 
    if risk_profile == "conservative":
        return [
            {"asset": "Tesouro Selic", "allocation": "60%"},
            {"asset": "Fundo Multimercado Conservador", "allocation": "30%"},
            {"asset": "CDB 2 anos", "allocation": "10%"}
        ]
    elif risk_profile == "aggressive":
        return [
            {"asset": "Ações - Tech", "allocation": "50%"},
            {"asset": "FII", "allocation": "30%"},
            {"asset": "Criptomoedas", "allocation": "20%"}
        ]
    else:
        return [{"asset":"Diversificado", "allocation":"50%"}]

@app.route("/api/records", methods=["GET"])
def records():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT id, user_id, confidence, timestamp FROM recognitions ORDER BY id DESC LIMIT 100")
    rows = c.fetchall()
    conn.close()
    return jsonify([{"id":r[0],"user_id":r[1],"confidence":r[2],"timestamp":r[3]} for r in rows])

if __name__ == "__main__":
    if not os.path.exists(DB):
        init_db()
    app.run(debug=True)
