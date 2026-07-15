import database 
from customers import Customer
from products import Products
from sales import Sales


def main_menu():
    while True:
        print("1. Customer Management")
        print("2. Product Management")
        print("3. Sales Management")
        print("0. Exit Application")
        choice = input("Select an Option: ")
        if choice == "1":
            Customer().customer_menu()
        elif choice == "2":
            Products().product_menu()
        elif choice == "3":
            Sales().sales_menu() 
        elif choice == "0":
            print("Exiting Application...")
            break
        else:
            print("Invalid Option. Please Try Again.")

if __name__ == "__main__":
    main_menu() 