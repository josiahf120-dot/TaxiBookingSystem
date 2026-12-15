PRAGMA foreign_keys = ON;

-- 1. Customer Table
CREATE TABLE IF NOT EXISTS Customer (
    CustomerID TEXT PRIMARY KEY,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT,
    password TEXT
);

-- 2. Administrator Table
CREATE TABLE IF NOT EXISTS Administrator (
    AdministratorID TEXT PRIMARY KEY,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL,
    email TEXT,
    password TEXT
);

-- 3. Driver Table
CREATE TABLE IF NOT EXISTS Driver (
    DriverID TEXT PRIMARY KEY,
    firstName TEXT NOT NULL,
    lastName TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT,
    password TEXT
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

    -- Automatic Fare Calculator
    distanceKM REAL,
    fare REAL,

    FOREIGN KEY (CustomerID)
        REFERENCES Customer(CustomerID),

    FOREIGN KEY (DriverID)
        REFERENCES Driver(DriverID)
);

-- 6. Automatic ID Sequence Table
CREATE TABLE IF NOT EXISTS IDSequence (
    entityName TEXT PRIMARY KEY,
    prefix TEXT NOT NULL UNIQUE,
    lastNumber INTEGER NOT NULL DEFAULT 0
);

-- Initialize ID sequences
INSERT OR IGNORE INTO IDSequence
    (entityName, prefix, lastNumber)
VALUES
    ('Customer', 'C', 0),
    ('Administrator', 'A', 0),
    ('Driver', 'D', 0),
    ('Vehicle', 'V', 0),
    ('Booking', 'B', 0);