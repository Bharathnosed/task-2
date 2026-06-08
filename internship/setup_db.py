import sqlite3

# 1. Connect to the database (this automatically creates a file named 'app.db')
conn = sqlite3.connect('app.db')

# 2. Create a cursor object. This is what actually executes your SQL commands.
cursor = conn.cursor()

# 3. Write the SQL query to create the users table
create_table_query = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);
"""

# 4. Execute the SQL command
cursor.execute(create_table_query)

# 5. Save (commit) the changes and close the door (connection)
conn.commit()
conn.close()

print("Database 'app.db' and the 'users' table have been created successfully.")