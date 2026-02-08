import sqlite3
 # Using Mokaroo for realistic data generation: https://www.mockaroo.com/
def init_db():
    conn = sqlite3.connect('retail_commerce.db')
    cursor = conn.cursor()

   
    cursor.executescript('''
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT, email TEXT, region TEXT, signup_date DATE
    );
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        name TEXT, category TEXT, price DECIMAL(10,2)
    );
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER, order_date DATE, total_amount DECIMAL(10,2),
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );
    CREATE TABLE IF NOT EXISTS order_items (
        item_id INTEGER PRIMARY KEY,
        order_id INTEGER, product_id INTEGER, quantity INTEGER, subtotal DECIMAL(10,2),
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );
    ''')

    
    customers = [
        (1, 'Alice Chen', 'alice@ex.com', 'California', '2023-02-01'),
        (2, 'John Patel', 'john@ex.com', 'New York', '2023-05-15'),
        (3, 'Maria Lopez', 'maria@ex.com', 'Texas', '2022-11-30'),
        (4, 'David Johnson', 'david@ex.com', 'Florida', '2023-07-22'),
        (5, 'Sofia Khan', 'sofia@ex.com', 'Illinois', '2023-04-10'),
        (6, 'Liam Smith', 'liam@ex.com', 'California', '2023-01-12'),
        (7, 'Emma Brown', 'emma@ex.com', 'New York', '2023-08-05'),
        (8, 'Noah Garcia', 'noah@ex.com', 'Texas', '2023-09-20'),
        (9, 'Olivia Miller', 'olivia@ex.com', 'Florida', '2023-02-14'),
        (10, 'William Davis', 'will@ex.com', 'California', '2023-03-22'),
        (11, 'James Wilson', 'james@ex.com', 'Washington', '2023-05-10'),
        (12, 'Sophia Taylor', 'sophia@ex.com', 'Oregon', '2023-06-18'),
        (13, 'Benjamin Moore', 'ben@ex.com', 'Nevada', '2023-11-01'),
        (14, 'Isabella Anderson', 'isabella@ex.com', 'Arizona', '2023-10-15'),
        (15, 'Mason Thomas', 'mason@ex.com', 'Colorado', '2024-01-05'),
        (16, 'Mia Jackson', 'mia@ex.com', 'New York', '2023-12-20'),
        (17, 'Elijah White', 'elijah@ex.com', 'California', '2024-01-10'),
        (18, 'Charlotte Harris', 'char@ex.com', 'Texas', '2024-01-15'),
        (19, 'Jacob Martin', 'jacob@ex.com', 'Georgia', '2023-04-25'),
        (20, 'Amelia Thompson', 'amelia@ex.com', 'California', '2023-07-30')
    ]

    products = [
        (1, 'Laptop Pro 15', 'Electronics', 1200.0), (2, 'Wireless Mouse', 'Accessories', 40.0),
        (3, 'Standing Desk', 'Furniture', 300.0), (4, 'Headphones', 'Electronics', 150.0),
        (5, 'Office Chair', 'Furniture', 180.0), (6, 'Keyboard Mechanical', 'Accessories', 100.0),
        (7, 'USB-C Hub', 'Accessories', 60.0), (8, 'Monitor 27-inch', 'Electronics', 350.0),
        (9, 'Webcam HD', 'Electronics', 80.0), (10, 'Desk Lamp', 'Furniture', 45.0),
        (11, 'Smart Watch', 'Electronics', 250.0), (12, 'Tablet Pro', 'Electronics', 600.0),
        (13, 'Bluetooth Speaker', 'Electronics', 120.0), (14, 'Gaming Mouse', 'Accessories', 70.0),
        (15, 'Mouse Pad Large', 'Accessories', 25.0), (16, 'External SSD 1TB', 'Electronics', 110.0),
        (17, 'Ergonomic Keyboard', 'Accessories', 130.0), (18, 'Laptop Stand', 'Accessories', 50.0),
        (19, 'Backpack', 'Accessories', 85.0), (20, 'Power Bank', 'Electronics', 40.0),
        (21, 'Coffee Mug Warmer', 'Accessories', 30.0), (22, 'Cable Organizer', 'Accessories', 15.0),
        (23, 'Wireless Charger', 'Electronics', 35.0), (24, 'HDMI Cable 6ft', 'Accessories', 12.0),
        (25, 'Microphone', 'Electronics', 200.0), (26, 'Bookshelf', 'Furniture', 140.0),
        (27, 'Filing Cabinet', 'Furniture', 210.0), (28, 'Pen Holder', 'Accessories', 10.0),
        (29, 'Privacy Screen', 'Accessories', 45.0), (30, 'Ring Light', 'Electronics', 55.0)
    ]

    orders = [
        (101, 1, '2024-01-12', 1240.0), (102, 2, '2024-03-05', 340.0),
        (103, 3, '2024-02-20', 1600.0), (104, 1, '2024-04-02', 330.0),
        (105, 4, '2024-05-15', 480.0), (106, 5, '2024-06-10', 180.0),
        (107, 6, '2024-06-15', 1300.0), (108, 7, '2024-07-01', 95.0),
        (109, 8, '2024-07-10', 350.0), (110, 9, '2024-07-15', 120.0),
        (111, 10, '2024-08-01', 1450.0), (112, 11, '2024-08-05', 600.0),
        (113, 12, '2024-08-10', 25.0), (114, 13, '2024-09-12', 45.0),
        (115, 14, '2024-09-20', 1200.0), (116, 15, '2024-10-01', 350.0),
        (117, 16, '2024-10-05', 150.0), (118, 17, '2024-11-12', 80.0),
        (119, 18, '2024-12-01', 1500.0), (120, 19, '2024-12-15', 130.0)
    ]

    items = [
        (1, 101, 1, 1, 1200.0), (2, 101, 2, 1, 40.0), (3, 102, 2, 2, 80.0),
        (4, 102, 4, 1, 150.0), (5, 103, 3, 5, 1500.0), (6, 103, 2, 2, 80.0),
        (7, 104, 5, 1, 180.0), (8, 104, 4, 1, 150.0), (9, 105, 8, 1, 350.0),
        (10, 105, 17, 1, 130.0), (11, 106, 5, 1, 180.0), (12, 107, 1, 1, 1200.0),
        (13, 107, 6, 1, 100.0), (14, 108, 19, 1, 85.0), (15, 108, 28, 1, 10.0),
        (16, 109, 8, 1, 350.0), (17, 110, 13, 1, 120.0), (18, 111, 1, 1, 1200.0),
        (19, 111, 11, 1, 250.0), (20, 112, 12, 1, 600.0)
    ]

    cursor.executemany("INSERT OR IGNORE INTO customers VALUES (?,?,?,?,?)", customers)
    cursor.executemany("INSERT OR IGNORE INTO products VALUES (?,?,?,?)", products)
    cursor.executemany("INSERT OR IGNORE INTO orders VALUES (?,?,?,?)", orders)
    cursor.executemany("INSERT OR IGNORE INTO order_items VALUES (?,?,?,?,?)", items)

    conn.commit()
    conn.close()
    print("✅ Successfully initialized database with 20 customers, 30 products, and 20 orders.")

if __name__ == "__main__":
    init_db()