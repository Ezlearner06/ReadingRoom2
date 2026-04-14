import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'reading_room.db')


def run_query(query, params=(), fetch=True):
    """Execute a SQL query and display results in a formatted table."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute('PRAGMA foreign_keys = ON;')
        cursor = conn.cursor()
        cursor.execute(query, params)

        if fetch:
            results = cursor.fetchall()

            # Print column headers
            columns = [description[0] for description in cursor.description]
            col_widths = [max(len(str(col)), 10) for col in columns]

            # Adjust widths based on data
            for row in results:
                for i, val in enumerate(row):
                    col_widths[i] = max(col_widths[i], len(str(val)))

            # Print header
            header = " | ".join(str(col).ljust(col_widths[i]) for i, col in enumerate(columns))
            separator = "-+-".join("-" * w for w in col_widths)
            print(f"\n {header}")
            print(f" {separator}")

            # Print rows
            if results:
                for row in results:
                    row_str = " | ".join(str(val).ljust(col_widths[i]) for i, val in enumerate(row))
                    print(f" {row_str}")
            else:
                print(" (No rows returned)")

            print(f"\n [{len(results)} row(s) returned]\n")
            return results
        else:
            conn.commit()
            print(f"\n [OK] Query executed successfully. ({cursor.rowcount} row(s) affected)\n")

    except sqlite3.Error as e:
        print(f"\n [ERROR] Error executing query: {e}\n")
    finally:
        if 'conn' in locals():
            conn.close()


def main():
    if not os.path.exists(DB_PATH):
        print(f"Database {DB_PATH} not found! Run database.py first.")
        return

    while True:
        print("\n" + "=" * 60)
        print("   [BOOK] READING ROOM DATABASE -- SQL DEMONSTRATION")
        print("=" * 60)
        print()
        print("  -- Basic Queries ----------------------------------")
        print("  1. View all students              (SELECT)")
        print("  2. View all branches               (SELECT)")
        print("  3. View all log entries             (SELECT)")
        print()
        print("  -- JOIN Queries -----------------------------------")
        print("  4. View active students with details (INNER JOIN)")
        print("  5. Search students by branch         (JOIN + WHERE)")
        print("  6. Full session history               (JOIN)")
        print()
        print("  -- Aggregate & Analytics --------------------------")
        print("  7. Count students per branch    (GROUP BY + COUNT)")
        print("  8. Most frequent users           (JOIN + ORDER BY)")
        print("  9. Peak usage hours           (strftime + GROUP BY)")
        print()
        print("  -- Data Operations -------------------------------")
        print("  10. Add a dummy student       (INSERT with FK)")
        print("  11. Check-in a student        (INSERT into logs)")
        print("  12. Check-out a student       (UPDATE logs)")
        print("  13. Delete a student          (DELETE)")
        print("  14. Run custom SQL query      (Free-form)")
        print()
        print("   0. Exit")
        print()

        choice = input("  Enter your choice (0-14): ").strip()

        # ----------------------------------------------
        # 1. VIEW ALL STUDENTS (Basic SELECT)
        # ----------------------------------------------
        if choice == '1':
            print("\n  [SQL] SQL: SELECT s.id, s.roll_number, s.name, b.name, s.year, s.division")
            print("         FROM students s JOIN branches b ON s.branch_id = b.id")
            run_query('''
                SELECT s.id, s.roll_number, s.name, b.name AS branch, s.year, s.division
                FROM students s
                JOIN branches b ON s.branch_id = b.id
                ORDER BY s.id
            ''')

        # ----------------------------------------------
        # 2. VIEW ALL BRANCHES (Basic SELECT on lookup table)
        # ----------------------------------------------
        elif choice == '2':
            print("\n  [SQL] SQL: SELECT * FROM branches")
            run_query('SELECT id, name FROM branches ORDER BY id')

        # ----------------------------------------------
        # 3. VIEW ALL LOG ENTRIES (Basic SELECT)
        # ----------------------------------------------
        elif choice == '3':
            print("\n  [SQL] SQL: SELECT * FROM logs ORDER BY id DESC")
            run_query('SELECT id, student_id, checkin_time, checkout_time, status FROM logs ORDER BY id DESC')

        # ----------------------------------------------
        # 4. ACTIVE STUDENTS -- INNER JOIN across 3 tables
        # Demonstrates: Multi-table JOIN, WHERE filter
        # ----------------------------------------------
        elif choice == '4':
            print("\n  [SQL] SQL: SELECT s.name, s.roll_number, b.name, l.checkin_time")
            print("         FROM logs l")
            print("         JOIN students s ON l.student_id = s.id")
            print("         JOIN branches b ON s.branch_id = b.id")
            print("         WHERE l.status = 'Active'")
            run_query('''
                SELECT s.name, s.roll_number, b.name AS branch,
                       s.year, s.division, l.checkin_time
                FROM logs l
                JOIN students s ON l.student_id = s.id
                JOIN branches b ON s.branch_id = b.id
                WHERE l.status = 'Active'
                ORDER BY l.checkin_time DESC
            ''')

        # ----------------------------------------------
        # 5. SEARCH BY BRANCH -- JOIN + WHERE
        # Demonstrates: Parameterized query with FK-based filter
        # ----------------------------------------------
        elif choice == '5':
            branch = input("  Enter branch name (e.g. CMPN, Information Technology, EXTC): ").strip()
            print(f"\n  [SQL] SQL: ... JOIN branches b ON s.branch_id = b.id WHERE b.name = '{branch}'")
            run_query('''
                SELECT s.name, s.roll_number, b.name AS branch, s.year, s.division
                FROM students s
                JOIN branches b ON s.branch_id = b.id
                WHERE b.name = ?
                ORDER BY s.name
            ''', (branch,))

        # ----------------------------------------------
        # 6. FULL SESSION HISTORY -- JOIN with all columns
        # Demonstrates: Complete relational data retrieval
        # ----------------------------------------------
        elif choice == '6':
            print("\n  [SQL] SQL: SELECT s.name, b.name, l.checkin_time, l.checkout_time, l.status")
            print("         FROM logs l JOIN students s ... JOIN branches b ...")
            run_query('''
                SELECT l.id AS log_id, s.name, s.roll_number, b.name AS branch,
                       l.checkin_time, l.checkout_time, l.status
                FROM logs l
                JOIN students s ON l.student_id = s.id
                JOIN branches b ON s.branch_id = b.id
                ORDER BY l.id DESC
            ''')

        # ----------------------------------------------
        # 7. COUNT PER BRANCH -- GROUP BY + COUNT + JOIN
        # Demonstrates: Aggregate function with grouping
        # ----------------------------------------------
        elif choice == '7':
            print("\n  [SQL] SQL: SELECT b.name, COUNT(s.id) FROM students s")
            print("         JOIN branches b ON s.branch_id = b.id GROUP BY b.name")
            run_query('''
                SELECT b.name AS branch, COUNT(s.id) AS student_count
                FROM students s
                JOIN branches b ON s.branch_id = b.id
                GROUP BY b.name
                ORDER BY student_count DESC
            ''')

        # ----------------------------------------------
        # 8. MOST FREQUENT USERS -- JOIN + COUNT + ORDER BY + LIMIT
        # Demonstrates: Advanced aggregation, ranking
        # ----------------------------------------------
        elif choice == '8':
            print("\n  [SQL] SQL: SELECT s.name, COUNT(l.id) AS visits FROM students s")
            print("         JOIN logs l ON s.id = l.student_id")
            print("         GROUP BY s.id ORDER BY visits DESC LIMIT 5")
            run_query('''
                SELECT s.name, s.roll_number, b.name AS branch,
                       COUNT(l.id) AS total_visits
                FROM students s
                JOIN logs l ON s.id = l.student_id
                JOIN branches b ON s.branch_id = b.id
                GROUP BY s.id
                ORDER BY total_visits DESC
                LIMIT 5
            ''')

        # ----------------------------------------------
        # 9. PEAK USAGE HOURS -- strftime + GROUP BY
        # Demonstrates: Date/time functions, analytics
        # ----------------------------------------------
        elif choice == '9':
            print("\n  [SQL] SQL: SELECT strftime('%H', checkin_time) AS hour, COUNT(*)")
            print("         FROM logs GROUP BY hour ORDER BY count DESC")
            run_query('''
                SELECT strftime('%H', checkin_time) AS hour,
                       COUNT(*) AS checkin_count
                FROM logs
                GROUP BY hour
                ORDER BY checkin_count DESC
            ''')

        # ----------------------------------------------
        # 10. ADD DUMMY STUDENT -- INSERT with FK lookup
        # Demonstrates: Referential integrity, parameterized INSERT
        # ----------------------------------------------
        elif choice == '10':
            name = input("  Enter name: ").strip()
            roll = input("  Enter roll number: ").strip()
            print("  Available branches: Information Technology, CMPN, EXTC, EXCS")
            branch = input("  Enter branch name: ").strip()
            year = input("  Enter year (FE/SE/TE/BE): ").strip().upper()
            division = input("  Enter division (A/B/C): ").strip().upper()

            # First look up the branch_id (FK lookup)
            try:
                conn = sqlite3.connect(DB_PATH)
                conn.execute('PRAGMA foreign_keys = ON;')
                cursor = conn.cursor()
                cursor.execute('SELECT id FROM branches WHERE name = ?', (branch,))
                row = cursor.fetchone()
                if not row:
                    print(f"\n  [ERROR] Branch '{branch}' not found. Use exact name from branches table.")
                    conn.close()
                    continue
                branch_id = row[0]
                conn.close()
            except Exception as e:
                print(f"\n  [ERROR] Error: {e}")
                continue

            print(f"\n  [SQL] SQL: INSERT INTO students (roll_number, name, branch_id, year, division)")
            print(f"         VALUES ('{roll}', '{name}', {branch_id}, '{year}', '{division}')")
            run_query('''
                INSERT INTO students (roll_number, name, branch_id, year, division)
                VALUES (?, ?, ?, ?, ?)
            ''', (roll, name, branch_id, year, division), fetch=False)

        # ----------------------------------------------
        # 11. CHECK-IN STUDENT -- INSERT into logs with FK
        # Demonstrates: Foreign key insertion, session creation
        # ----------------------------------------------
        elif choice == '11':
            roll = input("  Enter roll number to check in: ").strip()
            try:
                conn = sqlite3.connect(DB_PATH)
                conn.execute('PRAGMA foreign_keys = ON;')
                cursor = conn.cursor()
                cursor.execute('SELECT id FROM students WHERE roll_number = ?', (roll,))
                row = cursor.fetchone()
                if not row:
                    print(f"\n  [ERROR] Student with roll '{roll}' not found. Add the student first.")
                    conn.close()
                    continue
                student_id = row[0]
                conn.close()
            except Exception as e:
                print(f"\n  [ERROR] Error: {e}")
                continue

            print(f"\n  [SQL] SQL: INSERT INTO logs (student_id, status) VALUES ({student_id}, 'Active')")
            run_query('''
                INSERT INTO logs (student_id, status) VALUES (?, 'Active')
            ''', (student_id,), fetch=False)

        # ----------------------------------------------
        # 12. CHECK-OUT STUDENT -- UPDATE logs
        # Demonstrates: UPDATE with WHERE, status transition
        # ----------------------------------------------
        elif choice == '12':
            roll = input("  Enter roll number to check out: ").strip()
            try:
                conn = sqlite3.connect(DB_PATH)
                conn.execute('PRAGMA foreign_keys = ON;')
                cursor = conn.cursor()
                cursor.execute('SELECT id FROM students WHERE roll_number = ?', (roll,))
                row = cursor.fetchone()
                if not row:
                    print(f"\n  [ERROR] Student with roll '{roll}' not found.")
                    conn.close()
                    continue
                student_id = row[0]
                conn.close()
            except Exception as e:
                print(f"\n  [ERROR] Error: {e}")
                continue

            print(f"\n  [SQL] SQL: UPDATE logs SET checkout_time = CURRENT_TIMESTAMP, status = 'CheckedOut'")
            print(f"         WHERE student_id = {student_id} AND status = 'Active'")
            run_query('''
                UPDATE logs
                SET checkout_time = CURRENT_TIMESTAMP, status = 'CheckedOut'
                WHERE student_id = ? AND status = 'Active'
            ''', (student_id,), fetch=False)

        # ----------------------------------------------
        # 13. DELETE STUDENT -- DELETE with cascade awareness
        # Demonstrates: DELETE, referential integrity
        # ----------------------------------------------
        elif choice == '13':
            roll = input("  Enter roll number to delete: ").strip()
            # First delete associated logs (referential integrity)
            print(f"\n  [SQL] SQL: DELETE FROM logs WHERE student_id = (SELECT id FROM students WHERE roll_number = '{roll}')")
            run_query('''
                DELETE FROM logs WHERE student_id = (SELECT id FROM students WHERE roll_number = ?)
            ''', (roll,), fetch=False)
            print(f"  [SQL] SQL: DELETE FROM students WHERE roll_number = '{roll}'")
            run_query('DELETE FROM students WHERE roll_number = ?', (roll,), fetch=False)

        # ----------------------------------------------
        # 14. CUSTOM SQL QUERY -- Free-form execution
        # ----------------------------------------------
        elif choice == '14':
            print("  [WARNING]  WARNING: Custom queries can modify the database. Be careful!")
            query = input("  Enter your SQL query:\n  > ").strip()
            if query.upper().startswith("SELECT"):
                run_query(query)
            else:
                run_query(query, fetch=False)

        elif choice == '0':
            print("\n  [BYE] Exiting... Goodbye!\n")
            break
        else:
            print("\n  [WARNING]  Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
