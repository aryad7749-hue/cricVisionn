import sqlite3

def fix_database():
    conn = sqlite3.connect("cricket.db")
    cursor = conn.cursor()
    
    print("Checking for missing columns...")
    
    try:
        # Try to add runs_conceded
        cursor.execute("ALTER TABLE performance ADD COLUMN runs_conceded INTEGER DEFAULT 0")
        print("Added runs_conceded column.")
    except sqlite3.OperationalError:
        print("runs_conceded already exists.")

    try:
        # Try to add overs
        cursor.execute("ALTER TABLE performance ADD COLUMN overs REAL DEFAULT 0.0")
        print("Added overs column.")
    except sqlite3.OperationalError:
        print("overs already exists.")

    conn.commit()
    conn.close()
    print("Database sync complete! Now restart your app.py")

if __name__ == "__main__":
    fix_database()