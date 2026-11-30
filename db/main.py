
import sqlite3

# Свързване с базата данни
db = sqlite3.connect("lavka.db")
cursor = db.cursor()

# Създаване на таблица
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price REAL,
    quantity INTEGER
)
""")

db.commit()


def add_product():
    name = input("Име на продукта: ")
    price = float(input("Цена: "))
    quantity = int(input("Количество: "))

    cursor.execute(
        "INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
        (name, price, quantity)
    )
    db.commit()
    print("Продуктът е добавен!")


def show_products():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    print("\n--- ПРОДУКТИ В ЛАВКАТА ---")
    for product in products:
        print(product)


def search_product():
    name = input("Въведи име на продукт: ")

    cursor.execute(
        "SELECT * FROM products WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    products = cursor.fetchall()

    for product in products:
        print(product)


def sell_product():
    product_id = int(input("Въведи ID на продукта: "))
    amount = int(input("Количество за продажба: "))

    cursor.execute(
        "SELECT quantity FROM products WHERE id = ?",
        (product_id,)
    )

    product = cursor.fetchone()

    if product is None:
        print("Продуктът не е намерен!")
    elif product[0] < amount or amount <= 0:
        print("Няма достатъчно количество!")
    else:
        cursor.execute(
            "UPDATE products SET quantity = quantity - ? WHERE id = ?",
            (amount, product_id)
        )
        db.commit()
        print("Продажбата е успешна!")


def delete_product():
    product_id = int(input("Въведи ID на продукта: "))

    cursor.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )

    db.commit()
    print("Продуктът е изтрит!")


# Главно меню
while True:
    print("\n===== УЧИЛИЩНА ЛАВКА =====")
    print("1. Добавяне на продукт")
    print("2. Всички продукти")
    print("3. Търсене на продукт")
    print("4. Продажба на продукт")
    print("5. Изтриване на продукт")
    print("0. Изход")

    choice = input("Избери опция: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        show_products()
    elif choice == "3":
        search_product()
    elif choice == "4":
        sell_product()
    elif choice == "5":
        delete_product()
    elif choice == "0":
        break
    else:
        print("Невалиден избор!")

db.close()
print("Програмата приключи!")
