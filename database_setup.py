
import sqlite3

def init_db():
    # This creates the database file in your project folder
    conn = sqlite3.connect('jobfair.db')
    cursor = conn.cursor()

    # Create Candidates Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            skills TEXT NOT NULL
        )
    ''')

    # Create Jobs Table with some sample data
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            req_skills TEXT NOT NULL
        )
    ''')

    # Add a sample job so we have something to match against
    cursor.execute("INSERT INTO jobs (title, req_skills) VALUES (?, ?)", 
                   ('Python Developer', 'python, flask, sql'))

    conn.commit()
    conn.close()
    print("Database and tables created successfully!")

if __name__ == "__main__":
    init_db()