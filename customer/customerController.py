
import sqlite3
import re

from databaseController import DatabaseController


class CustomerController:

    def __init__(self):
        self.database = DatabaseController()

    # ==============================
    # CUSTOMER VALIDATION
    # ==============================

    def validate_customer(
        self, first_name, last_name, email,
        phone, address, password
    ):

        if not first_name.strip():
            return False, "First name is required."

        if not last_name.strip():
            return False, "Last name is required."

        if not email.strip():
            return False, "Email address is required."

        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()
        ):
            return False, "Invalid email address."

        if not phone.strip():
            return False, "Phone number is required."

        if not re.fullmatch(r"[0-9]{7,15}", phone.strip()):
            return False, "Invalid phone number."

        if not password.strip():
            return False, "Password is required."

        if len(password) < 8:
            return False, "Password must contain at least 8 characters."

        return True, "Validation successful."

    # ==============================
    # CUSTOMER REGISTRATION
    # ==============================

    def register_customer(
        self, first_name, last_name, email,
        phone, address, password
    ):

        # Validate customer information

        valid, message = self.validate_customer(
            first_name, last_name, email,
            phone, address, password
        )

        if not valid:
            return False, message

        # Format customer information

        first_name = first_name.strip()
        last_name = last_name.strip()
        email = email.strip().lower()
        phone = phone.strip()
        address = address.strip()

        connection = None

        try:

            connection = self.database.connect()
            connection.execute("BEGIN IMMEDIATE")

            # ==============================
            # CHECK FOR DUPLICATE EMAIL
            # ==============================

            existing_customer = connection.execute(
                """
                SELECT CustomerID
                FROM Customer
                WHERE LOWER(email) = ?
                """,
                (email,)
            ).fetchone()

            if existing_customer:
                connection.rollback()

                return False, "Email address is already registered."

            # ==============================
            # GENERATE CUSTOMER ID
            # ==============================

            customer_id = self.database.generate_id(
                connection, "Customer"
            )

            # ==============================
            # SAVE CUSTOMER INFORMATION
            # ==============================

            connection.execute(
                """
                INSERT INTO Customer (
                    CustomerID,
                    firstName,
                    lastName,
                    email,
                    phone,
                    address,
                    password
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    customer_id,
                    first_name,
                    last_name,
                    email,
                    phone,
                    address,
                    password
                )
            )

            connection.commit()

            return True, (
                f"Registration successful! "
                f"Customer ID: {customer_id}"
            )

        # ==============================
        # DATABASE ERROR HANDLING
        # ==============================

        except sqlite3.Error as error:

            if connection is not None:
                connection.rollback()

            return False, f"Registration failed: {error}"

        finally:

            if connection is not None:
                connection.close()

    # ==============================
    # CUSTOMER LOGIN
    # ==============================

    def login_customer(self, email, password):

        email = email.strip().lower()

        # ==============================
        # VALIDATE LOGIN INFORMATION
        # ==============================

        if not email and not password.strip():
            return False, "Please enter your email and password."

        if not email:
            return False, "Please enter your email address."

        if not password.strip():
            return False, "Please enter your password."

        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+", email
        ):
            return False, "Please enter a valid email address."

        connection = None

        try:

            connection = self.database.connect()

            # ==============================
            # CHECK LOGIN CREDENTIALS
            # ==============================

            customer = connection.execute(
                """
                SELECT CustomerID, firstName, lastName
                FROM Customer
                WHERE LOWER(email) = ?
                AND password = ?
                """,
                (email, password)
            ).fetchone()

            # Incorrect login credentials

            if customer is None:
                return False, "Invalid email or password."

            # Successful login

            return True, customer

        # ==============================
        # DATABASE ERROR HANDLING
        # ==============================

        except sqlite3.Error:

            return False, "Unable to access the database."

        finally:

            if connection is not None:
                connection.close()
