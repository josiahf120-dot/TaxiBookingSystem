
import sqlite3
from pathlib import Path


class DatabaseController:

    def __init__(self):
        self.database_path = (
            Path(__file__).resolve().parent
            / "TaxiBookingSystem.db"
        )

    # ==============================
    # DATABASE CONNECTION
    # ==============================

    def connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.execute("PRAGMA foreign_keys = ON")

        return connection

    # ==============================
    # AUTOMATIC ID GENERATION
    # ==============================

    def generate_id(self, connection, entity_name):

        entities = {
            "Customer": "CustomerID",
            "Administrator": "AdministratorID",
            "Driver": "DriverID",
            "Vehicle": "vehicleID",
            "Booking": "BookingID"
        }

        if entity_name not in entities:
            raise ValueError("Invalid entity name")

        if not connection.in_transaction:
            raise RuntimeError("An active transaction is required")

        # Retrieve ID sequence
        result = connection.execute(
            """
            SELECT prefix, lastNumber
            FROM IDSequence
            WHERE entityName = ?
            """,
            (entity_name,)
        ).fetchone()

        if result is None:
            raise ValueError("ID sequence not found")

        prefix, last_number = result

        # Check existing IDs
        id_column = entities[entity_name]

        existing_number = connection.execute(
            f"""
            SELECT COALESCE(
                MAX(CAST(SUBSTR({id_column}, 2) AS INTEGER)),
                0
            )
            FROM {entity_name}
            WHERE SUBSTR({id_column}, 1, 1) = ?
            """,
            (prefix,)
        ).fetchone()[0]

        # Generate next number
        next_number = max(last_number, existing_number) + 1

        # Update ID sequence
        connection.execute(
            """
            UPDATE IDSequence
            SET lastNumber = ?
            WHERE entityName = ?
            """,
            (next_number, entity_name)
        )

        # Return formatted ID
        return f"{prefix}{next_number:03d}"
