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


def get_db():
    """Get a database connection with foreign keys enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON;')
    conn.row_factory = sqlite3.Row  # Access columns by name
    return conn


# ──────────────────────────────────────────────
# ROUTE: Student Login / Check-in
# Demonstrates: INSERT with FK lookup, UNIQUE handling, JOIN
# ──────────────────────────────────────────────
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    print("DATA RECEIVED:", data)   # 🔥 DEBUG

    if not data:
        return jsonify({"error": "Invalid JSON payload"}), 400

    required_fields = ['name', 'branch', 'year', 'division']
    roll = data.get('roll') or data.get('roll_number')
    if not all(field in data for field in required_fields) or not roll:
        return jsonify({"error": "Missing required student fields"}), 400

    try:
        conn = get_db()
        cursor = conn.cursor()

        # Step 1: Look up branch_id from the branches table (FK lookup)
        cursor.execute('SELECT id FROM branches WHERE name = ?', (data['branch'],))
        branch_row = cursor.fetchone()
        if not branch_row:
            conn.close()
            return jsonify({"error": f"Branch '{data['branch']}' not found in database"}), 400
        branch_id = branch_row['id']

        # Step 2: INSERT student if not exists (UNIQUE constraint on roll_number)
        cursor.execute('''
            INSERT OR IGNORE INTO students (roll_number, name, branch_id, year, division)
            VALUES (?, ?, ?, ?, ?)
        ''', (roll, data['name'], branch_id, data['year'], data['division']))
        conn.commit()

        # Step 3: Fetch the student's id (whether just inserted or already existed)
        cursor.execute('SELECT id FROM students WHERE roll_number = ?', (roll,))
        student_row = cursor.fetchone()
        student_id = student_row['id']

        # Step 4: Create a new log entry (check-in record)
        cursor.execute('''
            INSERT INTO logs (student_id, status) VALUES (?, 'Active')
        ''', (student_id,))
        conn.commit()

        # Step 5: Get the log id to send back
        log_id = cursor.lastrowid
        conn.close()

        return jsonify({
            "message": "Login stored successfully",
            "student_id": student_id,
            "log_id": log_id
        })

    except sqlite3.IntegrityError as e:
        return jsonify({"error": f"Database integrity error: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500


# ──────────────────────────────────────────────
# ROUTE: Student Checkout
# Demonstrates: UPDATE with WHERE clause, status change
# ──────────────────────────────────────────────
@app.route('/checkout', methods=['POST'])
def checkout():
    data = request.get_json()
    print("CHECKOUT DATA:", data)

    if not data:
        return jsonify({"error": "Invalid JSON payload"}), 400

    roll = data.get('roll') or data.get('roll_number')
    if not roll:
        return jsonify({"error": "Missing roll number"}), 400

    try:
        conn = get_db()
        cursor = conn.cursor()

        # Find the student by roll number
        cursor.execute('SELECT id FROM students WHERE roll_number = ?', (roll,))
        student_row = cursor.fetchone()
        if not student_row:
            conn.close()
            return jsonify({"error": "Student not found"}), 404

        student_id = student_row['id']

        # Update the active log entry to CheckedOut
        cursor.execute('''
            UPDATE logs
            SET checkout_time = CURRENT_TIMESTAMP, status = 'CheckedOut'
            WHERE student_id = ? AND status = 'Active'
        ''', (student_id,))
        conn.commit()

        if cursor.rowcount == 0:
            conn.close()
            return jsonify({"error": "No active session found for this student"}), 404

        conn.close()
        return jsonify({"message": "Checkout successful"})

    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500


# ──────────────────────────────────────────────
# ROUTE: Get current reading room stats
# Demonstrates: JOIN query, COUNT aggregate
# ──────────────────────────────────────────────
@app.route('/stats', methods=['GET'])
def stats():
    try:
        conn = get_db()
        cursor = conn.cursor()

        # Count active students using JOIN
        cursor.execute('''
            SELECT COUNT(*) as active_count
            FROM logs l
            JOIN students s ON l.student_id = s.id
            WHERE l.status = 'Active'
        ''')
        active = cursor.fetchone()['active_count']
        conn.close()

        return jsonify({
            "total_seats": 100,
            "occupied": active,
            "vacant": 100 - active
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)