import sqlite3

def check_columns():
    conn = sqlite3.connect('cricket.db') # Make sure this is your correct DB name
    cursor = conn.cursor()
    
    # This command fetches info about the table structure
    cursor.execute("PRAGMA table_info(performance)")
    columns = cursor.fetchall()
    
    print("Columns in 'performance' table:")
    for col in columns:
        # col[1] is the name of the column
        print(f"- {col[1]}")
    
    conn.close()

if __name__ == "__main__":
    check_columns()