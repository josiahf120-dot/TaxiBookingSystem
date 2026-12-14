import sqlite3
import tkinter as tk
from pathlib import Path

from navigationController import NavigationController
from welcome import WelcomePage
from demoAccounts import DemoAccounts


# ==============================
# DATABASE INITIALIZATION
# ==============================

def initialize_database():

    # Locate project folder
    project_folder = Path(__file__).resolve().parent

    # Connect to the database
    connection = sqlite3.connect(
        project_folder / "TaxiBookingSystem.db"
    )

    try:

        # Enable foreign keys
        connection.execute("PRAGMA foreign_keys = ON")

        # Read the SQL file
        with open(
            project_folder / "CreateDatabase.sql",
            "r",
            encoding="utf-8"
        ) as file:
            sql_script = file.read()

        # Create the database tables
        connection.executescript(sql_script)

        # Save changes
        connection.commit()

    finally:

        # Close the connection
        connection.close()

    print("Database tables created successfully!")


# ==============================
# MAIN APPLICATION
# ==============================

def main():

    # Initialize database
    initialize_database()

    # ==============================
    # DEMONSTRATION ACCOUNTS
    # ==============================

    # Initialize demonstration accounts
    demo_accounts = DemoAccounts()

    # Create and display demonstration accounts
    if demo_accounts.create_demo_accounts():

        demo_accounts.display_login_details()

    # ==============================
    # APPLICATION WINDOW
    # ==============================

    # Create main application window
    window = tk.Tk()
    window.title("Taxi Booking System")
    window.geometry("800x600")
    window.configure(bg="#FFFFFF")
    window.resizable(False, False)

    # Initialize navigation controller
    controller = NavigationController(window)

    # Display Welcome Page
    controller.show_page(WelcomePage)

    print("Application started successfully!")

    # Run application
    window.mainloop()


# ==============================
# START APPLICATION
# ==============================

if __name__ == "__main__":
    main()