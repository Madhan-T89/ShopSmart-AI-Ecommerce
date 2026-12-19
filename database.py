import sqlite3

def create_database():
    connection = sqlite3.connect("products.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            description TEXT,
            category TEXT,
            stock INTEGER
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]

    if count == 0:
        products = [
            ("Laptop", 55000, "HP laptop with 16GB RAM", "Electronics", 10),
            ("Smartphone", 25000, "Samsung smartphone", "Electronics", 15),
            ("Headphones", 2000, "Wireless Bluetooth headphones", "Accessories", 20),
            ("Smart Watch", 3500, "Fitness tracking smart watch", "Accessories", 12),
            ("Keyboard", 1200, "Mechanical gaming keyboard", "Accessories", 25)
        ]

        cursor.executemany("""
            INSERT INTO products (name, price, description, category, stock)
            VALUES (?, ?, ?, ?, ?)
        """, products)

    connection.commit()
    connection.close()

    print("Database and sample products are ready!")

create_database()