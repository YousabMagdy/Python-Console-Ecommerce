class Food:
    def __init__(self, name,type,g,price,offer = "zero",quantity=10):
        self.name = name
        self.g = g
        self.offer = offer
        self.type = type
        self.price = price
        self.quantity = quantity
    def describe(self,index):
        final_price = self.price * (1 - float(self.offer) / 100) if self.offer != "zero" else self.price
        print(f"{index}. {self.name} : {self.type} {self.g}g \n   ~~~{self.offer}%~~~ offer!!\n   ~~~~~~~~[Original: ${self.price:.2f}, Discounted: ${final_price:.2f}]~~~~~~~~\n   Quantity: {self.quantity}\n-------------------------------------------")

class Clothes:
    def __init__(self,name,size,brand,gender,price,offer = "zero",quantity=10):
        self.name = name
        self.brand = brand
        self.size = size
        self.gender = gender
        self.price = price
        self.offer = offer
        self.quantity = quantity
    def describe(self,index):
        final_price = self.price * (1 - float(self.offer) / 100) if self.offer != "zero" else self.price
        print(f"{index}. {self.name}: {self.size} size brand {self.brand} gender is {self.gender} \n   ~~~{self.offer}%~~~ offer!!\n   ~~~~~~~~[Original: ${self.price:.2f}, Discounted: ${final_price:.2f}]~~~~~~~~\n   Quantity: {self.quantity}\n-------------------------------------------")

class Electronic:
    def __init__(self, name, brand, ram="Unknown", rom="Unknown", size="Unknown", price=0.0, offer="zero",quantity=10):
        self.name = name
        self.brand = brand
        self.ram = ram
        self.rom = rom
        self.size = size
        self.price = price
        self.offer = offer
        self.quantity = quantity
    def describe(self, index):
        final_price = self.price * (1 - float(self.offer) / 100) if self.offer != "zero" else self.price
        print(f"{index}. {self.name} ({self.brand}):\n"
              f"   RAM: {self.ram}, ROM: {self.rom}, Size: {self.size}\n"
              f"   ~~~{self.offer}%~~~ offer!!\n"
              f"   ~~~~~~~~[Original: ${self.price:.2f}, Discounted: ${final_price:.2f}]~~~~~~~~\n   Quantity: {self.quantity}\n"
              f"-------------------------------------------")


food_items = [
    Food("DomtyChees", "Feta cheese", 250, 1.30),
    Food("Chipsy", "Potato chips", 100, 1, 10),
    Food("Pepsi", "Soft drink", 330, 2, 15),
    Food("Beef", "Fresh beef meat", 500, 5.50, 20),
    Food("Chicken", "Whole chicken", 1200, 7.25, 10),
    Food("Rice", "White rice", 1000, 2.50, 25),
    Food("Milk", "Fresh milk", 1000, 1.75, 30),
    Food("Apple", "Fresh red apples", 150, 0.80)
]
clothes_items = [
    Clothes("T-Shirt", "M", "Nike", "Male", 15.50, 10),
    Clothes("Jeans", "L", "Levi's", "Female", 45.00, 20),
    Clothes("Jacket", "XL", "Adidas", "Male", 60.00),
    Clothes("Dress", "M", "Zara", "Female", 50.00, 15),
    Clothes("Sweater", "L", "H&M", "Unisex", 25.00)
]
electronics_items = [
    Electronic("iPhone 14", "Apple", "6GB", "128GB", "6.1 inches", 999.99, 10),
    Electronic("Galaxy S23", "Samsung", "8GB", "256GB", "6.2 inches", 849.99, 15),
    Electronic("MacBook Air", "Apple", "8GB", "512GB", "13.3 inches", 1199.99),
    Electronic("Dell XPS 13", "Dell", "16GB", "1TB", "13.4 inches", 1399.99, 20)
]