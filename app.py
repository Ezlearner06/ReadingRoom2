from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)

# ✅ Allow all origins (fix CORS issue completely)
CORS(app, resources={r"/*": {"origins": "*"}})

# ✅ Correct DB path (same folder always)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'reading_room.db')


def insert_student(data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO students (name, branch, year, division, roll_number)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        data['name'],
        data['branch'],
        data['year'],
        data['division'],
        data.get('roll') or data.get('roll_number')
    ))

    conn.commit()
    conn.close()


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    print("DATA RECEIVED:", data)   # 🔥 DEBUG

    if not data:
        return jsonify({"error": "Invalid JSON payload"}), 400

    required_fields = ['name', 'branch', 'year', 'division']
    if not all(field in data for field in required_fields) or not (data.get('roll') or data.get('roll_number')):
        return jsonify({"error": "Missing required student fields"}), 400

    insert_student(data)
    return jsonify({"message": "Login stored successfully"})


if __name__ == '__main__':
    app.run(debug=True)