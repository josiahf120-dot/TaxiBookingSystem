
import sqlite3

# Connect to the database
connection = sqlite3.connect("TaxiBookingSystem.db")

# Enable foreign keys
connection.execute("PRAGMA foreign_keys = ON")

# Read the SQL file
with open("CreateDatabase.sql", "r") as file:
    sql_script = file.read()

# Create the database tables
connection.executescript(sql_script)

# Save changes
connection.commit()

# Close the connection
connection.close()

print("Database tables created successfully!")
