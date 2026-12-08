
PRAGMA foreign_keys = ON;

-- 1. Customer Table
CREATE TABLE IF NOT EXISTS Customer (
    CustomerID TEXT PRIMARY KEY,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT
);

-- 2. Administrator Table
CREATE TABLE IF NOT EXISTS Administrator (
    AdministratorID TEXT PRIMARY KEY,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL
);

-- 3. Driver Table
CREATE TABLE IF NOT EXISTS Driver (
    DriverID TEXT PRIMARY KEY,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT
);

-- 4. Vehicle Table
CREATE TABLE IF NOT EXISTS Vehicle (
    vehicleID TEXT PRIMARY KEY,
    colour TEXT NOT NULL,
    make TEXT NOT NULL,
    model TEXT NOT NULL,
    vehicleStatus TEXT NOT NULL,
    DriverID TEXT,
    FOREIGN KEY (DriverID)
        REFERENCES Driver(DriverID)
);

-- 5. Booking Table
CREATE TABLE IF NOT EXISTS Booking (
    BookingID TEXT PRIMARY KEY,
    CustomerID TEXT NOT NULL,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL,
    location TEXT NOT NULL,
    destination TEXT NOT NULL,
    phone TEXT NOT NULL,
    status TEXT NOT NULL,
    DriverID TEXT,
    pickupTimeDate TEXT NOT NULL,

    FOREIGN KEY (CustomerID)
        REFERENCES Customer(CustomerID),

    FOREIGN KEY (DriverID)
        REFERENCES Driver(DriverID)
);
