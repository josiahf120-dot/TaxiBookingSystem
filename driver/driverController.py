import sqlite3
import re

from databaseController import DatabaseController


class DriverController:

    def __init__(self):

        self.database = DatabaseController()

    # ======================================================
    # DRIVER LOGIN VALIDATION
    # ======================================================

    def login_driver(self, email, password):

        # Remove unnecessary spaces from email

        email = email.strip().lower()

        # Check if both fields are empty

        if not email and not password.strip():

            return False, "Please enter your email and password."

        # Check if email is empty

        if not email:

            return False, "Please enter your email address."

        # Check if password is empty

        if not password.strip():

            return False, "Please enter your password."

        # Validate email format

        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email
        ):

            return False, "Please enter a valid email address."

        connection = None

        try:

            # Connect to the database

            connection = self.database.connect()

            # Retrieve matching driver account

            driver = connection.execute("""
                SELECT
                    DriverID,
                    firstName,
                    lastName
                FROM Driver
                WHERE LOWER(email) = ?
                AND password = ?
            """, (
                email,
                password
            )).fetchone()

            # Check whether credentials are valid

            if driver is None:

                return False, "Invalid email or password."

            # Return successful login and driver information

            return True, driver

        except sqlite3.Error:

            return False, "Unable to access the database."

        finally:

            # Close database connection

            if connection is not None:

                connection.close()