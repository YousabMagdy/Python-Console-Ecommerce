import Calculatorp 
from Cart import cart , buy
from users import login , register 

def inputs (Q):
    while True:
        try:
            return int(input(Q))
        except ValueError:
            print("----Do not use str value please try again----")



def Menu(cart):    
    while True:
        print("___________________________________________\n \n        Welcome to Alibaba store!\n___________________________________________")
        print("\nHow we can Help You?\n1. Go to Buy page\n2. Go to Cart page\n3. Go to Caculator page\n4. Exit\n ")
        introduction = inputs ("Enter your the input command: ")
        if introduction == 1:
            buy(cart)
        elif introduction == 2:
            cart.display_cart()  
        elif introduction == 3:
            Calculatorp.calculator()
        elif introduction == 4:
            print("thank you for shopping please come again")
            exit()
        else:
            print("----Invalid Choice. Please try again----")

def connected():
    while True:
        print("\n--- Welcome to the Alibaba store System login ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            register()
        elif choice == "2":
            if login():
                Menu(cart)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")



connected()