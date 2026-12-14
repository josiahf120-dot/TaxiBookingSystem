import sqlite3
import re

from databaseController import DatabaseController


class AdministratorController:

    def __init__(self):

        self.database = DatabaseController()

    # ======================================================
    # ADMINISTRATOR LOGIN VALIDATION
    # ======================================================

    def login_administrator(self, email, password):

        email = email.strip().lower()

        if not email and not password.strip():

            return False, "Please enter your email and password."

        if not email:

            return False, "Please enter your email address."

        if not password.strip():

            return False, "Please enter your password."

        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email
        ):

            return False, "Please enter a valid email address."

        connection = None

        try:

            connection = self.database.connect()

            administrator = connection.execute("""
                SELECT AdministratorID,
                       firstName,
                       lastName
                FROM Administrator
                WHERE LOWER(email) = ?
                AND password = ?
            """, (
                email,
                password
            )).fetchone()

            if administrator is None:

                return False, "Invalid email or password."

            return True, administrator

        except sqlite3.Error:

            return False, "Unable to access the database."

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # RETRIEVE REGISTERED DRIVERS
    # ======================================================

    def get_registered_drivers(self):

        connection = None

        try:

            connection = self.database.connect()

            drivers = connection.execute("""
                SELECT
                    DriverID,
                    firstName,
                    lastName
                FROM Driver
                ORDER BY DriverID ASC
            """).fetchall()

            return True, drivers

        except sqlite3.Error:

            return False, (
                "Unable to retrieve registered drivers."
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # RETRIEVE ALL DRIVER INFORMATION
    # ======================================================

    def get_all_drivers(self):

        connection = None

        try:

            connection = self.database.connect()

            drivers = connection.execute("""
                SELECT
                    DriverID,
                    firstName,
                    lastName,
                    email,
                    phone,
                    address,
                    password
                FROM Driver
                ORDER BY DriverID ASC
            """).fetchall()

            return True, drivers

        except sqlite3.Error:

            return False, (
                "Unable to retrieve driver information."
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # VALIDATE DRIVER INFORMATION
    # ======================================================

    def validate_driver(
        self,
        first_name,
        last_name,
        email,
        phone,
        address,
        password
    ):

        first_name = first_name.strip()
        last_name = last_name.strip()
        email = email.strip().lower()
        phone = phone.strip()

        if not first_name:

            return False, "First name is required."

        if not last_name:

            return False, "Last name is required."

        if not email:

            return False, "Email address is required."

        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email
        ):

            return False, "Invalid email address."

        if not phone:

            return False, "Phone number is required."

        if not re.fullmatch(
            r"[0-9]{7,15}",
            phone
        ):

            return False, (
                "Phone number must contain "
                "between 7 and 15 digits."
            )

        # Address is optional

        if not password.strip():

            return False, "Password is required."

        if len(password) < 8:

            return False, (
                "Password must contain at least "
                "8 characters."
            )

        return True, "Validation successful."

    # ======================================================
    # REGISTER NEW DRIVER
    # ======================================================

    def register_driver(
        self,
        first_name,
        last_name,
        email,
        phone,
        address,
        password
    ):

        valid, message = self.validate_driver(
            first_name,
            last_name,
            email,
            phone,
            address,
            password
        )

        if not valid:

            return False, message

        first_name = first_name.strip()
        last_name = last_name.strip()
        email = email.strip().lower()
        phone = phone.strip()
        address = address.strip()

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            existing_driver = connection.execute("""
                SELECT DriverID
                FROM Driver
                WHERE LOWER(email) = ?
            """, (email,)).fetchone()

            if existing_driver is not None:

                connection.rollback()

                return False, (
                    "Email address is already registered."
                )

            driver_id = self.database.generate_id(
                connection,
                "Driver"
            )

            connection.execute("""
                INSERT INTO Driver (
                    DriverID,
                    firstName,
                    lastName,
                    email,
                    phone,
                    address,
                    password
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                driver_id,
                first_name,
                last_name,
                email,
                phone,
                address,
                password
            ))

            connection.commit()

            return True, (
                "Driver registration successful!\n\n"
                f"Driver ID: {driver_id}\n"
                f"Driver Name: {first_name} {last_name}"
            )

        except (sqlite3.Error, ValueError, RuntimeError) as error:

            if connection is not None:

                connection.rollback()

            return False, (
                f"Driver registration failed: {error}"
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # UPDATE EXISTING DRIVER
    # ======================================================

    def update_driver(
        self,
        driver_id,
        first_name,
        last_name,
        email,
        phone,
        address,
        password
    ):

        if not driver_id:

            return False, "Please select a driver."

        valid, message = self.validate_driver(
            first_name,
            last_name,
            email,
            phone,
            address,
            password
        )

        if not valid:

            return False, message

        first_name = first_name.strip()
        last_name = last_name.strip()
        email = email.strip().lower()
        phone = phone.strip()
        address = address.strip()

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            existing_driver = connection.execute("""
                SELECT DriverID
                FROM Driver
                WHERE DriverID = ?
            """, (driver_id,)).fetchone()

            if existing_driver is None:

                connection.rollback()

                return False, "Driver account not found."

            duplicate_email = connection.execute("""
                SELECT DriverID
                FROM Driver
                WHERE LOWER(email) = ?
                AND DriverID != ?
            """, (
                email,
                driver_id
            )).fetchone()

            if duplicate_email is not None:

                connection.rollback()

                return False, (
                    "Email address is already registered "
                    "to another driver."
                )

            updated_driver = connection.execute("""
                UPDATE Driver
                SET firstName = ?,
                    lastName = ?,
                    email = ?,
                    phone = ?,
                    address = ?,
                    password = ?
                WHERE DriverID = ?
            """, (
                first_name,
                last_name,
                email,
                phone,
                address,
                password,
                driver_id
            ))

            if updated_driver.rowcount != 1:

                connection.rollback()

                return False, (
                    "Driver information could not be updated."
                )

            connection.commit()

            return True, (
                "Driver information successfully updated!\n\n"
                f"Driver ID: {driver_id}\n"
                f"Driver Name: {first_name} {last_name}"
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, (
                f"Driver update failed: {error}"
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # REMOVE EXISTING DRIVER
    # ======================================================

    def remove_driver(self, driver_id):

        if not driver_id:

            return False, "Please select a driver."

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            driver = connection.execute("""
                SELECT
                    DriverID,
                    firstName,
                    lastName
                FROM Driver
                WHERE DriverID = ?
            """, (driver_id,)).fetchone()

            if driver is None:

                connection.rollback()

                return False, "Driver account not found."

            driver_id, first_name, last_name = driver

            # ==============================================
            # CHECK ASSOCIATED BOOKINGS
            # ==============================================

            associated_bookings = connection.execute("""
                SELECT COUNT(*)
                FROM Booking
                WHERE DriverID = ?
            """, (driver_id,)).fetchone()[0]

            if associated_bookings > 0:

                connection.rollback()

                return False, (
                    f"Driver {driver_id} cannot be removed.\n\n"
                    f"This driver is associated with "
                    f"{associated_bookings} booking(s).\n\n"
                    "Existing booking records must be preserved."
                )

            # ==============================================
            # CHECK ASSOCIATED VEHICLES
            # ==============================================

            associated_vehicles = connection.execute("""
                SELECT COUNT(*)
                FROM Vehicle
                WHERE DriverID = ?
            """, (driver_id,)).fetchone()[0]

            if associated_vehicles > 0:

                connection.rollback()

                return False, (
                    f"Driver {driver_id} cannot be removed.\n\n"
                    f"This driver is associated with "
                    f"{associated_vehicles} vehicle(s).\n\n"
                    "Remove the vehicle assignment first."
                )

            # ==============================================
            # DELETE DRIVER
            # ==============================================

            deleted_driver = connection.execute("""
                DELETE FROM Driver
                WHERE DriverID = ?
            """, (driver_id,))

            if deleted_driver.rowcount != 1:

                connection.rollback()

                return False, (
                    "Driver account could not be removed."
                )

            connection.commit()

            return True, (
                "Driver successfully removed!\n\n"
                f"Driver ID: {driver_id}\n"
                f"Driver Name: {first_name} {last_name}"
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, (
                f"Driver removal failed: {error}"
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # RETRIEVE ALL REGISTERED VEHICLES
    # ======================================================

    def get_all_vehicles(self):

        connection = None

        try:

            connection = self.database.connect()

            vehicles = connection.execute("""
                SELECT
                    vehicleID,
                    make,
                    model,
                    colour,
                    vehicleStatus,
                    DriverID
                FROM Vehicle
                ORDER BY vehicleID ASC
            """).fetchall()

            return True, vehicles

        except sqlite3.Error:

            return False, (
                "Unable to retrieve registered vehicles."
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # VALIDATE VEHICLE INFORMATION
    # ======================================================

    def validate_vehicle(
        self,
        make,
        model,
        colour,
        status,
        driver_id
    ):

        make = make.strip()
        model = model.strip()
        colour = colour.strip()

        # Validate vehicle make

        if not make:

            return False, "Vehicle make is required."

        # Validate vehicle model

        if not model:

            return False, "Vehicle model is required."

        # Validate vehicle colour

        if not colour:

            return False, "Vehicle colour is required."

        # Validate vehicle status

        valid_statuses = (
            "Available",
            "Assigned",
            "Maintenance"
        )

        if status not in valid_statuses:

            return False, "Invalid vehicle status."

        # Assigned vehicles require a driver

        if status == "Assigned" and not driver_id:

            return False, (
                "An assigned vehicle must have "
                "a registered driver."
            )

        # Available vehicles cannot have an assigned driver

        if status == "Available" and driver_id:

            return False, (
                "An available vehicle cannot have "
                "an assigned driver."
            )

        # Maintenance vehicles cannot have an assigned driver

        if status == "Maintenance" and driver_id:

            return False, (
                "A vehicle under maintenance "
                "cannot be assigned to a driver."
            )

        return True, "Validation successful."

    # ======================================================
    # CHECK VEHICLE DRIVER ASSIGNMENT
    # ======================================================

    def check_vehicle_assignment(
        self,
        connection,
        driver_id,
        vehicle_id=None
    ):

        # Unassigned vehicles do not require a driver check

        if not driver_id:

            return True, "No driver assigned."

        # Verify that the selected driver exists

        driver = connection.execute("""
            SELECT
                DriverID,
                firstName,
                lastName
            FROM Driver
            WHERE DriverID = ?
        """, (driver_id,)).fetchone()

        if driver is None:

            return False, "Selected driver does not exist."

        driver_id, first_name, last_name = driver

        # Check whether the driver already has a vehicle

        if vehicle_id is None:

            existing_assignment = connection.execute("""
                SELECT vehicleID
                FROM Vehicle
                WHERE DriverID = ?
            """, (driver_id,)).fetchone()

        else:

            # Exclude the vehicle currently being updated

            existing_assignment = connection.execute("""
                SELECT vehicleID
                FROM Vehicle
                WHERE DriverID = ?
                AND vehicleID != ?
            """, (
                driver_id,
                vehicle_id
            )).fetchone()

        if existing_assignment is not None:

            assigned_vehicle_id = existing_assignment[0]

            return False, (
                f"{first_name} {last_name} is already "
                "assigned to another vehicle.\n\n"
                f"Assigned Vehicle: {assigned_vehicle_id}\n\n"
                "Unassign the existing vehicle first."
            )

        return True, "Driver assignment is valid."

    # ======================================================
    # REGISTER NEW VEHICLE
    # ======================================================

    def register_vehicle(
        self,
        make,
        model,
        colour,
        status,
        driver_id
    ):

        # Validate vehicle information

        valid, message = self.validate_vehicle(
            make,
            model,
            colour,
            status,
            driver_id
        )

        if not valid:

            return False, message

        # Remove unnecessary spaces

        make = make.strip()
        model = model.strip()
        colour = colour.strip()

        driver_id = driver_id or None

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            # Validate the selected driver assignment

            valid, message = self.check_vehicle_assignment(
                connection,
                driver_id
            )

            if not valid:

                connection.rollback()

                return False, message

            # Automatically generate Vehicle ID

            vehicle_id = self.database.generate_id(
                connection,
                "Vehicle"
            )

            # Insert vehicle into database

            connection.execute("""
                INSERT INTO Vehicle (
                    vehicleID,
                    colour,
                    make,
                    model,
                    vehicleStatus,
                    DriverID
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                vehicle_id,
                colour,
                make,
                model,
                status,
                driver_id
            ))

            connection.commit()

            return True, (
                "Vehicle registration successful!\n\n"
                f"Vehicle ID: {vehicle_id}\n"
                f"Vehicle: {make} {model}\n"
                f"Colour: {colour}\n"
                f"Status: {status}\n"
                f"Driver ID: {driver_id or 'Not Assigned'}"
            )

        except (sqlite3.Error, ValueError, RuntimeError) as error:

            if connection is not None:

                connection.rollback()

            return False, (
                f"Vehicle registration failed: {error}"
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # UPDATE EXISTING VEHICLE
    # ======================================================

    def update_vehicle(
        self,
        vehicle_id,
        make,
        model,
        colour,
        status,
        driver_id
    ):

        # Ensure a vehicle has been selected

        if not vehicle_id:

            return False, "Please select a vehicle."

        # Validate updated vehicle information

        valid, message = self.validate_vehicle(
            make,
            model,
            colour,
            status,
            driver_id
        )

        if not valid:

            return False, message

        # Remove unnecessary spaces

        make = make.strip()
        model = model.strip()
        colour = colour.strip()

        driver_id = driver_id or None

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            # Verify that the vehicle exists

            existing_vehicle = connection.execute("""
                SELECT vehicleID
                FROM Vehicle
                WHERE vehicleID = ?
            """, (vehicle_id,)).fetchone()

            if existing_vehicle is None:

                connection.rollback()

                return False, "Vehicle record not found."

            # Validate the selected driver assignment

            valid, message = self.check_vehicle_assignment(
                connection,
                driver_id,
                vehicle_id
            )

            if not valid:

                connection.rollback()

                return False, message

            # Update vehicle information
            # Vehicle ID remains unchanged

            updated_vehicle = connection.execute("""
                UPDATE Vehicle
                SET make = ?,
                    model = ?,
                    colour = ?,
                    vehicleStatus = ?,
                    DriverID = ?
                WHERE vehicleID = ?
            """, (
                make,
                model,
                colour,
                status,
                driver_id,
                vehicle_id
            ))

            # Verify that the update was successful

            if updated_vehicle.rowcount != 1:

                connection.rollback()

                return False, (
                    "Vehicle information could not be updated."
                )

            connection.commit()

            return True, (
                "Vehicle information successfully updated!\n\n"
                f"Vehicle ID: {vehicle_id}\n"
                f"Vehicle: {make} {model}\n"
                f"Colour: {colour}\n"
                f"Status: {status}\n"
                f"Driver ID: {driver_id or 'Not Assigned'}"
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, (
                f"Vehicle update failed: {error}"
            )

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # REMOVE EXISTING VEHICLE
    # ======================================================

    def remove_vehicle(self, vehicle_id):

        # Ensure a vehicle has been selected

        if not vehicle_id:

            return False, "Please select a vehicle."

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            # Retrieve selected vehicle

            vehicle = connection.execute("""
                SELECT
                    vehicleID,
                    make,
                    model,
                    vehicleStatus,
                    DriverID
                FROM Vehicle
                WHERE vehicleID = ?
            """, (vehicle_id,)).fetchone()

            if vehicle is None:

                connection.rollback()

                return False, "Vehicle record not found."

            (
                vehicle_id,
                make,
                model,
                status,
                driver_id
            ) = vehicle

            # Prevent removal of assigned vehicles

            if driver_id is not None or status == "Assigned":

                connection.rollback()

                return False, (
                    f"Vehicle {vehicle_id} cannot be removed.\n\n"
                    "This vehicle is currently assigned "
                    "to a driver.\n\n"
                    "Unassign the driver before removing "
                    "the vehicle."
                )

            # Delete vehicle from database

            deleted_vehicle = connection.execute("""
                DELETE FROM Vehicle
                WHERE vehicleID = ?
            """, (vehicle_id,))

            # Verify that removal was successful

            if deleted_vehicle.rowcount != 1:

                connection.rollback()

                return False, (
                    "Vehicle could not be removed."
                )

            connection.commit()

            return True, (
                "Vehicle successfully removed!\n\n"
                f"Vehicle ID: {vehicle_id}\n"
                f"Vehicle: {make} {model}"
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, (
                f"Vehicle removal failed: {error}"
            )

        finally:

            if connection is not None:

                connection.close()