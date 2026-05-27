import sqlite3
import json

def check_db(path, name):
    print(f"\n--- Checking {name} ({path}) ---")
    try:
        conn = sqlite3.connect(path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [t[0] for t in cursor.fetchall()]
        print(f"Tables: {tables}")
        
        session_table = 'chatsession' if 'chatsession' in tables else 'sessions' if 'sessions' in tables else None
        message_table = 'chatmessage' if 'chatmessage' in tables else 'messages' if 'messages' in tables else None
        
        if session_table and message_table:
            cursor.execute(f"SELECT s.id, s.title, m.role, m.content FROM {session_table} s JOIN {message_table} m ON s.id = m.session_id WHERE m.content LIKE '%lista%' OR m.content LIKE '%App%' OR m.content LIKE '%funcionando%' ORDER BY s.id, m.created_at;")
            results = cursor.fetchall()
            print("\nSearch Results for 'lista', 'App', 'funcionando':")
            for sid, title, role, content in results:
                print(f"Session {sid} ({title}) | [{role}]: {content[:200]}...")
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_db('backend/sessions.db', 'Sessions DB')
    check_db('backend/app.db', 'App DB')
