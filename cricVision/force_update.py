import sqlite3

def force_sync():
    # 1. Connect to your existing database
    conn = sqlite3.connect("cricket.db")
    cursor = conn.cursor()
    
    # 2. Check what columns currently exist
    cursor.execute("PRAGMA table_info(performance)")
    columns = [column[1] for column in cursor.fetchall()]
    
    print(f"Checking columns... Found: {columns}")

    # 3. Add 'runs_conceded' if it's missing
    if 'runs_conceded' not in columns:
        try:
            cursor.execute("ALTER TABLE performance ADD COLUMN runs_conceded INTEGER DEFAULT 0")
            print("✅ Successfully added: runs_conceded")
        except Exception as e:
            print(f"❌ Error adding runs_conceded: {e}")
    
    # 4. Add 'overs' if it's missing
    if 'overs' not in columns:
        try:
            cursor.execute("ALTER TABLE performance ADD COLUMN overs REAL DEFAULT 0.0")
            print("✅ Successfully added: overs")
        except Exception as e:
            print(f"❌ Error adding overs: {e}")

    conn.commit()
    conn.close()
    print("\nDatabase is now synchronized! You can now close this and run app.py.")

if __name__ == "__main__":
    force_sync()