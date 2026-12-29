from Buy import food_items, electronics_items, clothes_items

class Cart:
    def __init__(self):
        self.items = []

    def add_to_cart(self, item):
        self.items.append(item)
        print(f"--- {item.name} has been added to your cart! ---")

    def remove_from_cart(self, index):
        if 0 <= index < len(self.items):
            removed_item = self.items.pop(index)
            removed_item.quantity += 1 
            print(f"--- {removed_item.name} has been removed from your cart! ---")
        else:
            print("--- Invalid item number. Please try again. ---")

    def display_cart(self):
        if not self.items:
            print("--- Your cart is empty! ---")
        else:
            print("---- Your Cart ----")
            total_price = 0
            for index, item in enumerate(self.items, start=1):
                discounted_price = item.price * (1 - float(item.offer) / 100) if item.offer != "zero" else item.price
                print(f"{index}. {item.name}: ${discounted_price:.2f} (Original: ${item.price:.2f})")
                total_price += discounted_price
            print(f"--------------------\nTotal Price: ${total_price:.2f}")

            while True:
                action = input("Do you want to [R]emove an item, [C]omplete purchase, or [B]ack? ").strip().upper()
                if action == "R":
                    try:
                        item_index = int(input("Enter the item number to remove: ")) - 1
                        self.remove_from_cart(item_index)
                        break
                    except ValueError:
                        print("--- Invalid input. Please enter a valid number. ---")
                elif action == "C":
                    print("The purchase has been completed successfully!")
                    print("Thank you for shopping. Please come again!")
                    exit()
                elif action == "B":
                    break
                else:
                    print("--- Invalid choice. Please try again. ---")


def inputs(Q):
    while True:
        try:
            return int(input(Q))
        except ValueError:
            print("---- Do not use str value, please try again ----")

def complete_purchase(category_items, cart):
    while True:
        choice = inputs("Enter the number of the item you want to buy (or 0 to go back): ")
        if choice == 0:
            break
        elif 1 <= choice <= len(category_items):
            item = category_items[choice - 1]
            if item.quantity > 0:
                item.quantity -= 1
                cart.add_to_cart(item)
            else:
                print(f"--- Sorry, {item.name} is out of stock! ---")
            break
        else:
            print("---- Invalid Choice. Please try again ----")

def buy(cart):
    while True:
        print("___________________________________________")
        print("--- Buying Page ---\n \n1. Food\n2. Clothes\n3. Electronics\n4. View Cart\n5. Go back\n ")
        print("___________________________________________")
        entercome = inputs("Please Choose What You Want To Buy: ")
        if entercome == 1:
            print("___________________________________________")
            for index, item in enumerate(food_items, start=1):
                item.describe(index)
            complete_purchase(food_items, cart)
        elif entercome == 2:
            print("___________________________________________")
            for index, item in enumerate(clothes_items, start=1):
                item.describe(index)
            complete_purchase(clothes_items, cart)
        elif entercome == 3:
            print("___________________________________________")
            for index, item in enumerate(electronics_items, start=1):
                item.describe(index)
            complete_purchase(electronics_items, cart)
        elif entercome == 4:
            cart.display_cart()
        elif entercome == 5:
            break
        else:
            print("---- Invalid Choice. Please try again ----")

cart = Cart()
