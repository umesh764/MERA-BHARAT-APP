import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "Database", "database.db")

def remove_duplicates():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Duplicate rows हटाएं, lowest id वाली row छोड़कर बाकी हटा दें
    cursor.execute("""
    DELETE FROM search_items
    WHERE id NOT IN (
        SELECT MIN(id)
        FROM search_items
        GROUP BY title, url
    )
    """)

    conn.commit()
    conn.close()
    print("✅ Duplicate entries deleted, only unique rows remain.")

if __name__ == "__main__":
    remove_duplicates()
