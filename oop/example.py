
class Sandwich:
    # Конструктор
    def __init__(self, name, ingredients, price):
        self.name = name
        self.ingredients = ingredients
        self.price = price

    # Метод за описание на продукта
    def describe(self):
        print("Име на продукта:", self.name)
        print("Съставки:", self.ingredients)
        print("Цена:", self.price, "лв.")

    # Метод за промяна на цената
    def change_price(self, new_price):
        self.price = new_price


# Създаваме обект
sandwich1 = Sandwich(
    "Клуб сандвич",
    "Хляб, шунка, кашкавал, домат и маруля",
    6.50
)

# Извикваме методите
sandwich1.describe()

# Променяме цената
sandwich1.change_price(7.00)

print("\nНова цена:")
sandwich1.describe()
