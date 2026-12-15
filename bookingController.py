import sqlite3
import math
from datetime import datetime
from databaseController import DatabaseController
from fareCalculator import FareCalculator


class BookingController:

    def __init__(self):

        self.database = DatabaseController()
        self.fare_calculator = FareCalculator()

    # ==============================
    # RETRIEVE CUSTOMER INFORMATION
    # ==============================

    def get_customer_details(self, customer_id):

        connection = None

        try:

            connection = self.database.connect()

            customer = connection.execute("""
                SELECT CustomerID, firstName, lastName, phone
                FROM Customer
                WHERE CustomerID = ?
            """, (customer_id,)).fetchone()

            if customer is None:

                return False, "Customer account not found."

            return True, customer

        except sqlite3.Error:

            return False, "Unable to retrieve customer information."

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # VALIDATE BOOKING INFORMATION
    # ==============================

    def validate_booking(
        self,
        location,
        destination,
        pickup_date,
        pickup_time
    ):

        location = location.strip()
        destination = destination.strip()
        pickup_date = pickup_date.strip()
        pickup_time = pickup_time.strip()

        if not location:

            return False, "Pickup location is required."

        if not destination:

            return False, "Destination is required."

        if location.lower() == destination.lower():

            return False, (
                "Pickup location and destination "
                "cannot be the same."
            )

        if not pickup_date:

            return False, "Pickup date is required."

        if not pickup_time:

            return False, "Pickup time is required."

        try:

            pickup_datetime = datetime.strptime(
                f"{pickup_date} {pickup_time}",
                "%d/%m/%Y %H:%M"
            )

        except ValueError:

            return False, (
                "Invalid pickup date or time.\n"
                "Use DD/MM/YYYY and HH:MM (24-hour format)."
            )

        if pickup_datetime <= datetime.now():

            return False, (
                "Pickup date and time must be in the future."
            )

        return True, pickup_datetime

    # ==============================
    # AUTOMATIC FARE CALCULATION
    # ==============================

    def calculate_booking_fare(self, location, destination):

        location = location.strip()
        destination = destination.strip()

        if not location:

            return False, "Pickup location is required."

        if not destination:

            return False, "Destination is required."

        if location.lower() == destination.lower():

            return False, (
                "Pickup location and destination "
                "cannot be the same."
            )

        success, result = self.fare_calculator.calculate_fare(
            location,
            destination
        )

        if not success:

            return False, result

        # Associate the calculated fare with its locations

        result["pickupLocation"] = location
        result["destination"] = destination

        return True, result

    # ==============================
    # CREATE BOOKING
    # ==============================

    def create_booking(
        self,
        customer_id,
        location,
        destination,
        pickup_date,
        pickup_time,
        fare_details=None
    ):

        if not customer_id:

            return False, "You must be logged in to book a taxi."

        valid, result = self.validate_booking(
            location,
            destination,
            pickup_date,
            pickup_time
        )

        if not valid:

            return False, result

        pickup_datetime = result.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        location = location.strip()
        destination = destination.strip()

        # ==============================
        # AUTOMATIC FARE CALCULATION
        # ==============================

        if fare_details is None:

            success, fare_details = self.calculate_booking_fare(
                location,
                destination
            )

            if not success:

                return False, fare_details

        try:

            # Ensure the fare belongs to the selected locations

            if (
                fare_details["pickupLocation"] != location
                or fare_details["destination"] != destination
            ):

                return False, (
                    "The pickup location or destination has changed.\n"
                    "Please calculate the fare again."
                )

            distance_km = float(fare_details["distanceKM"])
            fare = float(fare_details["totalFare"])

            if (
                not math.isfinite(distance_km)
                or not math.isfinite(fare)
                or distance_km <= 0
                or fare < 15
            ):

                return False, "Invalid distance or fare."

            expected_fare = round(
                15 + (distance_km * 3),
                2
            )

            if abs(fare - expected_fare) > 0.010001:

                return False, "Invalid fare calculation."

        except (KeyError, TypeError, ValueError, OverflowError):

            return False, "Invalid fare information."

        # ==============================
        # SAVE BOOKING TO DATABASE
        # ==============================

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            customer = connection.execute("""
                SELECT firstName, lastName, phone
                FROM Customer
                WHERE CustomerID = ?
            """, (customer_id,)).fetchone()

            if customer is None:

                connection.rollback()

                return False, "Customer account not found."

            first_name, last_name, phone = customer

            booking_id = self.database.generate_id(
                connection,
                "Booking"
            )

            status = "Pending"
            driver_id = None

            connection.execute("""
                INSERT INTO Booking (
                    BookingID,
                    CustomerID,
                    firstName,
                    lastName,
                    location,
                    destination,
                    phone,
                    status,
                    DriverID,
                    pickupTimeDate,
                    distanceKM,
                    fare
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                booking_id,
                customer_id,
                first_name,
                last_name,
                location,
                destination,
                phone,
                status,
                driver_id,
                pickup_datetime,
                distance_km,
                fare
            ))

            connection.commit()

            return True, booking_id

        except (sqlite3.Error, ValueError, RuntimeError) as error:

            if connection is not None:

                connection.rollback()

            return False, f"Booking failed: {error}"

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # RETRIEVE CUSTOMER BOOKINGS
    # ==============================

    def get_customer_bookings(self, customer_id):

        connection = None

        if not customer_id:

            return False, "Customer login is required."

        try:

            connection = self.database.connect()

            bookings = connection.execute("""
                SELECT
                    Booking.BookingID,
                    Booking.location,
                    Booking.destination,
                    Booking.status,
                    Booking.pickupTimeDate,
                    Booking.DriverID,
                    Driver.firstName,
                    Driver.lastName
                FROM Booking
                LEFT JOIN Driver
                    ON Booking.DriverID = Driver.DriverID
                WHERE Booking.CustomerID = ?
                ORDER BY Booking.pickupTimeDate DESC
            """, (customer_id,)).fetchall()

            return True, bookings

        except sqlite3.Error:

            return False, "Unable to retrieve bookings."

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # RETRIEVE CANCELLABLE BOOKINGS
    # ==============================

    def get_cancellable_bookings(self, customer_id):

        success, result = self.get_customer_bookings(
            customer_id
        )

        if not success:

            return False, result

        cancellable_bookings = [
            booking for booking in result
            if booking[3] in ("Pending", "Assigned")
        ]

        return True, cancellable_bookings

    # ==============================
    # CANCEL CUSTOMER BOOKING
    # ==============================

    def cancel_booking(self, customer_id, booking_id):

        if not customer_id:

            return False, "Customer login is required."

        if not booking_id:

            return False, "Please select a booking."

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            booking = connection.execute("""
                SELECT status
                FROM Booking
                WHERE BookingID = ?
                AND CustomerID = ?
            """, (
                booking_id,
                customer_id
            )).fetchone()

            if booking is None:

                connection.rollback()

                return False, (
                    "Booking not found or access denied."
                )

            status = booking[0]

            if status == "Completed":

                connection.rollback()

                return False, (
                    "Completed bookings cannot be cancelled."
                )

            if status == "Cancelled":

                connection.rollback()

                return False, (
                    "This booking has already been cancelled."
                )

            if status not in ("Pending", "Assigned"):

                connection.rollback()

                return False, (
                    "This booking cannot be cancelled."
                )

            connection.execute("""
                UPDATE Booking
                SET status = ?
                WHERE BookingID = ?
                AND CustomerID = ?
                AND status IN ('Pending', 'Assigned')
            """, (
                "Cancelled",
                booking_id,
                customer_id
            ))

            connection.commit()

            return True, (
                f"Booking {booking_id} has been "
                "successfully cancelled."
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, f"Cancellation failed: {error}"

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # RETRIEVE ALL BOOKINGS
    # ADMINISTRATOR
    # ==============================

    def get_all_bookings(self):

        connection = None

        try:

            connection = self.database.connect()

            bookings = connection.execute("""
                SELECT
                    Booking.BookingID,
                    Booking.CustomerID,
                    Booking.firstName,
                    Booking.lastName,
                    Booking.location,
                    Booking.destination,
                    Booking.phone,
                    Booking.status,
                    Booking.pickupTimeDate,
                    Booking.DriverID,
                    Driver.firstName,
                    Driver.lastName
                FROM Booking
                LEFT JOIN Driver
                    ON Booking.DriverID = Driver.DriverID
                ORDER BY Booking.pickupTimeDate DESC
            """).fetchall()

            return True, bookings

        except sqlite3.Error:

            return False, "Unable to retrieve all bookings."

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # RETRIEVE PENDING BOOKINGS
    # ADMINISTRATOR
    # ==============================

    def get_pending_bookings(self):

        connection = None

        try:

            connection = self.database.connect()

            bookings = connection.execute("""
                SELECT
                    BookingID,
                    CustomerID,
                    location,
                    destination,
                    status,
                    pickupTimeDate
                FROM Booking
                WHERE status = ?
                ORDER BY pickupTimeDate ASC
            """, ("Pending",)).fetchall()

            return True, bookings

        except sqlite3.Error:

            return False, (
                "Unable to retrieve pending bookings."
            )

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # ASSIGN DRIVER TO BOOKING
    # ADMINISTRATOR
    # ==============================

    def assign_driver(self, booking_id, driver_id):

        if not booking_id:

            return False, "Please select a booking."

        if not driver_id:

            return False, "Please select a driver."

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            booking = connection.execute("""
                SELECT status, pickupTimeDate
                FROM Booking
                WHERE BookingID = ?
            """, (booking_id,)).fetchone()

            if booking is None:

                connection.rollback()

                return False, "Booking not found."

            status, pickup_datetime = booking

            if status != "Pending":

                connection.rollback()

                return False, (
                    "Only Pending bookings can be assigned."
                )

            driver = connection.execute("""
                SELECT DriverID, firstName, lastName
                FROM Driver
                WHERE DriverID = ?
            """, (driver_id,)).fetchone()

            if driver is None:

                connection.rollback()

                return False, "Driver not found."

            driver_id, first_name, last_name = driver

            # ==============================
            # CHECK DRIVER AVAILABILITY
            # ==============================

            conflicting_booking = connection.execute("""
                SELECT BookingID
                FROM Booking
                WHERE DriverID = ?
                AND pickupTimeDate = ?
                AND status IN ('Assigned', 'Accepted')
                AND BookingID != ?
            """, (
                driver_id,
                pickup_datetime,
                booking_id
            )).fetchone()

            if conflicting_booking is not None:

                connection.rollback()

                conflicting_booking_id = conflicting_booking[0]

                return False, (
                    f"{first_name} {last_name} is already "
                    "assigned to another booking at this "
                    "date and time.\n\n"
                    f"Conflicting Booking: "
                    f"{conflicting_booking_id}"
                )

            # ==============================
            # UPDATE BOOKING
            # ==============================

            updated_booking = connection.execute("""
                UPDATE Booking
                SET DriverID = ?,
                    status = ?
                WHERE BookingID = ?
                AND status = ?
            """, (
                driver_id,
                "Assigned",
                booking_id,
                "Pending"
            ))

            if updated_booking.rowcount != 1:

                connection.rollback()

                return False, (
                    "The booking could not be assigned."
                )

            connection.commit()

            return True, (
                f"Booking {booking_id} has been "
                "successfully assigned.\n\n"
                f"Driver ID: {driver_id}\n"
                f"Driver Name: {first_name} {last_name}\n"
                "Status: Assigned"
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, f"Driver assignment failed: {error}"

        finally:

            if connection is not None:

                connection.close()

    # ======================================================
    # DRIVER BOOKING FUNCTIONALITY
    # ======================================================

    # ==============================
    # RETRIEVE DRIVER BOOKINGS
    # ==============================

    def get_driver_bookings(self, driver_id):

        if not driver_id:

            return False, "Driver login is required."

        connection = None

        try:

            connection = self.database.connect()

            # Retrieve only bookings belonging
            # to the logged-in driver

            bookings = connection.execute("""
                SELECT
                    BookingID,
                    CustomerID,
                    firstName,
                    lastName,
                    location,
                    destination,
                    phone,
                    status,
                    pickupTimeDate,
                    DriverID
                FROM Booking
                WHERE DriverID = ?
                AND status IN (
                    'Assigned',
                    'Accepted',
                    'Completed'
                )
                ORDER BY
                    CASE status
                        WHEN 'Accepted' THEN 1
                        WHEN 'Assigned' THEN 2
                        WHEN 'Completed' THEN 3
                    END,
                    pickupTimeDate ASC
            """, (driver_id,)).fetchall()

            return True, bookings

        except sqlite3.Error:

            return False, (
                "Unable to retrieve driver bookings."
            )

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # ACCEPT BOOKING
    # ==============================

    def accept_booking(self, driver_id, booking_id):

        if not driver_id:

            return False, "Driver login is required."

        if not booking_id:

            return False, "Please select a booking."

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            # Retrieve selected booking

            booking = connection.execute("""
                SELECT status
                FROM Booking
                WHERE BookingID = ?
                AND DriverID = ?
            """, (
                booking_id,
                driver_id
            )).fetchone()

            # Prevent access to another driver's booking

            if booking is None:

                connection.rollback()

                return False, (
                    "Booking not found or access denied."
                )

            # Only Assigned bookings can be accepted

            if booking[0] != "Assigned":

                connection.rollback()

                return False, (
                    "Only Assigned bookings can be accepted."
                )

            # ==============================
            # CHECK FOR CURRENT ACTIVE BOOKING
            # ==============================

            active_booking = connection.execute("""
                SELECT BookingID
                FROM Booking
                WHERE DriverID = ?
                AND status = 'Accepted'
            """, (driver_id,)).fetchone()

            if active_booking is not None:

                connection.rollback()

                return False, (
                    "You already have an active booking.\n\n"
                    f"Current Booking: {active_booking[0]}\n\n"
                    "Complete your current booking before "
                    "accepting another."
                )

            # ==============================
            # ACCEPT SELECTED BOOKING
            # ==============================

            updated_booking = connection.execute("""
                UPDATE Booking
                SET status = 'Accepted'
                WHERE BookingID = ?
                AND DriverID = ?
                AND status = 'Assigned'
            """, (
                booking_id,
                driver_id
            ))

            if updated_booking.rowcount != 1:

                connection.rollback()

                return False, (
                    "The booking could not be accepted."
                )

            connection.commit()

            return True, (
                f"Booking {booking_id} has been "
                "successfully accepted.\n\n"
                "You can now access this booking through "
                "the Complete Booking page."
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, f"Booking acceptance failed: {error}"

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # DECLINE BOOKING
    # ==============================

    def decline_booking(self, driver_id, booking_id):

        if not driver_id:

            return False, "Driver login is required."

        if not booking_id:

            return False, "Please select a booking."

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            # Retrieve selected booking

            booking = connection.execute("""
                SELECT status
                FROM Booking
                WHERE BookingID = ?
                AND DriverID = ?
            """, (
                booking_id,
                driver_id
            )).fetchone()

            if booking is None:

                connection.rollback()

                return False, (
                    "Booking not found or access denied."
                )

            # Only Assigned bookings can be declined

            if booking[0] != "Assigned":

                connection.rollback()

                return False, (
                    "Only Assigned bookings can be declined."
                )

            # Return booking to Pending
            # Remove assigned Driver ID

            updated_booking = connection.execute("""
                UPDATE Booking
                SET status = 'Pending',
                    DriverID = NULL
                WHERE BookingID = ?
                AND DriverID = ?
                AND status = 'Assigned'
            """, (
                booking_id,
                driver_id
            ))

            if updated_booking.rowcount != 1:

                connection.rollback()

                return False, (
                    "The booking could not be declined."
                )

            connection.commit()

            return True, (
                f"Booking {booking_id} has been "
                "successfully declined.\n\n"
                "The booking has been returned to Pending "
                "for administrator reassignment."
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, f"Booking decline failed: {error}"

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # RETRIEVE CURRENT ACTIVE BOOKING
    # ==============================

    def get_current_booking(self, driver_id):

        if not driver_id:

            return False, "Driver login is required."

        connection = None

        try:

            connection = self.database.connect()

            # Retrieve only the driver's Accepted booking

            bookings = connection.execute("""
                SELECT
                    BookingID,
                    CustomerID,
                    firstName,
                    lastName,
                    location,
                    destination,
                    phone,
                    status,
                    pickupTimeDate,
                    DriverID
                FROM Booking
                WHERE DriverID = ?
                AND status = 'Accepted'
            """, (driver_id,)).fetchall()

            # Check if driver has no active booking

            if not bookings:

                return True, None

            # Detect unexpected multiple active bookings

            if len(bookings) > 1:

                return False, (
                    "Multiple active bookings were detected. "
                    "Please contact an administrator."
                )

            return True, bookings[0]

        except sqlite3.Error:

            return False, (
                "Unable to retrieve current booking."
            )

        finally:

            if connection is not None:

                connection.close()

    # ==============================
    # COMPLETE CURRENT BOOKING
    # ==============================

    def complete_booking(self, driver_id, booking_id):

        if not driver_id:

            return False, "Driver login is required."

        if not booking_id:

            return False, "No active booking selected."

        connection = None

        try:

            connection = self.database.connect()

            connection.execute("BEGIN IMMEDIATE")

            # Retrieve selected booking

            booking = connection.execute("""
                SELECT status
                FROM Booking
                WHERE BookingID = ?
                AND DriverID = ?
            """, (
                booking_id,
                driver_id
            )).fetchone()

            # Prevent access to another driver's booking

            if booking is None:

                connection.rollback()

                return False, (
                    "Booking not found or access denied."
                )

            # Prevent duplicate completion

            if booking[0] == "Completed":

                connection.rollback()

                return False, (
                    "This booking has already been completed."
                )

            # Only Accepted bookings can be completed

            if booking[0] != "Accepted":

                connection.rollback()

                return False, (
                    "Only Accepted bookings can be completed."
                )

            # Update booking status to Completed

            updated_booking = connection.execute("""
                UPDATE Booking
                SET status = 'Completed'
                WHERE BookingID = ?
                AND DriverID = ?
                AND status = 'Accepted'
            """, (
                booking_id,
                driver_id
            ))

            if updated_booking.rowcount != 1:

                connection.rollback()

                return False, (
                    "The booking could not be completed."
                )

            connection.commit()

            return True, (
                f"Booking {booking_id} has been "
                "successfully completed.\n\n"
                "You can now accept another assigned booking."
            )

        except sqlite3.Error as error:

            if connection is not None:

                connection.rollback()

            return False, f"Booking completion failed: {error}"

        finally:

            if connection is not None:

                connection.close()