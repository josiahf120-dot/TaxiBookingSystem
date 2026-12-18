# Taxi Booking System

## Project Overview

The Taxi Booking System is a desktop application designed to simplify the process of booking and managing taxi services. It provides three separate user portals: Customer, Administrator and Driver. Each portal provides functionalities specific to its user type.

The application follows a modular, object-oriented approach influenced by the Model-View-Controller (MVC) design pattern, separating graphical interfaces, application logic and database operations.

## Group Members

- Josiah Ford
- Wrenne Grant

## Features

### Customer
- Register and log in.
- Book a taxi by entering pickup and destination locations, date and time.
- Calculate and review the estimated fare before confirming a booking.
- View existing bookings and assigned drivers.
- Cancel Pending or Assigned bookings.

### Administrator
- Log in and view all bookings.
- Assign registered drivers to pending bookings.
- Create, view, update and delete driver and vehicle records, subject to validation.
- Prevent driver assignments with identical pickup dates and times.

### Driver
- Log in and view individually assigned bookings.
- Accept or decline assigned bookings.
- Complete accepted bookings.
- Accept only one active booking at a time.

### Additional Features
- Automatic generation of customer, administrator, driver, vehicle and booking IDs.
- Input validation and error handling.
- Automatic fare calculation using driving distance.
- Demonstration accounts for all three user types.
- Consistent yellow, black and white graphical interfaces.

## Tools and Libraries

| Tool or library | Purpose |
| --- | --- |
| Python | Primary programming language |
| Visual Studio Code | Development environment |
| Tkinter and ttk | Graphical user interfaces |
| SQLite and sqlite3 | Persistent data storage and database operations |
| requests | Communication with external mapping services |
| Nominatim | Geocoding locations |
| OSRM | Calculating driving distance |
| datetime | Date and time validation |
| decimal | Monetary calculations and rounding |
| re | Email validation |
| pathlib | Database file paths |
| time | Managing intervals between geocoding requests |
| math | Checking numerical fare values |

## Installation and Setup

### Requirements

- Python 3 with Tkinter and SQLite support
- pip
- Internet connection for automatic fare calculation

### Running the Application

1. Download or clone the repository.
2. Open the TaxiBookingSystem folder in Visual Studio Code.
3. Open a terminal in the project folder.
4. Install the external dependency:

   ```powershell
   py -m pip install requests
   ```

5. Start the application:

   ```powershell
   py main.py
   ```

On systems without the Windows Python launcher, use `python3` instead of `py`.

The application initializes the database and creates demonstration accounts on startup. If using an older database without the fare columns, back it up and migrate its Booking table before running the updated application. Do not delete an existing database containing records you need.

## Demonstration Accounts

These are sample credentials intended for local testing only. Available demonstration credentials are also displayed in the terminal when the application starts.

| User type | Email | Password |
| --- | --- | --- |
| Customer | customer1@taxi.com | Customer001 |
| Administrator | admin1@taxi.com | Admin001 |
| Driver | driver1@taxi.com | Driver001 |

## Project Structure

```text
TaxiBookingSystem/
├── customer/
│   ├── __init__.py
│   ├── customerLogin.py
│   ├── customerRegistration.py
│   ├── customerDashboard.py
│   ├── customerBooking.py
│   ├── customerViewBookings.py
│   ├── customerCancelBooking.py
│   └── customerController.py
├── administrator/
│   ├── __init__.py
│   ├── administratorLogin.py
│   ├── administratorDashboard.py
│   ├── administratorViewBookings.py
│   ├── administratorAssignDrivers.py
│   ├── administratorManageDrivers.py
│   ├── administratorManageVehicles.py
│   └── administratorController.py
├── driver/
│   ├── __init__.py
│   ├── driverLogin.py
│   ├── driverDashboard.py
│   ├── driverViewBookings.py
│   ├── driverCompleteBooking.py
│   └── driverController.py
├── main.py
├── welcome.py
├── navigationController.py
├── databaseController.py
├── bookingController.py
├── fareCalculator.py
├── demoAccounts.py
├── CreateDatabase.sql
├── TaxiBookingSystem.db
└── README.md
```

The SQLite database file is created automatically if it does not already exist.

## Database Structure

| Table | Purpose |
| --- | --- |
| Customer | Customer information and login credentials |
| Administrator | Administrator information and login credentials |
| Driver | Driver information and login credentials |
| Vehicle | Vehicle information, status and assigned driver |
| Booking | Journey details, booking status, assigned driver, distance and fare |
| IDSequence | Automatic generation of unique identification numbers |

## Booking Lifecycle

```text
Pending -> Assigned -> Accepted -> Completed
   ^          |
   |          | Driver declines
   +----------+

Pending or Assigned -> Cancelled
```

## Fare Calculation

The fare is calculated using the following formula:

**Total Fare = TT$15.00 + (Driving Distance in km × TT$3.00)**

For example, a journey of 25 km would cost TT$90.00.

The application uses Nominatim to identify geographical coordinates and OSRM to retrieve driving distances. Customers must calculate the fare before confirming a booking. Changing either location invalidates the previous fare.

Mapping data attribution: [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Routing: [OSRM](https://project-osrm.org/).

## Testing

The main manual test scenarios include:

- Customer registration and login validation.
- Creating and cancelling bookings.
- Assigning drivers to pending bookings.
- Preventing conflicting assignments at identical pickup times.
- Accepting, declining and completing bookings.
- Preventing multiple active bookings for a driver.
- Managing driver and vehicle records.
- Calculating fares and validating database updates.

## Limitations and Future Improvements

This application was developed as an academic project and is not intended for production use in its current form.

- Passwords are currently stored without hashing; use demonstration data only.
- Scheduling validation checks identical pickup times rather than full journey overlap.
- Fare calculation requires internet access and depends on external services. There is no offline fare fallback.
- Public mapping services are intended here for limited demonstration use; avoid sending private addresses and review their usage policies before deployment.
- The local database is not a shared online multi-user database.

Future improvements could include password hashing, online payments, live GPS tracking, mobile accessibility, full interval-based scheduling validation and a centralised online database.
