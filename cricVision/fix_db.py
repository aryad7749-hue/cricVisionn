import sqlite3

def fix_my_database():
    conn = sqlite3.connect("cricket.db")
    cursor = conn.cursor()
    
    print("Checking database...")
    
    try:
        # This adds the 'runs_conceded' column to your existing data
        cursor.execute("ALTER TABLE performance ADD COLUMN runs_conceded INTEGER DEFAULT 0")
        print("Success: Added runs_conceded column.")
    except Exception as e:
        print("Note: runs_conceded already exists or error occurred.")

    try:
        # This adds the 'overs' column to your existing data
        cursor.execute("ALTER TABLE performance ADD COLUMN overs REAL DEFAULT 0")
        print("Success: Added overs column.")
    except Exception as e:
        print("Note: overs already exists or error occurred.")
        
    conn.commit()
    conn.close()
    print("Done! You can now run your main app.py.")

if __name__ == "__main__":
    fix_my_database()