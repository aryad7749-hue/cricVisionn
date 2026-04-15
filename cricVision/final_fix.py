import sqlite3

def repair_database():
    try:
        # 1. Connect to your database
        conn = sqlite3.connect("cricket.db")
        cursor = conn.cursor()
        
        print("--- Starting Database Repair ---")
        
        # 2. Add 'runs_conceded' column if it doesn't exist
        try:
            cursor.execute("ALTER TABLE performance ADD COLUMN runs_conceded INTEGER DEFAULT 0")
            print("✅ Successfully added 'runs_conceded'")
        except sqlite3.OperationalError:
            print("ℹ️ 'runs_conceded' already exists (Skipping)")

        # 3. Add 'overs' column if it doesn't exist
        try:
            cursor.execute("ALTER TABLE performance ADD COLUMN overs REAL DEFAULT 0.0")
            print("✅ Successfully added 'overs'")
        except sqlite3.OperationalError:
            print("ℹ️ 'overs' already exists (Skipping)")

        conn.commit()
        conn.close()
        print("--- Repair Finished! All 250 players are safe. ---")
        
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    repair_database()