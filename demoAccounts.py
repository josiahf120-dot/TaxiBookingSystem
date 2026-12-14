import sqlite3
from databaseController import DatabaseController


class DemoAccounts:

    def __init__(self):

        self.database = DatabaseController()

    # ======================================================
    # CREATE DEMONSTRATION ACCOUNTS
    # ======================================================

    def create_demo_accounts(self):

        connection = None

        try:

            connection = self.database.connect()
            connection.execute("BEGIN IMMEDIATE")

            # ==============================================
            # ADMINISTRATOR ACCOUNTS
            # ==============================================

            administrators = [
                (
                    "Matthew", "Charles",
                    "admin1@taxi.com",
                    "Admin001"
                ),
                (
                    "Miriam", "Lewis",
                    "admin2@taxi.com",
                    "Admin002"
                ),
                (
                    "James", "Butcher",
                    "admin3@taxi.com",
                    "Admin003"
                )
            ]

            for first_name, last_name, email, password in administrators:

                existing = connection.execute("""
                    SELECT AdministratorID
                    FROM Administrator
                    WHERE LOWER(email) = ?
                """, (email,)).fetchone()

                if existing is None:

                    administrator_id = self.database.generate_id(
                        connection,
                        "Administrator"
                    )

                    connection.execute("""
                        INSERT INTO Administrator (
                            AdministratorID,
                            firstName,
                            lastName,
                            email,
                            password
                        )
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        administrator_id,
                        first_name,
                        last_name,
                        email,
                        password
                    ))

            # ==============================================
            # DRIVER ACCOUNTS
            # ==============================================

            drivers = [
                (
                    "Anthony", "Joseph",
                    "driver1@taxi.com",
                    "8684722219",
                    "Chaguanas",
                    "Driver001"
                ),
                (
                    "Timothy", "Reid",
                    "driver2@taxi.com",
                    "8686759956",
                    "Couva",
                    "Driver002"
                ),
                (
                    "Clint", "Phillips",
                    "driver3@taxi.com",
                    "8685550103",
                    "San Fernando",
                    "Driver003"
                )
            ]

            for first_name, last_name, email, phone, address, password in drivers:

                existing = connection.execute("""
                    SELECT DriverID
                    FROM Driver
                    WHERE LOWER(email) = ?
                """, (email,)).fetchone()

                if existing is None:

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

            # ==============================================
            # CUSTOMER ACCOUNTS
            # ==============================================

            customers = [
                (
                    "Ralph", "Fuller",
                    "customer1@taxi.com",
                    "8686372285",
                    "Marabella",
                    "Customer001"
                ),
                (
                    "Elise", "Adams",
                    "customer2@taxi.com",
                    "8687765209",
                    "Arima",
                    "Customer002"
                ),
                (
                    "Tahirah", "Mills",
                    "customer3@taxi.com",
                    "8686639721",
                    "Trincity",
                    "Customer003"
                )
            ]

            for first_name, last_name, email, phone, address, password in customers:

                existing = connection.execute("""
                    SELECT CustomerID
                    FROM Customer
                    WHERE LOWER(email) = ?
                """, (email,)).fetchone()

                if existing is None:

                    customer_id = self.database.generate_id(
                        connection,
                        "Customer"
                    )

                    connection.execute("""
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
                    """, (
                        customer_id,
                        first_name,
                        last_name,
                        email,
                        phone,
                        address,
                        password
                    ))

            # ==============================================
            # CREATE DEMONSTRATION VEHICLES
            # ==============================================

            vehicles_created = self.create_demo_vehicles(
                connection
            )

            # ==============================================
            # SAVE ACCOUNTS AND VEHICLES
            # ==============================================

            connection.commit()

            print(
                "Demonstration accounts initialized successfully!"
            )

            if vehicles_created > 0:

                print(
                    f"{vehicles_created} demonstration vehicles "
                    "created successfully!"
                )

            else:

                print(
                    "Vehicle initialization skipped. "
                    "Existing vehicle data preserved."
                )

            return True

        except (sqlite3.Error, ValueError, RuntimeError) as error:

            if connection is not None:

                connection.rollback()

            print(f"Demonstration initialization error: {error}")

            return False

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # CREATE DEMONSTRATION VEHICLES
    # ======================================================

    def create_demo_vehicles(self, connection):

        # Retrieve the current Vehicle ID sequence

        vehicle_sequence = connection.execute("""
            SELECT lastNumber
            FROM IDSequence
            WHERE entityName = ?
        """, ("Vehicle",)).fetchone()

        if vehicle_sequence is None:

            raise ValueError(
                "Vehicle ID sequence was not found."
            )

        # Check whether vehicles already exist

        existing_vehicles = connection.execute("""
            SELECT COUNT(*)
            FROM Vehicle
        """).fetchone()[0]

        # Prevent duplicate vehicle initialization
        # Also prevent deleted vehicles from being recreated

        if vehicle_sequence[0] > 0 or existing_vehicles > 0:

            return 0

        # ==============================================
        # DEMONSTRATION VEHICLE DATA
        # ==============================================

        vehicles = [
            (
                "Toyota",
                "Axio",
                "White",
                "Assigned",
                "driver1@taxi.com"
            ),
            (
                "Nissan",
                "Note",
                "Silver",
                "Assigned",
                "driver2@taxi.com"
            ),
            (
                "Honda",
                "Fit",
                "Black",
                "Assigned",
                "driver3@taxi.com"
            ),
            (
                "Toyota",
                "Aqua",
                "Blue",
                "Available",
                None
            ),
            (
                "Hyundai",
                "Elantra",
                "Grey",
                "Available",
                None
            ),
            (
                "Suzuki",
                "Swift",
                "Red",
                "Maintenance",
                None
            )
        ]

        vehicles_created = 0

        for make, model, colour, status, driver_email in vehicles:

            driver_id = None

            # ==========================================
            # RETRIEVE ASSIGNED DRIVER
            # ==========================================

            if driver_email is not None:

                driver = connection.execute("""
                    SELECT DriverID
                    FROM Driver
                    WHERE LOWER(email) = ?
                """, (driver_email,)).fetchone()

                if driver is not None:

                    driver_id = driver[0]

                    # Prevent multiple vehicles from
                    # being assigned to the same driver

                    existing_assignment = connection.execute("""
                        SELECT vehicleID
                        FROM Vehicle
                        WHERE DriverID = ?
                    """, (driver_id,)).fetchone()

                    if existing_assignment is not None:

                        driver_id = None

                        status = "Available"

                else:

                    # Vehicle remains available if the
                    # demonstration driver cannot be found

                    status = "Available"

            # ==========================================
            # GENERATE VEHICLE ID
            # ==========================================

            vehicle_id = self.database.generate_id(
                connection,
                "Vehicle"
            )

            # ==========================================
            # INSERT VEHICLE INTO DATABASE
            # ==========================================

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

            vehicles_created += 1

        return vehicles_created

    # ======================================================
    # DISPLAY DEMONSTRATION LOGIN DETAILS
    # ======================================================

    def display_login_details(self):

        connection = None

        try:

            connection = self.database.connect()

            print("\n" + "=" * 80)

            print(
                "TAXI BOOKING SYSTEM - DEMONSTRATION ACCOUNTS"
                .center(80)
            )

            print("=" * 80)

            # ==============================================
            # ADMINISTRATOR LOGIN DETAILS
            # ==============================================

            administrators = connection.execute("""
                SELECT AdministratorID,
                       firstName,
                       lastName,
                       email,
                       password
                FROM Administrator
                WHERE
                    (LOWER(email) = 'admin1@taxi.com'
                     AND password = 'Admin001')
                    OR
                    (LOWER(email) = 'admin2@taxi.com'
                     AND password = 'Admin002')
                    OR
                    (LOWER(email) = 'admin3@taxi.com'
                     AND password = 'Admin003')
                ORDER BY AdministratorID
            """).fetchall()

            self.display_accounts(
                "ADMINISTRATOR LOGIN DETAILS",
                administrators
            )

            # ==============================================
            # DRIVER LOGIN DETAILS
            # ==============================================

            drivers = connection.execute("""
                SELECT DriverID,
                       firstName,
                       lastName,
                       email,
                       password
                FROM Driver
                WHERE
                    (LOWER(email) = 'driver1@taxi.com'
                     AND password = 'Driver001')
                    OR
                    (LOWER(email) = 'driver2@taxi.com'
                     AND password = 'Driver002')
                    OR
                    (LOWER(email) = 'driver3@taxi.com'
                     AND password = 'Driver003')
                ORDER BY DriverID
            """).fetchall()

            self.display_accounts(
                "DRIVER LOGIN DETAILS",
                drivers
            )

            # ==============================================
            # CUSTOMER LOGIN DETAILS
            # ==============================================

            customers = connection.execute("""
                SELECT CustomerID,
                       firstName,
                       lastName,
                       email,
                       password
                FROM Customer
                WHERE
                    (LOWER(email) = 'customer1@taxi.com'
                     AND password = 'Customer001')
                    OR
                    (LOWER(email) = 'customer2@taxi.com'
                     AND password = 'Customer002')
                    OR
                    (LOWER(email) = 'customer3@taxi.com'
                     AND password = 'Customer003')
                ORDER BY CustomerID
            """).fetchall()

            self.display_accounts(
                "CUSTOMER LOGIN DETAILS",
                customers
            )

            # ==============================================
            # DISPLAY REGISTERED VEHICLES
            # ==============================================

            vehicles = connection.execute("""
                SELECT
                    Vehicle.vehicleID,
                    Vehicle.make,
                    Vehicle.model,
                    Vehicle.colour,
                    Vehicle.vehicleStatus,
                    Vehicle.DriverID
                FROM Vehicle
                ORDER BY Vehicle.vehicleID ASC
            """).fetchall()

            self.display_vehicles(vehicles)

            # ==============================================
            # TERMINAL FOOTER
            # ==============================================

            print("\n" + "=" * 80)

            print(
                "DEMONSTRATION ACCOUNTS AND VEHICLE RECORDS"
                .center(80)
            )

            print("=" * 80 + "\n")

        except sqlite3.Error as error:

            print(f"Unable to display details: {error}")

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # FORMAT ACCOUNT TERMINAL OUTPUT
    # ======================================================

    def display_accounts(self, title, accounts):

        print("\n" + title.center(80))

        print("-" * 80)

        print(
            f"{'ID':<8}"
            f"{'Name':<22}"
            f"{'Email':<30}"
            f"{'Password':<15}"
        )

        print("-" * 80)

        for account in accounts:

            (
                account_id,
                first_name,
                last_name,
                email,
                password
            ) = account

            full_name = f"{first_name} {last_name}"

            print(
                f"{account_id:<8}"
                f"{full_name:<22}"
                f"{email:<30}"
                f"{password:<15}"
            )

        if len(accounts) != 3:

            print(
                "Warning: Some demonstration accounts "
                "are missing or have different credentials."
            )

        print("-" * 80)

    # ======================================================
    # FORMAT VEHICLE TERMINAL OUTPUT
    # ======================================================

    def display_vehicles(self, vehicles):

        print(
            "\n" + "REGISTERED VEHICLE DETAILS".center(80)
        )

        print("-" * 80)

        print(
            f"{'ID':<8}"
            f"{'Make':<15}"
            f"{'Model':<15}"
            f"{'Colour':<12}"
            f"{'Status':<15}"
            f"{'Driver ID':<15}"
        )

        print("-" * 80)

        for vehicle in vehicles:

            (
                vehicle_id,
                make,
                model,
                colour,
                status,
                driver_id
            ) = vehicle

            if driver_id is None:

                driver_id = "Not Assigned"

            print(
                f"{vehicle_id:<8}"
                f"{make:<15}"
                f"{model:<15}"
                f"{colour:<12}"
                f"{status:<15}"
                f"{driver_id:<15}"
            )

        print("-" * 80)

        print(f"Total Registered Vehicles: {len(vehicles)}")

        print("-" * 80)