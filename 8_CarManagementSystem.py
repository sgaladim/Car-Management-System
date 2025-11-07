import sqlite3

conn = sqlite3.connect('CarManagementSystem.db')
cursor = conn.cursor()
sql_script = """-- Car Management System
CREATE TABLE IF NOT EXISTS Cars (
    car_id INTEGER PRIMARY KEY,
    make TEXT,
    model TEXT,
    year INTEGER,
    color TEXT,
    price REAL
);

CREATE TABLE IF NOT EXISTS Manufacturers (
    manufacturer_id INTEGER PRIMARY KEY,
    name TEXT,
    country TEXT,
    founded_year INTEGER,
    website TEXT
);
"""
# Execute the SQL script
cursor.executescript(sql_script)

# Commit changes and close the connection
conn.commit()
conn.close()
print("Tables created successfully!")

# Function to insert sample data into Cars and Manufacturers tables
def insert_sample_data_car_management():
    try:
        conn = sqlite3.connect('CarManagementSystem.db')
        cursor = conn.cursor()

        # Sample data for Cars table
        cars_data = [
            (1, 'Toyota', 'Camry', 2022, 'Silver', 25000.00),
            (2, 'Honda', 'Civic', 2023, 'Blue', 22000.00),
            (3, 'Ford', 'F-150', 2022, 'Red', 35000.00),
            (4, 'Chevrolet', 'Malibu', 2023, 'White', 28000.00),
            (5, 'BMW', 'X5', 2022, 'Black', 55000.00)
        ]

        # Sample data for Manufacturers table
        manufacturers_data = [
            (1, 'Toyota Motor Corporation', 'Japan', 1937, 'https://www.toyota.com'),
            (2, 'Honda Motor Co., Ltd.', 'Japan', 1948, 'https://www.honda.com'),
            (3, 'Ford Motor Company', 'USA', 1903, 'https://www.ford.com'),
            (4, 'Chevrolet', 'USA', 1911, 'https://www.chevrolet.com'),
            (5, 'Bayerische Motoren Werke AG (BMW)', 'Germany', 1916, 'https://www.bmw.com')
        ]

        # Insert data into Cars table
        cursor.executemany('INSERT INTO Cars VALUES (?, ?, ?, ?, ?, ?)', cars_data)

        # Insert data into Manufacturers table
        cursor.executemany('INSERT INTO Manufacturers VALUES (?, ?, ?, ?, ?)', manufacturers_data)

        # Commit changes and close the connection
        conn.commit()
        conn.close()

        print("Sample data inserted into Car Management System tables successfully!")

    except sqlite3.Error as e:
        print("SQLite error:", e)

# Call the function to insert sample data
insert_sample_data_car_management()
